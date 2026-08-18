import streamlit as st
from groq import Groq
client=Groq(
    api_key=st.secrets["api_key"]
)
st.title(" krishna AI chatbot")
st.write("Ask anything")
user_question=st.text_input("Enter your question")
if st.button("Ask krishna AI"):
    if user_question:
        response=client.chat.completions.create(model="openai/gpt-oss-120b",messages=[
    {"role":"user",
    "content":user_question
    }
    ]
    )
    answer=response.choices[0].message.content
    st.subheader("Ai response")
    st.write(answer)
else:
    st.warning("please enter a question")
