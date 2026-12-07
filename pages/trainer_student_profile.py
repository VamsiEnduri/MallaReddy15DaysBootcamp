import streamlit as st 
import requests
from supabase import create_client 

SUPABASE_URL="https://zcanjdioykalrmdihgjf.supabase.co"
SUPABASE_PUBLISHABLE_KEY="sb_publishable_uYE-4sQysi9zWY9F93UW_A_GrvnNjaj"

sup_obj=create_client(SUPABASE_URL,SUPABASE_PUBLISHABLE_KEY)

st.title("Students Management / Trainer")

@st.dialog("addStudent")
def addStudent():
    name=st.text_input("SName",placeholder="Enter name")
    course=st.selectbox("Choose Yr Course ",["Python","Java","DS","DA","Gen","Agentic"])
    Trainer_name=st.selectbox("Choose Trainer Name ",["vamsi","ravi","akhil","uday"])
    email=st.text_input("Email",placeholder="Enter email")
    resume=st.file_uploader("Resume ",type=["pdf"])
    btn=st.button("addStudent")

    if btn:
        file_name="resumes/"+resume.name
        
        sup_obj.storage.from_("student_resumes").upload(file_name,resume.getvalue(),{"content-type":"application/pdf"})
        resume_url=sup_obj.storage.from_("student_resumes").get_public_url(file_name)
        payload={
            "name":name,
            "course":course,
            "trainer_name":Trainer_name,
            "email":email,
            "trainer_id":st.session_state["id"],
            "resume_url":resume_url
        }

        res=requests.post("http://127.0.0.1:8000/add_student",json=payload)
        st.write(res.json())
        st.toast("student added successfully....")

        



c1,c2,c3=st.columns(3)

with c1:
    addS=st.button("AddStud")
    if addS:
        addStudent()

with c2:
    st.button("EditStud")

with c3:
    st.button("DeleteStud")