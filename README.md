# Imagine Art

Imagine Art is a text-to-image generation project. It allows users to generate images from text prompts using state-of-the-art AI models.

## Features
- Generate images from text prompts
- Web interface for easy interaction
- Powered by FastAPI and modern AI libraries
- Uses Vyro.ai API for image generation

## Getting Your API Key

This project uses the **Vyro.ai API** for image generation. Follow these steps to obtain your API key:

### Step 1: Visit Vyro.ai
1. Navigate to the [Vyro.ai website](https://vyro.ai) or their developer portal
2. Look for the "Sign Up" or "Get Started" option

### Step 2: Create an Account
1. Register for a new account using your email address
2. Verify your email if required
3. Complete the registration process

### Step 3: Access the API Dashboard
1. Log in to your Vyro.ai account
2. Navigate to the **API** or **Developer** section in your dashboard
3. Look for **API Keys** or **Credentials** section

### Step 4: Generate Your API Key
1. Click on **"Create API Key"** or **"Generate New Key"**
2. Provide a name for your API key (e.g., "Imagine Art Project")
3. Copy the generated API key (it should start with `vk-`)
4. **Important**: Store this key securely - you won't be able to see it again after closing the dialog

### Step 5: Configure Your API Key

You have two options to configure your API key:

#### Option A: Update main.py (Quick Setup)
1. Open `main.py` in a text editor
2. Find the line: `SECRET_KEY = "vk-0kD3qQzZdDeq3KJSibsNIR3q2QN8aJl4yy8Pu5QDUneCy"`
3. Replace the value with your API key:
   ```python
   SECRET_KEY = "vk-YOUR_API_KEY_HERE"
   ```

#### Option B: Use Environment Variable (Recommended for Security)
1. Create a `.env` file in the project root (if it doesn't exist)
2. Add your API key:
   ```
   VYRO_API_KEY=vk-YOUR_API_KEY_HERE
   ```
3. Update `main.py` to read from environment:
   ```python
   import os
   SECRET_KEY = os.getenv("VYRO_API_KEY", "your-default-key-here")
   ```

### Available Styles
The API supports the following styles (as defined in `api.txt`):
- `anime`
- `realistic`
- `flux-schnell`
- `flux-dev-fast`
- `flux-dev`
- `imagine-turbo`

### API Endpoint
- **API URL**: `https://api.vyro.ai/v2/image/generations`
- **Method**: POST
- **Authentication**: Bearer token (your API key)

### Security Notes
⚠️ **Important Security Tips:**
- Never commit your API key to version control (Git)
- Don't share your API key publicly
- Consider using environment variables for production
- The `secret_key.txt` file is already in `.gitignore` to prevent accidental commits

## Setup

### Prerequisites
- Python 3.8 or higher
- A Vyro.ai API key (see [Getting Your API Key](#getting-your-api-key) section above)

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd "Imagine Art"
   ```

2. **Create and activate a virtual environment (Recommended):**
   ```bash
   # Windows
   python -m venv env
   .\env\Scripts\activate
   
   # Linux/Mac
   python -m venv env
   source env/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure your API key:**
   - Follow the steps in the [Getting Your API Key](#getting-your-api-key) section
   - Update `main.py` with your API key or set it as an environment variable

5. **Run the application:**
   ```bash
   # Using uvicorn (recommended)
   uvicorn main:app --reload
   
   # Or using Python directly
   python main.py
   ```

6. **Access the application:**
   - Open your browser and navigate to `http://localhost:8000`
   - The web interface will be available for generating images

## Usage
- Open your browser and go to the provided local address (see terminal output).
- Enter a text prompt and generate an image.

## Project Structure
- `main.py`: Main application entry point
- `templates/`: HTML templates for the web interface
- `env/`: (Optional) Python virtual environment
- `api.txt`: Available style options for image generation
- `requirements.txt`: Python dependencies

## Troubleshooting

### API Key Issues
- **Error: "401 Unauthorized" or "Invalid API Key"**
  - Verify your API key is correct and starts with `vk-`
  - Make sure there are no extra spaces when copying the key
  - Check if your API key has expired or been revoked in the Vyro.ai dashboard

### Connection Issues
- **Error: "Connection Error" or "Timeout"**
  - Check your internet connection
  - Verify the API endpoint is accessible: `https://api.vyro.ai/v2/image/generations`
  - Check if Vyro.ai service is operational

### Installation Issues
- **ModuleNotFoundError**
  - Make sure you've activated your virtual environment
  - Run `pip install -r requirements.txt` again
  - Check that you're using Python 3.8 or higher

### Port Already in Use
- **Error: "Address already in use"**
  - Change the port: `uvicorn main:app --reload --port 8001`
  - Or stop the process using port 8000

## Additional Resources
- [Vyro.ai Documentation](https://vyro.ai) - Official API documentation
- [FastAPI Documentation](https://fastapi.tiangolo.com/) - Web framework documentation

## License
MIT 