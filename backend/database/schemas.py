from sqlalchemy import Column,VARCHAR,Integer,FLOAT,TIMESTAMP,DATETIME,BOOLEAN,Text,BigInteger,Index
from database.configuration import base,sessionlocal
from datetime import datetime
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import Mapped, mapped_column

class registered_users(base):
    __tablename__="registered_users"
    Full_Name=Column(VARCHAR(200))
    Username=Column(VARCHAR(10),primary_key=True)#we allowed only 8 char
    Email=Column(VARCHAR(255),nullable=False,unique=True)
    hashed_Password=Column(VARCHAR(255),nullable=False,unique=True)
    Highest_Class=Column(VARCHAR(50),nullable=False)
    Career_goal=Column(VARCHAR(64),nullable=False)
    University=Column(VARCHAR(255))
    CGPA=Column(FLOAT,nullable=False)
    Resume_file_path=Column(VARCHAR(256))
    Profile_img_path=Column(VARCHAR(2083))
    Profile_img_url=Column(VARCHAR(1000))
    is_active=Column(BOOLEAN)

class users_resume(base):
    __tablename__="users_resume" 
    idx=Column(Integer,index=True,primary_key=True)#new pk, autoincrement =true in postgres database
    Username=Column(VARCHAR(10))#fk
    File_Name=Column(VARCHAR(128))
    Extension=Column(VARCHAR(50), nullable=False)
    File_Size=Column(Integer, nullable=False)
    Extracted_text=Column(VARCHAR(10000), nullable=False)
    Resume_report=Column(VARCHAR(10000), nullable=False)
    Uploaded_at=Column(TIMESTAMP, nullable=False, default=datetime.now())
    File_path=Column(VARCHAR(256))
    Resume_signed_url=Column(VARCHAR(1000))
    is_Primary=Column(BOOLEAN)

class registered_admin(base):
    __tablename__="registered_admin"
    Full_Name=Column(VARCHAR(200))
    Username=Column(VARCHAR(10),primary_key=True)#update
    Email=Column(VARCHAR(255),nullable=False,unique=True)
    Profession=Column(VARCHAR(60),nullable=False)
    hashed_Password=Column(VARCHAR(255),nullable=False,unique=True)
    is_active=Column(BOOLEAN,nullable=False)  


'''class Vector_table(base):
    __tablename__="Vector_table"
    id:Mapped[int]=mapped_column(BigInteger,primary_key=True,autoincrement=True)
    text:Mapped[str]=mapped_column(Text,nullable=False)
    text_metadata:Mapped[dict]=mapped_column(Text,nullable=True)
    embedding:Mapped[list]=mapped_column(Vector(384),nullable=False)

    __table_args__=(
        Index(
            "hnsw_cosine_idx",
            "embedding",
            postgresql_using="hnsw",
            postgresql_with={"m":16, "ef_construction":64},
            postgresql_ops={"embedding":"vector_cosine_ops"}
        ),
    )

#create this table in database
class UserStrick(base):
    __tablename__="UserStrick"
    Id= Column(autoincrement=True,nullable=False,primary_key=True)
    Username=Column(VARCHAR(10), nullable=False)#fk
    first_visit=Column(DATETIME,nullable=False,default=datetime.now())
    last_visit=Column(DATETIME,nullable=False,default=datetime.now())#managable during strick check time.
    Sticks=Column(Integer,nullable=False,default=0)
    status=Column(VARCHAR(20),nullable=False,default="active")#active or strick'''

def getdb():
    db=sessionlocal() 
    try:
        yield db
    finally:
        db.close()       

