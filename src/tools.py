from langchain.tools import tool
import subprocess
from pathlib import Path
from src.config import WORKSPACE_DIR

@tool
def execute_shell(
    command: str,
    working_dir: str = None
) -> str:
    """
    Thực thi lệnh shell trong workspace.
    
    Args:
        command: Lệnh shell cần thực thi
        working_dir: Thư mục làm việc (mặc định là workspace)
    
    Returns:
        Kết quả thực thi lệnh
    """
    if working_dir is None:
        working_dir = str(WORKSPACE_DIR)
    
    # Đảm bảo working_dir nằm trong workspace
    working_path = Path(working_dir).resolve()
    workspace_path = WORKSPACE_DIR.resolve()
    
    if not str(working_path).startswith(str(workspace_path)):
        return f"Error: Working directory must be within workspace. Workspace: {workspace_path}, Requested: {working_path}"
    
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=working_dir,
            capture_output=True,
            text=True,
            timeout=300  # 5 minutes timeout
        )
        
        output = f"Exit code: {result.returncode}\n"
        if result.stdout:
            output += f"STDOUT:\n{result.stdout}\n"
        if result.stderr:
            output += f"STDERR:\n{result.stderr}\n"
        
        return output
    except subprocess.TimeoutExpired:
        return "Error: Command execution timeout (5 minutes)"
    except Exception as e:
        return f"Error executing command: {str(e)}"

