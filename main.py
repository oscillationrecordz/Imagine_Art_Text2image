from fastapi import FastAPI, HTTPException, Form, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from io import BytesIO
import io
import base64
import os
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import requests
from PIL import Image

# Initialize FastAPI app
app = FastAPI()

# CORS Middleware for Cross-Origin Requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this for specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Directory for Jinja2 templates
templates = Jinja2Templates(directory="templates")

# MidJourney-like API details
# API_URL = "https://midjourney-like-api.com/v1/images"  # Replace with the actual API URL
# POST https://api.vyro.ai/v2/image/generations

API_URL = "https://api.vyro.ai/v2/image/generations"

# Get API key from environment variable or use placeholder
# Set your API key as an environment variable: export VYRO_API_KEY=your_key_here
# Or create a .env file with: VYRO_API_KEY=your_key_here
SECRET_KEY = os.getenv("VYRO_API_KEY", "YOUR_API_KEY_HERE")  # Replace with your API secret key

class ImagePrompt(BaseModel):
    prompt: str


@app.post("/generate-image")
async def generate_image(
    prompt: str = Form(...),
    style: str = Form("realistic"), 
    aspect_ratio: str = Form("1:1")
):
    try:
        # Prepare the multipart payload
        payload = {
            "prompt": (None, prompt),
            "style": (None, style),
            "aspect_ratio": (None, aspect_ratio),
        }
        headers = {
            "Authorization": f"Bearer {SECRET_KEY}",
        }
        
        # Make the API request
        response = requests.post(API_URL, files=payload, headers=headers)
        
        if response.status_code == 200:
            # Process the image data from the API response
            # Assuming the API returns raw binary image data
            image_data = response.content
            
            # Convert the image to base64 for display in HTML
            img_str = base64.b64encode(image_data).decode("utf-8")
            
            return JSONResponse(content={"prompt": prompt, "style": style, "aspect_ratio": aspect_ratio, "image": img_str})
        else:
            raise HTTPException(
                status_code=response.status_code,
                detail=f"Error from API: {response.text}",
            )
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=f"Error generating image: {str(e)}")


@app.get("/")
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Uncomment this if you want a simple welcome message at the root
# @app.get("/")
# async def root():
#     return {"message": "Welcome to the MidJourney-like Image Generator API!"}
