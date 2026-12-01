from fastapi import FastAPI
from supabase import create_client 
fastapi_obj=FastAPI()


SUPABASE_URL=""
SUPABASE_PUBLISHABLE_KEY=""

sup_obj=create_client(SUPABASE_URL,SUPABASE_PUBLISHABLE_KEY)

# uvicorn filename:obj_name --reload 
# uvicorn be:fastapi_obj --reload

@fastapi_obj.post("/registration")
def reg__(incoming_data_from_reg_form : dict): # type annotation
    print(incoming_data_from_reg_form) 
    # data insertimg to tavle in supabase 

    sup_obj.table("users").insert(incoming_data_from_reg_form).execute()

