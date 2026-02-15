from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from pymongo import MongoClient
from bson import ObjectId

app = FastAPI()

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["crud_db"]
collection = db["users"]

templates = Jinja2Templates(directory="templates")

# Home Page
@app.get("/")
def read_root(request: Request):
    users = list(collection.find())
    return templates.TemplateResponse("index.html", {
        "request": request,
        "users": users
    })

# Create User
@app.post("/add")
def add_user(name: str = Form(...), email: str = Form(...)):
    collection.insert_one({"name": name, "email": email})
    return RedirectResponse("/", status_code=303)

# Delete User
@app.get("/delete/{id}")
def delete_user(id: str):
    collection.delete_one({"_id": ObjectId(id)})
    return RedirectResponse("/", status_code=303)

# Update User
@app.post("/update/{id}")
def update_user(id: str, name: str = Form(...), email: str = Form(...)):
    collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"name": name, "email": email}}
    )
    return RedirectResponse("/", status_code=303)
