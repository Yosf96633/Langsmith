# import os
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI, OpenAIEmbeddings
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_community.vectorstores import FAISS
# from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# from langchain_core.messages import HumanMessage, AIMessage
# from langchain_core.output_parsers import StrOutputParser
# from langchain_core.runnables import RunnablePassthrough
# from langsmith import traceable
# load_dotenv()

# PDF_PATH  = "./Psychology_of_Money_Summary.pdf"
# FAISS_DIR = "./faiss_index"

# # ── 1. Build embeddings & save ─────────────────────────────────────────────────
# @traceable(name='Build vector')
# def build_vectorstore() -> FAISS:
#     print("📄 Loading PDF...")
#     docs = PyPDFLoader(PDF_PATH).load()

#     print(f"✂️  Splitting {len(docs)} pages...")
#     chunks = RecursiveCharacterTextSplitter(
#         chunk_size=1000, chunk_overlap=200
#     ).split_documents(docs)

#     print(f"🔨 Embedding {len(chunks)} chunks...")
#     embeddings  = OpenAIEmbeddings(model="text-embedding-3-small")
#     vectorstore = FAISS.from_documents(chunks, embeddings)
#     vectorstore.save_local(FAISS_DIR)
#     print(f"💾 Saved to {FAISS_DIR}\n")
#     return vectorstore

# # ── 2. Load existing index ─────────────────────────────────────────────────────
# @traceable(name='Load vector')
# def load_vectorstore() -> FAISS:
#     print("📦 Embedding already exists — loading from disk...\n")
#     embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
#     return FAISS.load_local(
#         FAISS_DIR, embeddings, allow_dangerous_deserialization=True
#     )

# # ── 3. Check → build or load ───────────────────────────────────────────────────
# def get_vectorstore() -> FAISS:
#     if os.path.exists(FAISS_DIR):
#         return load_vectorstore()
#     return build_vectorstore()

# # ── 4. Build RAG chain using pure LCEL (zero langchain.chains imports) ─────────
# @traceable(name='Build Chain')
# def build_chain(vectorstore: FAISS):
#     llm       = ChatOpenAI(model="gpt-4o-mini", temperature=0)
#     retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
#     parser    = StrOutputParser()

#     # Prompt to rewrite question as standalone using history
#     contextualize_prompt = ChatPromptTemplate.from_messages([
#         ("system", "Rewrite the user question as a standalone question "
#                    "using chat history. Do NOT answer it."),
#         MessagesPlaceholder("chat_history"),
#         ("human", "{input}"),
#     ])

#     # Prompt to answer using retrieved context
#     qa_prompt = ChatPromptTemplate.from_messages([
#         ("system", "Answer using the context below. If unknown, say so.\n\n"
#                    "Context:\n{context}"),
#         MessagesPlaceholder("chat_history"),
#         ("human", "{input}"),
#     ])

#     # Rewrite question → retrieve docs → format as string
#     def retrieve_with_history(inputs: dict) -> dict:
#         chat_history = inputs.get("chat_history", [])
#         question     = inputs["input"]

#         # If there's history, rewrite the question first
#         if chat_history:
#             standalone = (contextualize_prompt | llm | parser).invoke({
#                 "input": question,
#                 "chat_history": chat_history,
#             })
#         else:
#             standalone = question

#         docs    = retriever.invoke(standalone)
#         context = "\n\n".join(doc.page_content for doc in docs)

#         return {
#             "context":      context,
#             "input":        question,
#             "chat_history": chat_history,
#             "source_docs":  docs,
#         }

#     # Final LCEL chain
#     chain = RunnablePassthrough() | retrieve_with_history | {
#         "answer":       qa_prompt | llm | parser,
#         "source_docs":  lambda x: x["source_docs"],
#     }

#     return chain

# # ── 5. Chat loop ───────────────────────────────────────────────────────────────
# def chat(chain):
#     print("💬 Chat with your PDF  (type 'exit' to quit)\n")
#     print("─" * 50)
#     chat_history = []

#     while True:
#         query = input("\nYou: ").strip()
#         if not query:
#             continue
#         if query.lower() in ("exit", "quit", "q"):
#             print("Goodbye!")
#             break

#         result = chain.invoke({"input": query, "chat_history": chat_history})

#         answer = result["answer"]
#         print(f"\n🤖 Assistant: {answer}")

#         pages = {doc.metadata.get("page", "?") for doc in result["source_docs"]}
#         print(f"Pages: {sorted(pages)}")

#         chat_history.append(HumanMessage(content=query))
#         chat_history.append(AIMessage(content=answer))

# # ── Main ───────────────────────────────────────────────────────────────────────
# if __name__ == "__main__":
#     vectorstore = get_vectorstore()
#     chain       = build_chain(vectorstore)
#     chat(chain)