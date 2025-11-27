import streamlit as st
import langchain
from langchain_groq import ChatGroq
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMMathChain
from langchain.agents import create_agent 
from langchain_core.tools import Tool

#streamlit framework start point

st.set_page_config(page_title="Maths Problem Solver Bot", page_icon="🤖🧮")
st.title("Maths Problem Solver Bot 🤖🧮")

model = None
#initializing model
groq_api_key = st.sidebar.text_input("Enter groq api key to continue", type="password")
if groq_api_key:
    model = ChatGroq(api_key=groq_api_key, model="llama-3.1-8b-instant")
else:
    st.error("groq api key not entered yet..")  

try:
    question=st.text_input("Enter your math question here..")
    wiki = WikipediaAPIWrapper()

    math_template = """
    You are an expert in solving maths problems, 
    given math problem in natural language text format, 
    give step by step solution to given problem.

    problem:{question}
    """

    math_prompt = PromptTemplate(
        input_variables=['question'],
        template=math_template
    )

    math_chain = LLMMathChain.from_llm(llm=model, prompt=math_prompt, verbose=True)

    tools=[Tool(
        name="wikipedia",
        func=wiki.run,
        description="used when you need to answer generic questions"
    ),

    Tool(name="calculator",
        func=math_chain.run,
        description="used when you need to answer any questions related to math")

    ]

    agent= create_agent(model, tools)

    
    if question:
     






