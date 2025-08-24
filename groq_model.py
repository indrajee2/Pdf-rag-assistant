import getpass
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import PromptTemplate
from langchain.memory.buffer import ConversationBufferMemory
from langchain.chains.conversational_retrieval.base import ConversationalRetrievalChain
from embedding import retriever_func
load_dotenv()
groq=os.getenv("GROQ_API_KEY")

model = init_chat_model("llama3-8b-8192", model_provider="groq")
memory=ConversationBufferMemory(memory_key="chat_history",return_messages=True)
print(memory.chat_memory)

qa_system_prompt = """
                    You are an assistant for question-answering tasks. Your name is Nova.Use 
                    the following pieces of retrieved context to answer the 
                    question.
                    If you don't know the answer, just say that you 
                    don't know."
                    "\n\n"
                    Provide only the answer of the questions.
                    Context: {context}
                    Chat History: {chat_history}
                    Question:{question}
                    answer:
                    """
condense_prompt = """Given the following conversation and a follow up question, 
            rephrase the follow up question to be a standalone question.
    Chat History:
    {chat_history}
    Follow Up Input: {question}
    Standalone question:"""

                    


def chat_bot(query):
    retriever=retriever_func()
    # print(retriever)
                    
    
    condense_question_template= PromptTemplate.from_template(condense_prompt)

    QA_template=PromptTemplate.from_template(qa_system_prompt)

    chain = ConversationalRetrievalChain.from_llm(
        llm=model,
        retriever=retriever,
        memory=memory,
        verbose=True,
        condense_question_prompt=condense_question_template,
        combine_docs_chain_kwargs={"prompt":QA_template}
    )

    response = chain.invoke({"question": query})
    # print(response["answer"])
    return response["answer"]

