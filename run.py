import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False
    return True

def run_server():
    """Run the FastAPI server"""
    try:
        print("🚀 Starting AI CV Analyzer Pro...")
        print("📡 Server will be available at: http://localhost:8000")
        print("🔧 Press Ctrl+C to stop the server")
        
        subprocess.run([sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"])
    except KeyboardInterrupt:
        print("\n👋 Server stopped!")
    except Exception as e:
        print(f"❌ Error running server: {e}")

if __name__ == "__main__":
    print("🤖 AI CV Analyzer Pro Setup")
    print("=" * 40)
    
    # Install requirements
    if install_requirements():
        print("\n" + "=" * 40)
        run_server()
