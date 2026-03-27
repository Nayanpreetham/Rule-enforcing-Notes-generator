import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from api.routes import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)