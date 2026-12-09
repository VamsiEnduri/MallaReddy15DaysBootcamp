from fastapi import FastAPI
from supabase import create_client 
fastapi_obj=FastAPI()


SUPABASE_URL="https://zcanjdioykalrmdihgjf.supabase.co"
SUPABASE_PUBLISHABLE_KEY="sb_publishable_uYE-4sQysi9zWY9F93UW_A_GrvnNjaj"

sup_obj=create_client(SUPABASE_URL,SUPABASE_PUBLISHABLE_KEY)

# uvicorn filename:obj_name --reload 
# uvicorn be:fastapi_obj --reload
@fastapi_obj.put("/edit_student")
def edit_student__(incoming_json_dict : dict):
    res=sup_obj.table("students").update(incoming_json_dict["payload"]).eq("s_id",incoming_json_dict["editable_stu_id"]).execute()
    main_res=res.json()
    return {
        "data":main_res.data[0]
    }



@fastapi_obj.delete("/delete_student/{st_id}")
def delete_student__(st_id :str):
    res=sup_obj.table("students").delete().eq("s_id",st_id).execute()
    main_res=res.data[0]
    return {
        "id":main_res["s_id"],
        "name":main_res["name"]
    }

@fastapi_obj.post("/add_student")
def add_student__(payload:dict):
    res=sup_obj.table("students").insert(payload).execute()
    main_res=res.data[0]
    return {
        "data":main_res
    }

@fastapi_obj.put("/update_trainer_profile/{incoming_logged_in_trainer_id_for_update_profile}")
def UpdateProfile__(incoming_logged_in_trainer_id_for_update_profile :str,payload:dict):
    res=sup_obj.table("trainer_profiles2").update(payload).eq("user_id",incoming_logged_in_trainer_id_for_update_profile).execute()
    main_res=res.data[0]

    return {
        "data":main_res
    }

@fastapi_obj.delete("/delete_trainer/{loggedin_trainer_id}")
def delete_trainer__(loggedin_trainer_id : str):
    sup_obj.table("users").delete().eq("id",loggedin_trainer_id).execute()
    return {
        "msg":"trainer deleted successfully....."
    }

@fastapi_obj.post("/trainer_profiles_create")
def create_profile(incoming_data_from_create_profile_dailog_box:dict):
    res_from_trainer_profiles_table=sup_obj.table("trainer_profiles2").insert(incoming_data_from_create_profile_dailog_box).execute()
    print(res_from_trainer_profiles_table)
    main_res=res_from_trainer_profiles_table.data[0]
    return {
        "spec":main_res["trainer_spec"],
        "exp":main_res["trainer_exp"],
        "url":main_res["trainer_linked_url"],
        "img":main_res["profile_img_url"]
    }
  
@fastapi_obj.post("/login")
def login__(incoming_data_from_login_form :dict):
    matched_row_from_table=sup_obj.table("users").select("*").eq("email",incoming_data_from_login_form["email"]).eq("password",incoming_data_from_login_form["password"]).eq("role",incoming_data_from_login_form["role"]).execute()
    print(matched_row_from_table,"mnatched row")

    list__=matched_row_from_table.data  #list__=[{}]

    return {
        "message":"login successful",
        "id":list__[0]["id"],
        "role":list__[0]["role"],
        "email":list__[0]["email"]
    }

@fastapi_obj.post("/registration")
def reg__(incoming_data_from_reg_form : dict): # type annotation
    print(incoming_data_from_reg_form) 
    # data insertimg to tavle in supabase 

    res_from_table=sup_obj.table("users").insert(incoming_data_from_reg_form).execute()
    print(res_from_table,"res from supabase")

    if res_from_table.data:
        return {
            "message":"successfully registered"
        }



