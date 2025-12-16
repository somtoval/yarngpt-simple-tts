import os
import tempfile
import requests
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from pydantic import BaseModel
import time

app = FastAPI(title="YarnGPT TTS Wrapper")

class TTSRequest(BaseModel):
    text: str
    voice: str = "Idera"
    response_format: str = "mp3"

API_KEY = os.getenv("YARN_GPT_API_KEY", "sk_live_ibFUm-E2WMbEWnRBpGVU99sNNts-przrIDvzCkY20Gs")
API_URL = "https://yarngpt.ai/api/v1/tts"

def cleanup_temp_file(path: str):
    """Clean up the temporary file after sending."""
    try:
        os.remove(path)
        print(f"Cleaned up temp file: {path}")
    except Exception as e:
        print(f"Error cleaning up {path}: {e}")

@app.post("/tts")
def generate_tts(request: TTSRequest, background_tasks: BackgroundTasks):
    """
    Generate audio from text using YarnGPT TTS service.
    """
    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="API key not configured. Set YARN_GPT_API_KEY environment variable."
        )
    
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "text": request.text,
        "voice": request.voice,
        "response_format": request.response_format
    }
    
    try:
        # INCREASED TIMEOUT: 120 seconds total (60 connect + 60 read)
        start_time = time.time()
        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            stream=False,
            timeout=(60, 120)  # (connect timeout, read timeout)
        )
        elapsed = time.time() - start_time
        print(f"TTS request completed in {elapsed:.2f} seconds")
        
        if response.status_code == 200:
            # Check response size
            content_size = len(response.content)
            print(f"Received {content_size} bytes of audio data")
            
            if content_size < 100:  # Very small response might be an error
                print(f"Warning: Very small response ({content_size} bytes)")
                
            # Create a temporary file
            with tempfile.NamedTemporaryFile(
                mode='wb', 
                suffix='.mp3', 
                delete=False
            ) as tmp_file:
                tmp_file.write(response.content)
                tmp_file_path = tmp_file.name
            
            # Schedule cleanup after sending the file
            background_tasks.add_task(cleanup_temp_file, tmp_file_path)
            
            # Return the file
            return FileResponse(
                path=tmp_file_path,
                filename=f"tts_output.{request.response_format}",
                media_type=f"audio/{request.response_format}"
            )
        else:
            # Try to get error details
            try:
                error_detail = response.json()
            except:
                error_detail = response.text[:500]  # Limit error length
            
            print(f"TTS API error {response.status_code}: {error_detail}")
            raise HTTPException(
                status_code=response.status_code,
                detail=f"YarnGPT API error: {error_detail}"
            )
            
    except requests.exceptions.Timeout as e:
        print(f"Timeout error: {str(e)}")
        raise HTTPException(
            status_code=504, 
            detail=f"TTS service timeout after 120 seconds. Try with shorter text."
        )
    except requests.exceptions.RequestException as e:
        print(f"Request error: {str(e)}")
        raise HTTPException(
            status_code=502, 
            detail=f"Service unavailable: {str(e)}"
        )
    except Exception as e:
        print(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def root():
    return {
        "message": "YarnGPT TTS API", 
        "endpoint": "POST /tts with JSON body",
        "parameters": {
            "text": "string (required)",
            "voice": "string (default: Idera)",
            "response_format": "string (default: mp3)"
        }
    }

@app.get("/health")
def health_check():
    """Quick health check endpoint"""
    return {
        "status": "healthy", 
        "timestamp": time.time(),
        "api_key_set": bool(API_KEY)
    }

if __name__ == "__main__":
    import uvicorn
    
    # You can also increase uvicorn timeout settings if needed
    uvicorn.run(
        app, 
        host="0.0.0.0", 
        port=8000,
        timeout_keep_alive=120,  # Keep-alive timeout
        # log_level="debug"  # Uncomment for detailed logs
    )