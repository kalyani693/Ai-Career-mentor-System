from pydantic import BaseModel,field_validator, model_validator,Field
from typing import Annotated
from fastapi import HTTPException
from enum import Enum


class _registration(BaseModel):
    Full_Name:str
    Username:Annotated[str,Field(min_length=5,max_length=8)]
    Email:str
    Password:Annotated[str,Field(min_length=8,max_length=8)]
    Highest_Class:str
    Career_goal:str
    University:str
    CGPA:float

    @field_validator("Email",mode="after",check_fields=True)
    @classmethod
    def validate_email(cls,Email:str):
        if Email:
           try: 
            email_split=Email.split('@')
            if email_split[1] not in ['gmail.com','yahoo.com','outlook.com','hotmail.com']:
               raise HTTPException(status_code=429,detail="Please Enter a valid email. example:['gmail.com','yahoo.com','outlook.com','hotmail.com']")
            else:
               return Email 
           except Exception as e:
              raise HTTPException(status_code=429,detail=f"Email should be valid/seperated with '@'. error={str(e)}") 

class levels(str,Enum):
   Easy="Easy"
   Medium="Medium"
   Difficult="Difficult"

class level(BaseModel):
   difficulty_level:levels

class email(BaseModel):
    Email:str 
    @field_validator("Email",mode="after",check_fields=True)
    @classmethod
    def validate_email(cls,Email:str):
        if Email:
           try: 
            email_split=Email.split('@')
            if email_split[1] not in ['gmail.com','yahoo.com','outlook.com','hotmail.com']:
               raise HTTPException(status_code=429,detail="Please Enter a valid email. example:['gmail.com','yahoo.com','outlook.com','hotmail.com']")
            else:
               return Email 
           except Exception as e:
              raise HTTPException(status_code=429,detail=f"Email should be valid/seperated with '@'. error={str(e)}")     

class adminregistration(BaseModel):
    Full_Name:str
    Username:Annotated[str,Field(min_length=5,max_length=8)]
    Email:str
    Password:Annotated[str,Field(min_length=8,max_length=8)]
    Profession:str

    @field_validator("Email",mode="after",check_fields=True)
    @classmethod
    def validate_email(cls,Email:str):
        if Email:
           try: 
            email_split=Email.split('@')
            if email_split[1] not in ['gmail.com','yahoo.com','outlook.com','hotmail.com']:
               raise HTTPException(status_code=429,detail="Please Enter a valid email. example:['gmail.com','yahoo.com','outlook.com','hotmail.com']")
            else:
               return Email 
           except Exception as e:
              raise HTTPException(status_code=429,detail=f"Email should be valid/seperated with '@'. error={str(e)}")            
           
class credential(BaseModel):
   Username:Annotated[str,Field(min_length=5,max_length=8)]
   Password:Annotated[str,Field(min_length=8,max_length=8)]    

class user_profile(BaseModel):
    Full_Name:str
    Username:Annotated[str,Field(min_length=5,max_length=8)]
    Email:str
    Highest_Class:str
    Career_goal:str
    University:str
    CGPA:float
    Profile_img_url:str|None

class edit(str,Enum):
   Full_Name="Full_Name"
   Username="Username"
   Highest_Class="Highest_Class"
   Career_goal="Career_goal"
   University="University"
   CGPA="CGPA"

class editDetails(BaseModel):
   what_to_edit:edit 
   changed_value:str


#options of confirmation for logout and delete account
class option(str,Enum):
  Yes="Yes",
  No="No"
class confirmation(BaseModel):
   Confirm_once_again:option   
    