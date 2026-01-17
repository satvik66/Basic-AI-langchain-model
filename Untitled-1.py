from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st 
import os
from dotenv import load_dotenv

load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"

os.environ["LANGCHAIN_PROJECT"] = "Tutorial1"


os.environ['OPENAI_API_KEY'] = ' '
os.environ["LANGCHAIN_API_KEY"]= ''


prompt= ChatPromptTemplate.from_messages(
   [
    ("system", "you are a helpful assitant. Please respond to the user queries"),
    ("user","Question:{question}")
   ]
)

st.title( "Open AI Demo project")
input_text = st.text_input(" search the topic you want")

llm = ChatOpenAI(model= "gpt-3.5-turbo")
output_text = StrOutputParser()
chain = prompt| llm | output_text

if input_text:
    st.write(chain.invoke({'question':input_text}))