"""
Entry point cho GUI application
Chạy: streamlit run gui.py
hoặc: python gui.py
"""
import subprocess
import sys
from pathlib import Path

if __name__ == "__main__":
    # Kiểm tra xem streamlit đã được cài đặt chưa
    try:
        import streamlit
    except ImportError:
        print("Streamlit chưa được cài đặt. Đang cài đặt...")
        subprocess.run([sys.executable, "-m", "pip", "install", "streamlit"])
    
    # Run streamlit app
    app_path = Path(__file__).parent / "src" / "gui" / "app.py"
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        str(app_path),
        "--server.port=8501",
        "--server.address=localhost"
    ])

