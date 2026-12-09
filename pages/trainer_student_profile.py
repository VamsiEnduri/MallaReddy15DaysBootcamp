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

        if not email or not Trainer_name or not name or not course or not resume :
            st.error("enter all values")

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
        st.rerun()

@st.dialog("deleteStudent")
def DeleteStudent():
    st_id=st.text_input("Stud_Id ",placeholder="Enter student ID to Delete ") 

    confrm_dlt_btn=st.button("ConfirmDelete")

    if confrm_dlt_btn:
        matching_deletable_stu_recordObj=sup_obj.table("students").select("*").eq("s_id",st_id).execute()
        resume_url=matching_deletable_stu_recordObj.data[0]["resume_url"]
        splitted_data=resume_url.split("/student_resumes/resumes/")
            
        sup_obj.storage.from_("student_resumes").remove([splitted_data[-1]])
        res=requests.delete(f"http://127.0.0.1:8000/delete_student/{st_id}")
        st.write(res.json())
        st.rerun()

@st.dialog("editStud")
def EditStudent():
    st_id=st.text_input("Stud_Id ",placeholder="Enter student ID to Edit ") 
    matched_editable_stu_data_obj=sup_obj.table("students").select("*").eq("s_id",st_id).execute()

    # st.write(matched_editable_stu_data_obj.data[0])

    name=st.text_input("SName",placeholder="Enter name",value=matched_editable_stu_data_obj.data[0]["name"])

    course=st.text_input("Choose Yr Course ",value=matched_editable_stu_data_obj.data[0]["course"])

    Trainer_name=st.text_input("Choose Trainer Name ",value=matched_editable_stu_data_obj.data[0]["trainer_name"])
    email=st.text_input("Email",placeholder="Enter email",value=matched_editable_stu_data_obj.data[0]["email"])

    confrm_edit_btn=st.button("ConfirmEdit")

    if confrm_edit_btn:
        payload={
            "name":name,
            "course":course,
            "email":email  
        } 
        res=requests.put("http://127.0.0.1:8000/edit_student",json={
            "payload":payload,
            "editable_stu_id":st_id
        })
        st.write(res.json())
        st.toast("student updated successfully......")
        st.rerun()
    
        
c1,c2,c3=st.columns(3)

with c1:
    addS=st.button("AddStud")
    if addS:
        addStudent()

with c2:
    edit_stu_btn=st.button("EditStud")
    if edit_stu_btn:
        EditStudent()

with c3:
    dln_stu_btn=st.button("DeleteStud")
    if dln_stu_btn:
        DeleteStudent()


dataStuds=sup_obj.table("students").select("*").execute() # data=[{}]
if len(dataStuds.data) == 0:
    st.write("You havent added any student yet pls try to add ")
else:
    st.dataframe(dataStuds.data)
    # for stud in dataStuds.data:
    #     st.write(stud)    
