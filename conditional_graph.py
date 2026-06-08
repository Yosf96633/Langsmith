from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from langchain_core.prompts import PromptTemplate
import uuid
load_dotenv()


class structured_output(BaseModel):
    flag: bool
    reason: str


class state(TypedDict, total=False):
    question: str
    answer: str
    verdict: structured_output


def check_vagueness(state: state):
    question = state.get("question")
    prompt = PromptTemplate(
        template='Kindly check the vagueness of the question and give structured output like flag:boolean and reason:str and reason should be maximum 15 words only.\nQuestion : {question}',
        input_variables=["question"]
    )
    model = ChatOpenAI(model="gpt-4o-mini").with_structured_output(structured_output)
    chain = prompt | model
    data = chain.invoke({"question": question})
    return {"verdict": data}


def router(state: state):
    verdict = state.get("verdict")
    if verdict.flag:
        return "fallback"
    return "main"


def main_node(state: state):
    question = state.get("question")
    model = ChatOpenAI(model="gpt-4o-mini")
    answer = model.invoke(question)
    return {"answer": answer.content}


def fallback_node(state: state):
    reason = state.get("verdict").reason
    return {"answer": f"Your question is too vague. Reason: {reason}"}


builder = StateGraph(state)

builder.add_node("check_vagueness", check_vagueness)
builder.add_node("main_node", main_node)
builder.add_node("fallback_node", fallback_node)

builder.add_edge(START, "check_vagueness")

builder.add_conditional_edges(
    "check_vagueness",
    router,
    {
        "main": "main_node",
        "fallback": "fallback_node"
    }
)

builder.add_edge("main_node", END)
builder.add_edge("fallback_node", END)

graph = builder.compile()


def build_config(question: str) -> dict:
    return {
        "run_name": f"vagueness-check-{question[:20].strip().replace(' ', '-')}",
        "tags": ["vagueness-check", "conditional-edge"],
        "metadata": {
            "question_length": len(question),
        }
    }


# test runs
inputs = [
    {"question": "Explain the difference between supervised and unsupervised learning in machine learning."},
    {"question": "idk"},
    {"question": "What is the capital of France and why is it significant historically?"},
    {"question": "huh???"},
]

for inp in inputs:
    config = build_config(inp["question"])
    result = graph.invoke(inp, config=config)

    path = "fallback" if result["verdict"].flag else "main"

    print(f"Q:       {inp['question']}")
    print(f"Path:    {path}")
    print(f"Verdict: flag={result['verdict'].flag} | reason={result['verdict'].reason}")
    print(f"Answer:  {result['answer']}")
    print(f"Config:  run_name={config['run_name']}")
    print("-" * 60)