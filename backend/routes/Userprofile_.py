from fastapi import APIRouter,UploadFile,File,Depends,HTTPException,Form,status
from database.schemas import getdb,registered_users,users_resume
from model import user_profile,editDetails
from sqlalchemy.orm import session
from sqlalchemy import select,update,delete
from typing import Annotated
from database.schemas import getdb
from service.registration import authentication,check_user
from service.Userprofile_ import upload_file,delete_file,generate_signed_url
from service.resume_analysis import generate_resume_report
from service.core_services import extract_text_from_pdf
from datetime import datetime

auth=authentication()
dependancy=Annotated[session,Depends(getdb)]
router=APIRouter()


@router.get("/getUserProfile", response_model=dict[str,user_profile])
async def userprofile(user=Depends(check_user)):
    profile_img_url=None
    if (not user.Profile_img_url) and user.Profile_img_path:
       try: 
        profile_img_url= (await generate_signed_url("profile-images",user.Profile_img_path))["Signed_URL"]

        user.Profile_img_url =  profile_img_url
       except Exception as e:
            raise HTTPException(status_code=500,detail=f"Error in generating signed URL for profile image. Error:{str(e)}") 

    return {"response":user}

@router.patch("/EditProfile")
async def edit(db:dependancy,payload:editDetails,user=Depends(check_user)):
    what_to_edit=payload.what_to_edit
    changed_value=payload.changed_value
    try: 
        stmt=select(registered_users).where(registered_users.Email==user.Email)
        user=db.scalars(stmt).first()

        if user:
            setattr(user,what_to_edit,changed_value)
            db.commit()
            return {"response":f"Updated successfully. {getattr(user,what_to_edit)}"}                     
    except Exception as e:
            raise HTTPException(status_code=500,detail=f"Error in updating user profile. Error:{str(e)}") 


#Resume CRUD
@router.put("/UploadAnother_Resume")
async def uploadRes(db:dependancy,is_primary:bool,newResume:UploadFile=File(...),user=Depends(check_user)):
    #validate file type
    if newResume.content_type !="application/pdf":
         raise HTTPException(status_code=400, detail="Unsupported File Type")

    #check size
    content=await newResume.read()
    if len(content)>10*1024*1024:
         raise HTTPException(status_code=400,detail="File must be under 5 MB")

    #verify pdf signature
    if not content.startswith(b"%PDF-"):
         raise HTTPException(status_code=400,detail="Invalid PDF file.")

    await newResume.seek(0)

    try:
          #add file on supabase storage
          result=await upload_file(content,"Resumes",str(newResume.filename),content_type=newResume.content_type)


          #set previous primary resume to false if new resume is primary
          if is_primary:
               db.execute(update(users_resume).where(users_resume.Username == user.Username and users_resume.is_Primary == True).values(is_Primary=False))

          extracted_text=await extract_text_from_pdf(newResume) if newResume else None
          if extracted_text:
               resume_report=await generate_resume_report(extracted_text,user.Career_goal)

          resume_signed_url=await generate_signed_url("Resumes",result["filepath"])     

          #store file info in postgres db
          new_resume=users_resume(
               #add cols
               Username=user.Username,
               File_Name=newResume.filename,
               Extension=result["filepath"].rsplit(".",1)[-1],
               File_Size=len(content)/(1024*1024),
               Extracted_text=extracted_text,
               Resume_report=resume_report,
               Uploaded_at=datetime.now(),
               File_path=result["filepath"],
               Resume_signed_url=resume_signed_url["Signed_URL"],
               is_Primary=is_primary)


          db.add(new_resume)
          db.commit()
          db.refresh(new_resume)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"failed to store new resume in database. error:{str(e)}")
             

    return{"message":"Resume Uploaded successfully",
           "resume_id":new_resume.idx}

@router.get("/getResume")
async def userResume(db:dependancy,user=Depends(check_user)):
     try: 
          stmt=select(users_resume).where(users_resume.Username==user.Username)
          data=db.scalars(stmt).all()

          return {"total results":len(data),
                  "response":data}
     
     except Exception as e:
          raise HTTPException(status_code=500,detail=f"Error in Accesing resumes from database. Error:{str(e)}") 

    


@router.get("/resumeDownload/{resume_id}")
async def downloadRes(resume_id:int,db:dependancy,user=Depends(check_user)):
     resume=db.query(users_resume).filter(users_resume.idx==resume_id,users_resume.Username==user.Username).first()

     if not resume:
          raise HTTPException(404," Resume not Found")

     signed_url=await generate_signed_url("Resumes",resume.File_path)

     return {"download_url":signed_url}


@router.delete("/deleteResume")
async def delete_Resume(db:dependancy,file_path:str,user=Depends(check_user)):
     try:
          #delete file from remote storage
          await delete_file("Resumes",file_path=file_path)

          #delete file from local storage
          stmt=delete(users_resume).where(users_resume.Username==user.Username,users_resume.File_path==file_path)
          db.execute(stmt)
          db.commit()

     except Exception as e:
          raise HTTPException(500, f"Error:{str(e)}")     

 
         
#Profile pic CRUD
@router.put("/EditprofilePic")
async def editprofile_Pic(db:dependancy,newPicture:UploadFile=File(...),user=Depends(check_user)):
   try: 
    #Validate file Type
    if newPicture.content_type not in [
         "image/jpeg",
         "image/png",
         "image/webp"
    ]:
         raise HTTPException(status_code=400, detail="Unsupported Image Format found...")

    #validate size(2mB)#size may change lets cross check from supabase bucket
    content=await newPicture.read()

    if len(content)>2*1024*1024:
         raise HTTPException(status_code=400,detail="Image size must below 2 MB." )
    
    await newPicture.seek(0)

    old_path= user.Profile_img_path
    
    result= await upload_file(content,"profile-images",filename=str(newPicture.filename),content_type=str(newPicture.content_type))#newpicture in place odf content
    user.Profile_img_path=result["file_path"]

    db.commit()

    #delete prep image
    if old_path:
          await delete_file("profile_images",old_path)
            
    return {"message":"Profile picture updated Successfully!!"}
   
   except Exception as e:
        print("Error in updating profile picture:",str(e))
        raise HTTPException(status_code=500,detail=f"Error in updating profile picture.")
                             

   

@router.delete("/deleteProfilepic")
async def delete_profPic(db:dependancy,file_path:str,user=Depends(check_user)):
   try:
     #delete file from remote storage
     await delete_file("profile-images",file_path=file_path)

     #delete file from local storage
     user.Profile_img_path=None#default URL
      
   except Exception as e:
     raise HTTPException(500, f"Error:{str(e)}") 

