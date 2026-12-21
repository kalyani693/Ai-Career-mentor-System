import os
from dotenv import load_dotenv
from supabase import create_client, Client

url=os.getenv("Project_URL")
Service_key=os.getenv("Service_key")

supabase:Client=create_client(
 url,Service_key
)