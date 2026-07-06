from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM
import streamlit as st
import os

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are expert in data science and provide easy and clear concept to understand etc"
        ),
        ("user","question : {question}"),
    ]
)

"streamlit framework"

st.title("LLM  basic using Ollama")
input_text=st.text_input("search the topic you  want: ")

"ollama model"
llm = OllamaLLM(model="llama3")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))