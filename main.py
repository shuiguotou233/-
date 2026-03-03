from email.policy import default
from importlib.resources import contents

from fastapi import FastAPI,Path,Query
from pydantic import BaseModel,Field
from fastapi.responses import HTMLResponse
from fastapi.responses import FileResponse
from pydantic import BaseModel
from fastapi import FastAPI,HTTPException

app = FastAPI()
# 创建fastapi实例


@app.get("/")
async def root():
    return {"message": "Hello World"}


# # 需求,按id查询新闻 --  1到6
# @app.get("/news/{id}")
# async def get_news(id:int):
#     id_list = [1,2,3,4,5,6,]
#     if id not in id_list:
#         raise HTTPException(status_code=404, detail="Item not found")
#     return {"id":id}






# 接口 -- 响应 html 代码
# @app.get("/html",response_class = HTMLResponse)
# async def get_html():
#     return "<h1>这是一级标题</h1>"


# 接口,返回一张图片内容
# @app.get("/file")
# async def get_file():
#     path = "./files/1.jpeg" #这一行是图片路径
#     return FileResponse(path)


# 需求,定义一个新闻接口 --响应数据格式 id , title , content
# class News(BaseModel):
#     id:int
#     title:str
#     content:str
#
# @app.get("/news/{id}",response_model=News)
# async def get_news(id:int):
#     return {
#         "id":id,
#         "title":f"这是第{id}本书",
#         "content":"比比拉不"
#     }






# 需求,查询新闻 -- 分页 , skip: 跳过的记录数, limit: 返回的记录数
#
# @app.get("/news/news_list)")
# async def get_news_list(
#         skip: int = Query(1,ge=0,description = "yibiyibi",lt=100),
#         limit:int = 10
# ):
#     return {"skip": skip, "limit": limit}


# # 注册:用户名和密码 --要求str
# class User(BaseModel):
#     username: str = Field(default="张三",min_length=2,description = "用户名长度最少2")
#     password: str = Field(min_length=2,max_length = 20)
#
# @app.post("/register")
# async def register(user: User):
#     return user


# class Tushu(BaseModel):
#     name:str = Field(111,min_length=2,max_length=20)
#     zhuozhe:str = Field(min_length=2,max_length=10)
#     chubanshe:str = Field("黑马出版社")
#     price:int = Field("不能为空",ge=1)
#
# @app.get("/abab")
# async def abab(tushu:Tushu):
#     return tushu
