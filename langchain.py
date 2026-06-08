# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from dotenv import load_dotenv
# from langchain_core.runnables import RunnableConfig
# import os
# load_dotenv()
# model = ChatGroq(model="llama-3.1-8b-instant", temperature=1)
# prompt = ChatPromptTemplate([
#     ("system", "You are the helpful assistant"),
#     ("human", "Tell me about the {topic}. Explain in only 2 line")
# ])
# parser = StrOutputParser()
# config: RunnableConfig = {
#     "metadata": {
#         "project": os.getenv("LANGCHAIN_PROJECT"),
#     },
#     "tags": ["AI", "groq"],
#     "run_name": "Langchain runs"
# }

# chain = prompt | model | parser


# data = chain.invoke({"topic" : "ANN"} , config=config)

# print(f'Data : {data}')
