from fastapi import FastAPI
from supabase import create_client 
fastapi_obj=FastAPI()


SUPABASE_URL="https://zcanjdioykalrmdihgjf.supabase.co"
SUPABASE_PUBLISHABLE_KEY="sb_publishable_uYE-4sQysi9zWY9F93UW_A_GrvnNjaj"

sup_obj=create_client(SUPABASE_URL,SUPABASE_PUBLISHABLE_KEY)

# uvicorn filename:obj_name --reload 
# uvicorn be:fastapi_obj --reload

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



