import os
from pathlib import Path
from deepagents.backends import FilesystemBackend
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Đường dẫn workspace
WORKSPACE_DIR = Path("./workspace").resolve()
WORKSPACE_DIR.mkdir(exist_ok=True)

def create_backend(runtime):
    """Tạo FilesystemBackend cho workspace"""
    return FilesystemBackend(
        root_dir=str(WORKSPACE_DIR),
        virtual_mode=True
    )

# Model configuration - Sử dụng OpenAI
MODEL = os.getenv("MODEL", "gpt-4o")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY không được tìm thấy. "
        "Vui lòng đặt OPENAI_API_KEY trong file .env hoặc environment variable."
    )

