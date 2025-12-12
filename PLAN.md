# Kế hoạch xây dựng ứng dụng Deep Agent với Local Execution

## Tổng quan

Xây dựng một ứng dụng sử dụng Deep Agents của LangChain với khả năng:
- Thực thi local (local execution)
- Làm việc với file local (local file operations)
- Thư mục làm việc: `workspace`

## Mục tiêu

1. Tạo một Deep Agent có thể thực thi các tác vụ phức tạp
2. Agent có thể đọc, ghi, chỉnh sửa file trong thư mục `workspace`
3. Agent có thể thực thi các lệnh shell local
4. Agent có khả năng planning và quản lý context thông qua filesystem

## Kiến trúc

### 1. Backend Configuration

**FilesystemBackend** - Sử dụng local filesystem:
- Root directory: `./workspace` (hoặc đường dẫn tuyệt đối)
- Virtual mode: `True` (sandbox trong root directory)
- Cho phép agent đọc/ghi file trong workspace

```python
from deepagents.backends import FilesystemBackend

backend = FilesystemBackend(
    root_dir="./workspace",
    virtual_mode=True
)
```

### 2. Tools cần thiết

#### 2.1. Built-in Tools (tự động có)
- `write_todos`: Quản lý danh sách công việc
- `ls`: Liệt kê file trong filesystem
- `read_file`: Đọc file
- `write_file`: Ghi file mới
- `edit_file`: Chỉnh sửa file
- `glob`: Tìm file theo pattern
- `grep`: Tìm kiếm trong file

#### 2.2. Custom Tools cần thêm

**Shell Execution Tool:**
```python
@tool
def execute_shell(command: str, working_dir: str = "./workspace") -> str:
    """Thực thi lệnh shell trong thư mục làm việc"""
    # Thực thi command trong workspace
    pass
```

**File Operations:**
- Các tool filesystem đã có sẵn, chỉ cần cấu hình backend

### 3. Cấu trúc thư mục

```
DeepAgent/
├── workspace/              # Thư mục làm việc của agent
│   ├── .gitignore
│   └── ...                 # Các file agent tạo ra
├── src/
│   ├── __init__.py
│   ├── agent.py           # Khởi tạo deep agent
│   ├── tools.py            # Custom tools
│   ├── config.py           # Cấu hình
│   └── gui/                # GUI application
│       ├── __init__.py
│       ├── app.py          # Main GUI app (Streamlit/Gradio)
│       ├── components.py   # UI components
│       └── file_explorer.py # File tree viewer
├── requirements.txt
├── .env                    # API keys
├── main.py                 # Entry point (CLI)
├── gui.py                  # Entry point (GUI)
└── PLAN.md
```

## Implementation Steps

### Phase 1: Setup cơ bản

#### Step 1.1: Cài đặt dependencies
- [ ] Tạo `requirements.txt` với các package:
  - `deepagents`
  - `langchain`
  - `langgraph`
  - `python-dotenv` (cho .env)

#### Step 1.2: Cấu hình môi trường
- [ ] Tạo file `.env` với API keys:
  - `ANTHROPIC_API_KEY` hoặc `OPENAI_API_KEY`
- [ ] Tạo thư mục `workspace/` nếu chưa có

#### Step 1.3: Tạo cấu trúc project
- [ ] Tạo thư mục `src/`
- [ ] Tạo các file cơ bản: `config.py`, `tools.py`, `agent.py`

### Phase 2: Implement Backend và Tools

#### Step 2.1: Cấu hình FilesystemBackend
- [ ] Tạo hàm khởi tạo backend trong `src/config.py`
- [ ] Cấu hình root_dir trỏ đến `workspace/`
- [ ] Bật virtual_mode để sandbox

#### Step 2.2: Tạo Shell Execution Tool
- [ ] Implement `execute_shell` tool trong `src/tools.py`
- [ ] Xử lý security: chỉ cho phép chạy trong workspace
- [ ] Xử lý error handling
- [ ] Có thể thêm human-in-the-loop cho các lệnh nguy hiểm

#### Step 2.3: Tạo các custom tools khác (nếu cần)
- [ ] File validation tools
- [ ] Code execution tools (nếu cần chạy code)

### Phase 3: Tạo Deep Agent

#### Step 3.1: Khởi tạo Agent
- [ ] Import và cấu hình model (Claude hoặc OpenAI)
- [ ] Tạo agent với `create_deep_agent()`
- [ ] Cấu hình backend
- [ ] Thêm custom tools

#### Step 3.2: System Prompt
- [ ] Viết system prompt phù hợp với use case
- [ ] Hướng dẫn agent sử dụng workspace
- [ ] Hướng dẫn sử dụng tools

#### Step 3.3: Cấu hình Human-in-the-Loop (optional)
- [ ] Cấu hình interrupt_on cho các tool nguy hiểm
- [ ] Setup checkpointer (MemorySaver)

### Phase 4: Main Application

#### Step 4.1: Tạo entry point
- [ ] Tạo `main.py` với CLI interface
- [ ] Hỗ trợ interactive mode
- [ ] Hỗ trợ single command mode

#### Step 4.2: Error Handling
- [ ] Xử lý lỗi API
- [ ] Xử lý lỗi file operations
- [ ] Xử lý lỗi shell execution

#### Step 4.3: Logging và Monitoring
- [ ] Setup logging
- [ ] Log các tool calls
- [ ] Log token usage (nếu có)

### Phase 5: Testing và Documentation

#### Step 5.1: Testing
- [ ] Test file operations (read, write, edit)
- [ ] Test shell execution
- [ ] Test planning và todos
- [ ] Test với các use case thực tế

#### Step 5.2: Documentation
- [ ] Viết README.md
- [ ] Document các tools
- [ ] Ví dụ sử dụng

### Phase 6: Xây dựng GUI Chat Interface

#### Step 6.1: Chọn framework và setup
- [ ] Chọn GUI framework (Streamlit hoặc Gradio - khuyến nghị Streamlit)
- [ ] Cài đặt dependencies cho GUI
- [ ] Tạo cấu trúc thư mục `src/gui/`

#### Step 6.2: Thiết kế giao diện
- [ ] Thiết kế layout: sidebar (file explorer) + main area (chat)
- [ ] Tạo file explorer component để hiển thị workspace
- [ ] Tạo chat interface với message history
- [ ] Thêm input area cho user messages

#### Step 6.3: Tích hợp Agent với GUI
- [ ] Kết nối agent với GUI backend
- [ ] Xử lý streaming responses (nếu có)
- [ ] Hiển thị tool calls và execution status
- [ ] Xử lý errors và loading states

#### Step 6.4: File Explorer Features
- [ ] Hiển thị file tree của workspace
- [ ] Refresh file tree khi có thay đổi
- [ ] Click để xem file content
- [ ] Highlight file đang được agent thao tác

#### Step 6.5: Chat Features
- [ ] Message history với user/agent roles
- [ ] Markdown rendering cho code và responses
- [ ] Syntax highlighting cho code blocks
- [ ] Copy/paste functionality
- [ ] Clear conversation button

#### Step 6.6: Advanced Features
- [ ] Real-time file tree updates
- [ ] Show agent's todos/planning
- [ ] Display tool execution logs
- [ ] Settings panel (model selection, API keys)
- [ ] Export conversation history

## Chi tiết Implementation

### 1. File: `src/config.py`

```python
import os
from pathlib import Path
from deepagents.backends import FilesystemBackend

# Đường dẫn workspace
WORKSPACE_DIR = Path("./workspace").resolve()
WORKSPACE_DIR.mkdir(exist_ok=True)

def create_backend(runtime):
    """Tạo FilesystemBackend cho workspace"""
    return FilesystemBackend(
        root_dir=str(WORKSPACE_DIR),
        virtual_mode=True
    )

# Model configuration
MODEL = os.getenv("MODEL", "claude-sonnet-4-5-20250929")
```

### 2. File: `src/tools.py`

```python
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
    if not str(working_path).startswith(str(WORKSPACE_DIR.resolve())):
        return f"Error: Working directory must be within workspace"
    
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
```

### 3. File: `src/agent.py`

```python
import os
from deepagents import create_deep_agent
from langchain.chat_models import init_chat_model
from src.config import create_backend, MODEL, WORKSPACE_DIR
from src.tools import execute_shell

def create_agent():
    """Tạo và cấu hình deep agent"""
    
    # Khởi tạo model
    model = init_chat_model(model=MODEL)
    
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
"""
    
    # Tạo agent
    agent = create_deep_agent(
        model=model,
        tools=[execute_shell],
        system_prompt=system_prompt,
        backend=create_backend
    )
    
    return agent
```

### 4. File: `main.py`

```python
import sys
from src.agent import create_agent

def main():
    """Entry point của ứng dụng"""
    agent = create_agent()
    
    if len(sys.argv) > 1:
        # Single command mode
        query = " ".join(sys.argv[1:])
        result = agent.invoke({
            "messages": [{"role": "user", "content": query}]
        })
        print(result["messages"][-1].content)
    else:
        # Interactive mode
        print("Deep Agent CLI - Nhập 'exit' để thoát")
        print(f"Workspace: {agent.workspace_dir if hasattr(agent, 'workspace_dir') else 'N/A'}\n")
        
        while True:
            try:
                user_input = input("> ")
                if user_input.lower() in ['exit', 'quit', 'q']:
                    break
                
                if not user_input.strip():
                    continue
                
                result = agent.invoke({
                    "messages": [{"role": "user", "content": user_input}]
                })
                
                print("\n" + result["messages"][-1].content + "\n")
                
            except KeyboardInterrupt:
                print("\n\nThoát...")
                break
            except Exception as e:
                print(f"Lỗi: {e}")

if __name__ == "__main__":
    main()
```

### 5. File: `src/gui/app.py` (Streamlit)

```python
import streamlit as st
from pathlib import Path
import os
from src.agent import create_agent
from src.config import WORKSPACE_DIR
from src.gui.components import render_file_explorer, render_chat_message
from src.gui.file_explorer import get_file_tree, watch_workspace

# Page config
st.set_page_config(
    page_title="Deep Agent Chat",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "agent" not in st.session_state:
    st.session_state.agent = create_agent()
    st.session_state.messages = []
    st.session_state.file_tree = {}

# Sidebar - File Explorer
with st.sidebar:
    st.title("📁 Workspace")
    st.caption(f"Thư mục: `{WORKSPACE_DIR}`")
    
    # Refresh button
    if st.button("🔄 Refresh", use_container_width=True):
        st.session_state.file_tree = get_file_tree(WORKSPACE_DIR)
        st.rerun()
    
    # File tree
    st.subheader("File Tree")
    file_tree = get_file_tree(WORKSPACE_DIR)
    selected_file = render_file_explorer(file_tree, WORKSPACE_DIR)
    
    # Show selected file content
    if selected_file:
        st.divider()
        st.subheader("File Preview")
        try:
            file_path = WORKSPACE_DIR / selected_file
            if file_path.is_file():
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                st.code(content, language=file_path.suffix[1:] if file_path.suffix else None)
        except Exception as e:
            st.error(f"Không thể đọc file: {e}")

# Main area - Chat Interface
st.title("🤖 Deep Agent Chat")
st.caption("Tương tác với AI agent để làm việc với workspace")

# Chat messages
chat_container = st.container()
with chat_container:
    for message in st.session_state.messages:
        render_chat_message(message)

# Chat input
if prompt := st.chat_input("Nhập câu hỏi hoặc yêu cầu của bạn..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Get agent response
    with st.chat_message("assistant"):
        with st.spinner("Đang xử lý..."):
            try:
                # Invoke agent
                result = st.session_state.agent.invoke({
                    "messages": [{"role": "user", "content": prompt}]
                })
                
                response = result["messages"][-1].content
                
                # Display response
                st.markdown(response)
                
                # Add to messages
                st.session_state.messages.append({"role": "assistant", "content": response})
                
                # Refresh file tree if needed
                st.session_state.file_tree = get_file_tree(WORKSPACE_DIR)
                
            except Exception as e:
                error_msg = f"Lỗi: {str(e)}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    st.rerun()

# Clear button
if st.button("🗑️ Clear Conversation", type="secondary"):
    st.session_state.messages = []
    st.rerun()
```

### 6. File: `src/gui/components.py`

```python
import streamlit as st
from pathlib import Path
from typing import Dict, List, Optional

def render_file_explorer(file_tree: Dict, workspace_dir: Path) -> Optional[str]:
    """Render file tree và trả về file được chọn"""
    selected = None
    
    def render_tree(items: Dict, prefix: str = "", depth: int = 0):
        nonlocal selected
        if depth > 5:  # Limit depth
            return
        
        for name, value in sorted(items.items()):
            if isinstance(value, dict):
                # Directory
                with st.expander(f"📁 {name}", expanded=False):
                    render_tree(value, f"{prefix}/{name}", depth + 1)
            else:
                # File
                file_path = f"{prefix}/{name}" if prefix else name
                if st.button(f"📄 {name}", key=f"file_{file_path}", use_container_width=True):
                    selected = file_path
    
    render_tree(file_tree)
    return selected

def render_chat_message(message: Dict):
    """Render một message trong chat"""
    role = message.get("role", "user")
    content = message.get("content", "")
    
    with st.chat_message(role):
        st.markdown(content)
        
        # Show tool calls if available
        if "tool_calls" in message:
            with st.expander("🔧 Tool Calls"):
                for tool_call in message["tool_calls"]:
                    st.json(tool_call)
```

### 7. File: `src/gui/file_explorer.py`

```python
from pathlib import Path
from typing import Dict, Any
import os

def get_file_tree(root_dir: Path, max_depth: int = 5) -> Dict[str, Any]:
    """
    Tạo cấu trúc file tree từ thư mục root
    
    Returns:
        Dict với cấu trúc: {"folder": {"file.txt": None, "subfolder": {...}}}
    """
    tree = {}
    
    def build_tree(path: Path, depth: int = 0) -> Dict:
        if depth > max_depth:
            return {}
        
        result = {}
        
        try:
            if path.is_dir():
                for item in sorted(path.iterdir()):
                    # Skip hidden files/folders
                    if item.name.startswith('.'):
                        continue
                    
                    if item.is_dir():
                        result[item.name] = build_tree(item, depth + 1)
                    else:
                        result[item.name] = None  # File
        except PermissionError:
            pass
        
        return result
    
    return build_tree(root_dir)

def watch_workspace(workspace_dir: Path, callback):
    """
    Watch workspace directory cho file changes
    Sử dụng watchdog library
    """
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
    
    class WorkspaceHandler(FileSystemEventHandler):
        def on_any_event(self, event):
            callback()
    
    event_handler = WorkspaceHandler()
    observer = Observer()
    observer.schedule(event_handler, str(workspace_dir), recursive=True)
    observer.start()
    
    return observer
```

### 8. File: `gui.py` (Entry point cho GUI)

```python
"""
Entry point cho GUI application
Chạy: streamlit run gui.py
"""
import subprocess
import sys

if __name__ == "__main__":
    # Run streamlit app
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        "src/gui/app.py",
        "--server.port=8501",
        "--server.address=localhost"
    ])
```

### 9. File: `requirements.txt`

```
deepagents>=0.1.0
langchain>=0.3.0
langgraph>=0.2.0
python-dotenv>=1.0.0
streamlit>=1.28.0
watchdog>=3.0.0
```

```
deepagents>=0.1.0
langchain>=0.3.0
langgraph>=0.2.0
python-dotenv>=1.0.0
streamlit>=1.28.0
watchdog>=3.0.0
```

### 10. File: `.env.example`

```
# Model Provider (chọn một)
ANTHROPIC_API_KEY=your-anthropic-api-key
# hoặc
OPENAI_API_KEY=your-openai-api-key

# Model (optional, mặc định: claude-sonnet-4-5-20250929)
MODEL=claude-sonnet-4-5-20250929
```

## Security Considerations

1. **Shell Execution:**
   - Chỉ cho phép chạy trong workspace
   - Có timeout để tránh lệnh chạy vô hạn
   - Có thể thêm whitelist/blacklist commands

2. **File Operations:**
   - Virtual mode đảm bảo agent chỉ truy cập trong workspace
   - Không cho phép truy cập file ngoài workspace

3. **Human-in-the-Loop:**
   - Có thể cấu hình interrupt_on cho execute_shell
   - Yêu cầu approval trước khi chạy các lệnh nguy hiểm

## Use Cases

1. **Code Generation và Execution:**
   - Agent tạo code trong workspace
   - Chạy tests, build project
   - Fix lỗi dựa trên kết quả

2. **File Management:**
   - Tổ chức file trong workspace
   - Refactor code
   - Tạo documentation

3. **Project Setup:**
   - Khởi tạo project mới
   - Cài đặt dependencies
   - Cấu hình build system

4. **GUI Chat Interface:**
   - Tương tác trực quan với agent qua chat
   - Xem và quản lý file trong workspace
   - Theo dõi tiến trình và tool calls
   - Preview file content trực tiếp trong GUI

## GUI Features Chi tiết

### Layout Design

```
┌─────────────────────────────────────────────────────────┐
│  🤖 Deep Agent Chat                                      │
├──────────────┬──────────────────────────────────────────┤
│              │                                          │
│  📁 Workspace│  Chat Messages                          │
│              │  - User messages                        │
│  [Refresh]   │  - Agent responses                      │
│              │  - Tool execution status                 │
│  File Tree:  │                                          │
│  📁 src/     │  [Input area]                           │
│    📄 app.py │                                          │
│    📄 main.py│                                          │
│  📁 data/    │                                          │
│              │                                          │
│  File Preview│                                          │
│  ─────────── │                                          │
│  [code]      │                                          │
│              │                                          │
└──────────────┴──────────────────────────────────────────┘
```

### Components

1. **Sidebar (File Explorer)**:
   - Hiển thị cấu trúc thư mục workspace
   - Click để preview file
   - Auto-refresh khi có thay đổi
   - Highlight file đang được agent thao tác

2. **Main Chat Area**:
   - Message history với user/agent roles
   - Markdown rendering
   - Code syntax highlighting
   - Tool call visualization
   - Loading states

3. **Input Area**:
   - Text input với multiline support
   - Send button
   - Keyboard shortcuts (Enter to send, Shift+Enter for newline)

4. **Additional Features**:
   - Settings panel (model, API keys)
   - Export conversation
   - Clear conversation
   - Show agent todos/planning

### Alternative: Gradio GUI

Nếu muốn sử dụng Gradio thay vì Streamlit:

```python
import gradio as gr
from src.agent import create_agent
from src.config import WORKSPACE_DIR

def chat_interface(message, history):
    agent = create_agent()
    result = agent.invoke({
        "messages": [{"role": "user", "content": message}]
    })
    return result["messages"][-1].content

def get_file_list():
    files = []
    for root, dirs, filenames in os.walk(WORKSPACE_DIR):
        for filename in filenames:
            files.append(os.path.join(root, filename))
    return files

with gr.Blocks() as demo:
    with gr.Row():
        with gr.Column(scale=1):
            file_list = gr.FileExplorer(root=WORKSPACE_DIR)
        with gr.Column(scale=2):
            chatbot = gr.Chatbot()
            msg = gr.Textbox(label="Message")
            msg.submit(chat_interface, [msg, chatbot], [chatbot])

demo.launch()
```

## Next Steps

1. Implement theo từng phase
2. Test với các use case thực tế
3. Tối ưu hóa performance
4. Thêm features nâng cao (subagents, long-term memory)
5. **Xây dựng GUI chat interface với file explorer**
6. **Tích hợp real-time file watching**
7. **Thêm visualization cho agent planning và tool calls**

## Tài liệu tham khảo

- [Deep Agents Documentation](https://docs.langchain.com/oss/python/deepagents/overview)
- [Backends Guide](https://docs.langchain.com/oss/python/deepagents/backends)
- [Filesystem Tools](https://docs.langchain.com/oss/python/deepagents/harness#file-system-access)

