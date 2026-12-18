from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from pymongo import MongoClient
from langchain_mongodb.vectorstores import MongoDBAtlasVectorSearch


client = MongoClient("mongodb+srv://nenalila6_db_user:Nena_03@cluster.jvisycp.mongodb.net/?appName=Cluster0", tlsAllowInvalidCertificates=True)

api_key = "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"

db = client["sample_mflix"]
collection = db["comments"]

embeddings = OpenAIEmbeddings(api_key=api_key)
vector_store = MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embeddings,
    index_name="nnn_index"
)

query = "jack is in which forest?"

ans=vector_store.similarity_search(query=query, k=3)
print(ans)
context = "".join(doc.page_content for doc in ans)

print("Context:", context)

prmpt= f"""answer based on following context only,
        if answer is not found in context, say you don't know.
        Context: {context}
        Question: {query}
        """

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    api_key=api_key
)
response=llm.invoke(prmpt)
print("Answer:", response.content)