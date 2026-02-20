"""
AI Career Guidance System
Application Entry Point
"""

from app import app
import os

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print("=" * 60)
    print("🚀 AI-Powered Career Guidance System")
    print("=" * 60)
    print(f"🌐 Server running at: http://localhost:{port}")
    print(f"📊 Environment: {os.environ.get('FLASK_ENV', 'development')}")
    print(f"🔧 Debug mode: {debug}")
    print("=" * 60)
    print("\n✨ Press CTRL+C to stop the server\n")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
