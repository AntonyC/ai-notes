# from fastapi import FastAPI
# import uvicorn
#
# # 1.创建对象
# app = FastAPI()
#
# # fastapi找接口的顺序是从上往下找的，因为定义的/rrot/test/把test当作了id去进行识别
# @app.get("/root/{id}")
# async def root(id: int):
#     print("这是第二个接口")
#     return {"hello": "world"}
#
#
# @app.get("/root/test")
# async def root():
#     print("这是第一个接口")
#     return {"hello": "world"}
#
#
#
# if __name__ == '__main__':
#     uvicorn.run(app, host="127.0.0.1", port=8000)


from enum import Enum

import uvicorn
from fastapi import FastAPI, Path, Query
from typing import Annotated


class ModelName(str, Enum):
    English = "English"
    Chinese = "Chinese"
    French = "French"


app = FastAPI()


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.English:
        return {"model_name": model_name, "message": "This is an English model"}

    if model_name.value == "Chinese":
        return {"model_name": model_name, "message": "This is a Chinese model"}

    return {"model_name": model_name, "message": "This is a French model"}


@app.get("/users/{id}")
async def get_user(
        id: Annotated[int, Path(description="用户id")]):  # Annotated[int, Path()]第一个参数必须是数据类型，后续的都是元数据
    return {"id": id, "message": f"这是用户id为{id}的人"}



fake_items_db = [{"item_name": "苹果"},{"item_name": "香蕉"},{"item_name": "橙子"},{"item_name": "笔记本电脑"},{"item_name": "无线鼠标"},{"item_name": "蓝牙耳机"},{"item_name": "纯棉T恤"},{"item_name": "休闲裤"},{"item_name": "保温杯"},{"item_name": "充电宝"}]


@app.get("/items/")  # 因为参数有默认值，没有{}代表的就是查询参数（?skip=1&limit=10）
async def read_item(skip: int = 0,
                    limit: Annotated[int, Query(description="条数")] = 5): # 查询0-10条数据, 必须要用=去进行默认值设置
    return fake_items_db[skip : skip + limit]


if __name__ == '__main__':
    uvicorn.run(app, host="127.0.0.1", port=8000)
