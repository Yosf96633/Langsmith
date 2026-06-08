# from langsmith import traceable
# from dotenv import load_dotenv
# load_dotenv()
# @traceable(name="Load document")
# def load_document(path: str) -> str:
#     return 'LangChain is a powerful framework designed to simplify the development of applications \
# powered by large language models. It provides developers with a rich set of tools, \
# chains, and integrations that allow seamless interaction with various LLMs like OpenAI, \
# Anthropic, and Hugging Face. With LangChain, developers can build complex pipelines \
# involving prompt templates, memory, retrievers, and output parsers, all chained together \
# in a modular and reusable way. It abstracts away much of the boilerplate code, making \
# it easier to focus on building intelligent applications.\
# \
# LangGraph, on the other hand, takes things a step further by introducing a graph-based \
# approach to building stateful, multi-agent workflows. Built on top of LangChain, LangGraph \
# allows developers to define nodes and edges, where each node represents a processing step \
# and edges define the flow of data between them. This makes it particularly useful for \
# building complex agentic systems that require conditional branching, loops, and parallel \
# execution. LangGraph gives developers fine-grained control over the execution flow, making \
# it ideal for use cases like multi-agent collaboration, human-in-the-loop systems, and \
# long-running autonomous tasks. Together, LangChain and LangGraph form a robust ecosystem \
# for building next-generation AI applications.'



# @traceable(name="Split document")
# def split_docs(docs: str) -> list[str]:
#     return docs.split(". ")

# @traceable(name="Store")
# def store(docs:list[str]):
#     return "Saved!"



# @traceable(name="Main fucntion")
# def main():
#     docs = load_document('./abcd.pdf')
#     docs = split_docs(docs)
#     res = store(docs)
#     return res
    
    
    
# main()

    