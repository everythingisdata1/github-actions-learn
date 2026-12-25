import uvicorn
from fastapi import FastAPI, APIRouter

import app_config

# Loading Application Configuration
config_data = app_config.get_app_config()

print("Application:", config_data.app_name)
print("Port:", config_data.port)
print("API Prefix:", config_data.api_prefix)

# Initialize Router API
router_app = APIRouter(prefix=config_data.api_prefix)


# Define API endpoint
@router_app.get("/greetings")
def greetings():
    return {
        "message": f"FastAPI :: {config_data.app_name}"
    }


# Initialize FastAPI application
app = FastAPI(
    title=config_data.app_name,
    debug=config_data.debug
)

# Register Router
app.include_router(router_app)

# Application Entry Point
if __name__ == "__main__":
    print("Starting GitHub Action Demo application...")

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=config_data.port,
        reload=True
    )
