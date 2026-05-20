from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import subprocess
import sys
import os
from datetime import datetime

app = FastAPI(title="GROWW Pulse Analyzer API", version="1.0.0")

# Enable CORS for Vercel/Next.js frontend calls
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Lock down to Vercel domains in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
MAIN_SCRIPT = os.path.join(ROOT_DIR, 'main.py')
WEEKLY_PULSE_FILE = os.path.join(ROOT_DIR, 'Phase_4_Note_Generator', 'output', 'weekly_pulse.md')

def run_pipeline_task(email: str, name: str):
    cmd = [
        sys.executable, MAIN_SCRIPT,
        "--phase", "0",
        "--email", email,
        "--name", name
    ]
    try:
        print(f"[{datetime.now()}] Background process started for {email}")
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"[{datetime.now()}] Background process completed successfully!")
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"[{datetime.now()}] Background process failed!")
        print(e.stderr or e.stdout)

@app.post("/api/run-pipeline")
def trigger_pipeline(email: str, name: str = "Suvadeep", background_tasks: BackgroundTasks = None):
    if not email:
        raise HTTPException(status_code=400, detail="Email is required")
        
    if background_tasks:
        background_tasks.add_task(run_pipeline_task, email, name)
    else:
        # Fallback to synchronous run if background task loader fails
        run_pipeline_task(email, name)
        
    return {
        "success": True,
        "message": "GROWW review analyzer pipeline has been successfully triggered in the background on Railway!"
    }

@app.get("/api/weekly-pulse")
def get_weekly_pulse():
    if not os.path.exists(WEEKLY_PULSE_FILE):
        raise HTTPException(status_code=404, detail="Weekly pulse report not generated yet. Please run the pipeline first.")
    
    try:
        with open(WEEKLY_PULSE_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
        return {"content": content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to read report: {str(e)}")

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    # Use PORT environment variable dynamically (Railway injects this)
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
