import streamlit as st
from langchain_community.utilities import SQLDatabase

from langchain_ollama import ChatOllama

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#PAGE SETUP

st.set_page_config(page_title='TEXT-TO-SQL APP',layout='centered')

st.title("TALK TO DATABASE")

st.write("ASK questions about student grade database in plain English")


#Database connection

db=SQLDatabase.from_uri("sqlite:///madhu.db")

llm=ChatOllama(
    model='llama3',
    temperature=0
)


#PROMPT (LCEL STYLE)


prompt=ChatPromptTemplate.from_template(
    '''
You are a senior Data analyst and SQL expert.

Given the database schema below , write a correct SQL query 
that answers the user's question.

Rules:

- Use only the tables and coulmns in the schema
- Do not explain anything
- Return ONLY the SQL query

Schema:
{schema}

Question:
{question}
'''
)


#LCEL RUNNABLE PIPELINE

sql_chain=(
    prompt
    | llm
    | StrOutputParser()
)

schema=db.get_table_info()


#UI input

question=st.text_input('enter your question:',
                       placeholder="e.g, Who scored the highest in Math?")

#Execution

if question:
    try:
        sql_query=sql_chain.invoke(
            {"schema":schema,"question":question}
        ).strip()
        st.subheader("GENERATED SQL")
        st.code(sql_query,language="sql")
        st.subheader("RESULT")
        result=db.run(sql_query)
        st.write(result)
    except Exception as e:
        st.error(f"Error: {e}")

#FOOTER

st.markdown("------")
st.caption("Powered by Madhu using Langchain Ollama and Sqlite with python")

