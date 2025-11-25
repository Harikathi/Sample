from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.wsgi import WSGIMiddleware
from flask import Flask

# Create Flask app
flask_app = Flask(__name__)

@flask_app.route("/flask/")
def flask_home():
    return "Hello from Flask!"

@flask_app.route("/flask/about")
def flask_about():
    return "This is the Flask side of the backend."

# Create FastAPI app
app = FastAPI()

# Allow frontend JS to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For testing, allow all origins
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return " FastAPI Backend!"

@app.get("/hello/{name}")
def say_hello(name: str):
    return f"Hello, {name}! Welcome to FastAPI."


@app.get("/about")
def about():
    return "This is the FastAPI backend."

@app.get("/status")
def status():
    return "FastAPI server is running fine 🚀"

# Mount the Flask app under /flask
app.mount("/flask", WSGIMiddleware(flask_app))

# Example FastAPI route
@app.get("/api")
async def root():
    return {"message": "Hello from FastAPI!"}