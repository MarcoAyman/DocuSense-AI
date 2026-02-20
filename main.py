# main.py (Updated for Linux/Mac/Windows compatibility)
import subprocess
import sys
import time
import os
from dotenv import load_dotenv

# 1. Load env vars explicitly into the current process
load_dotenv()

def launch_system():
    print("🚀 Starting the Code Llama RAG System...")

    # DEBUG: Check if key exists before starting
    if not os.getenv("GROQ_API_KEY"):
        print("❌ CRITICAL ERROR: GROQ_API_KEY not found in environment!")
        print("   Please create a .env file in the root folder with: GROQ_API_KEY=gsk_...")
        return

    # 2. Start FastAPI Backend
    # Pass the current environment (with the loaded API key) to the subprocess
    env = os.environ.copy()
    
    backend_cmd = [sys.executable, "-m", "uvicorn", "FastAPI.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
    
    print("⚡ Starting Backend...")
    backend_process = subprocess.Popen(
        backend_cmd,
        env=env  # <--- Crucial: Pass the loaded env vars
    )
    print("✅ Backend starting on http://localhost:8000")

    # Wait for backend to load
    time.sleep(3)

    # 3. Start Frontend
    frontend_dir = os.path.join(os.getcwd(), "REACT")
    
    if os.path.exists(frontend_dir):
        print("⚡ Starting Frontend (Vite)...")
        
        # FIX FOR LINUX: Use shell=False and pass list
        # OR use shell=True and pass a single string "npm run dev"
        # We will use the list method with shell=False for best compatibility
        frontend_cmd = ["npm", "run", "dev"]
        
        # On Windows, npm is a .cmd file, so we need shell=True. 
        # On Linux/Mac, we need shell=False for lists.
        is_windows = sys.platform == "win32"
        
        frontend_process = subprocess.Popen(
            frontend_cmd, 
            cwd=frontend_dir, 
            shell=is_windows # False for Linux, True for Windows
        )
    else:
        print("❌ Error: 'frontend' folder not found.")
        frontend_process = None

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Shutting down system...")
        backend_process.terminate()
        if frontend_process:
            frontend_process.terminate()
        print("👋 Goodbye!")

if __name__ == "__main__":
    launch_system()
