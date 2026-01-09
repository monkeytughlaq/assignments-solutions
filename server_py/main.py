#!/usr/bin/env python3
import sys
import os

# Add parent directory to path to enable imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import uvicorn
from server_py.app import app

if __name__ == "__main__":
    PORT = 3000
    print(f"Server is running on port {PORT}")
    uvicorn.run(app, host="0.0.0.0", port=PORT)
