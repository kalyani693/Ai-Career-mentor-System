import uuid
from core.supabase_client import supabase
from fastapi import HTTPException


async def upload_file(file,bucket:str,filename:str,content_type:str|None):
    try:
        extension=filename.rsplit(".",1)[-1].lower()
        file_path=f"{filename}/{uuid.uuid4()}.{extension}"

        result= supabase.storage.from_(bucket).upload(path=file_path,file=file,
                                                  file_options={"content-type":content_type,"upsert":"false"})

        return {
            "result":result,
            "file_path":file_path,
            "Bucket":bucket
        }
    except Exception as e:
        raise HTTPException(500,f"Error:{str(e)}") 


async def delete_file(bucket:str,file_path:str):
    try:
      return supabase.storage.from_(bucket).remove([file_path])
    except Exception as e:
        raise HTTPException(500,f"Error:{str(e)}") 



async def generate_signed_url(bucket:str,file_path:str):
    result=supabase.storage.from_(bucket).create_signed_url(file_path,300)

    return {"Signed_URL":result["signedURL"]}

