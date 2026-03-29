from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 模擬資料庫
users = []

# 資料模型
class User(BaseModel):
    name: str

# 首頁測試
@app.get("/")
def read_root():
    return {"message": "FastAPI is running"}

# 取得所有使用者
@app.get("/users")
def get_users():
    return users

# 取得單一使用者
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    return {"error": "User not found"}

# 新增使用者
@app.post("/users")
def create_user(user: User):
    new_user = {
        "id": len(users) + 1,
        "name": user.name
    }
    users.append(new_user)
    return new_user

# 修改使用者
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for user in users:
        if user["id"] == user_id:
            user["name"] = updated_user.name
            return {"message": "User updated", "user": user}
    return {"error": "User not found"}

# 刪除使用者
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for i, user in enumerate(users):
        if user["id"] == user_id:
            deleted = users.pop(i)
            return {"message": "User deleted", "user": deleted}
    return {"error": "User not found"}