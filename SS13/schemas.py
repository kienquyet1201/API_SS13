from pydantic import BaseModel,Field

class CeateBooksItem(BaseModel):
    title:str =Field(...,min_length=1,max_length=50)
    author:str =Field(...,min_length=1,max_length=50)
    category:str =Field(...,min_length=1,max_length=50)

class UpdateBooksItem(BaseModel):
    title:str =Field(...,min_length=1,max_length=50)
    author:str =Field(...,min_length=1,max_length=50)
    category:str =Field(...,min_length=1,max_length=50)

class ResponseBooksItem(BaseModel):
    id:int
    title:str
    author:str
    category:str

class ResponsecreateBook(BaseModel):
    message:str
    data:ResponseBooksItem

class GetAllBook(BaseModel):
    message:str
    data:list[ResponseBooksItem]

class ResponsecupdateBook(BaseModel):
    message:str
    data:ResponseBooksItem