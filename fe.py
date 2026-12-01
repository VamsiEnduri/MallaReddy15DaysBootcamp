import streamlit as st 
print(st)
import requests

st.title("Malla reddy Students Bootcamp")

t1,t2=st.tabs(["Login","Register"])
# st.button()
with t1:
    with st.form("LoginForm"):
        email=st.text_input("",placeholder="Enter Email")
        password=st.text_input("",type="password",placeholder="Enter password")
        role=st.selectbox("",["Trainer","Student"])
        login_btn=st.form_submit_button("Login")


with t2:
    with st.form("RegisterForm"):
        name=st.text_input("",placeholder="Enter name")
        email=st.text_input("",placeholder="Enter email")
        password=st.text_input("",placeholder="Enter password",type="password")
        c_password=st.text_input("",placeholder="re-Enter password",type="password")
        role=st.selectbox("",["Trainer","Student"])
        reg_btn=st.form_submit_button("Register")

        if reg_btn:
            payload={
                "name":name,
                "email":email,
                "password":password,
                "role":role
            }

            if password == c_password:
                requests.post("http://127.0.0.1:8000/registration",json=payload)


