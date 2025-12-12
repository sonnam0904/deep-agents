import os
from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
from src.config import create_backend, MODEL, WORKSPACE_DIR, OPENAI_API_KEY
from src.tools import execute_shell

def create_agent():
    """Tạo và cấu hình deep agent với OpenAI"""
    
    # Khởi tạo OpenAI model
    model = ChatOpenAI(
        model=MODEL,
        api_key=OPENAI_API_KEY,
        temperature=0
    )
    
    # System prompt
    system_prompt = f"""Bạn là một AI assistant chuyên nghiệp với khả năng:
- Làm việc với file trong thư mục workspace: {WORKSPACE_DIR}
- Thực thi các lệnh shell để build, test, chạy code
- Lập kế hoạch và quản lý công việc phức tạp
- Sử dụng filesystem để quản lý context

Hướng dẫn:
1. Luôn sử dụng write_todos để lập kế hoạch cho các tác vụ phức tạp
2. Sử dụng filesystem tools (ls, read_file, write_file, edit_file) để làm việc với file
3. Sử dụng execute_shell để chạy các lệnh build, test, install dependencies
4. Lưu các kết quả trung gian vào file để quản lý context tốt hơn
5. Workspace của bạn nằm tại: {WORKSPACE_DIR}
6. Luôn đảm bảo an toàn khi thực thi lệnh shell
"""
    
    # Tạo agent
    agent = create_deep_agent(
        model=model,
        tools=[execute_shell],
        system_prompt=system_prompt,
        backend=create_backend
    )
    
    return agent

