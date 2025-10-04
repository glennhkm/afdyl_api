"""
Main API entry point for Vercel deployment
"""
from app import create_app

app = create_app()

# This is required for Vercel
if __name__ == "__main__":
    app.run()
