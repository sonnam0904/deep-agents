# Deep Agent - Local Execution với OpenAI

Ứng dụng Deep Agent sử dụng LangChain Deep Agents với khả năng:
- Thực thi local (local execution)
- Làm việc với file local trong thư mục `workspace`
- Giao diện GUI chat để tương tác với agent
- CLI interface cho command-line usage

## Yêu cầu hệ thống

- **Python 3.11 trở lên** (bắt buộc cho deepagents)
- OpenAI API Key

## Cài đặt

### 1. Kiểm tra Python version

```bash
python3.11 --version
# Hoặc
python3 --version  # Phải >= 3.11
```

Nếu chưa có Python 3.11+, cài đặt:

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install -y software-properties-common
sudo add-apt-repository -y ppa:deadsnakes/ppa
sudo apt update
sudo apt install -y python3.11 python3.11-venv python3.11-dev
```

### 2. Cài đặt dependencies

```bash
# Cài đặt với Python 3.11
python3.11 -m pip install --user -r requirements.txt
```

### 3. Cấu hình API Key

Tạo file `.env` trong thư mục gốc:

```bash
# .env
OPENAI_API_KEY=your-openai-api-key-here
MODEL=gpt-4o  # Optional, mặc định là gpt-4o
```

Hoặc copy từ template:

```bash
cp .env.example .env
# Sau đó chỉnh sửa .env và thêm API key
```

Hoặc export environment variable:

```bash
export OPENAI_API_KEY=your-openai-api-key-here
```

## Sử dụng

### CLI Mode

Chạy ứng dụng ở chế độ command-line:

```bash
# Interactive mode
python3.11 main.py

# Single command mode
python3.11 main.py "Tạo file hello.py với nội dung print('Hello World')"
```

### GUI Mode

Chạy giao diện web với Streamlit:

```bash
# Cách 1: Sử dụng gui.py
python3.11 gui.py

# Cách 2: Sử dụng streamlit trực tiếp
python3.11 -m streamlit run src/gui/app.py
```

Sau đó mở trình duyệt tại: http://localhost:8501

### Cách nhanh với Shell Scripts

```bash
# Chạy CLI
./run_cli.sh

# Chạy GUI
./run_gui.sh
```

Scripts tự động sử dụng Python 3.11.

## Cấu trúc Project

```
DeepAgent/
├── workspace/              # Thư mục làm việc của agent
├── src/
│   ├── agent.py           # Khởi tạo deep agent
│   ├── tools.py            # Custom tools (execute_shell)
│   ├── config.py           # Cấu hình
│   └── gui/                # GUI application
│       ├── app.py          # Main GUI app
│       ├── components.py   # UI components
│       └── file_explorer.py # File tree viewer
├── main.py                 # Entry point (CLI)
├── gui.py                  # Entry point (GUI)
├── requirements.txt
└── README.md
```

## Tính năng

### 1. File Operations
Agent có thể:
- Đọc file (`read_file`)
- Ghi file mới (`write_file`)
- Chỉnh sửa file (`edit_file`)
- Liệt kê file (`ls`)
- Tìm kiếm file (`glob`, `grep`)

### 2. Shell Execution
Agent có thể thực thi các lệnh shell trong workspace:
- Build projects
- Chạy tests
- Cài đặt dependencies
- Chạy scripts

### 3. Planning
Agent tự động lập kế hoạch cho các tác vụ phức tạp sử dụng `write_todos`

### 4. GUI Features (✨ NEW!)
- **File Explorer**: Cấu trúc workspace với file preview
- **Chat Interface**: Tương tác với agent qua chat
- **Tool Execution Tracking**: 
  - 🔧 Hiển thị chi tiết tool calls (shell commands, file operations)
  - 📊 Execution history với timeline và statistics
  - 🎯 Icons và màu sắc cho từng loại tool
  - 📋 Diff viewer cho edit operations
- **Real-time Updates**: Auto-refresh file tree sau operations

Chi tiết xem [GUI_FEATURES.md](GUI_FEATURES.md)

## Ví dụ sử dụng

### Tạo một Python project

```
> Tạo một Python project với file main.py có hàm hello() in ra "Hello World"
```

### Chạy tests

```
> Chạy pytest trong workspace
```

### Refactor code

```
> Refactor tất cả các file .py trong workspace để sử dụng type hints
```

## Security

- Agent chỉ có thể truy cập file trong thư mục `workspace`
- Shell commands chỉ được thực thi trong workspace
- Có timeout 5 phút cho shell commands

## Troubleshooting

### Lỗi: ModuleNotFoundError: No module named 'deepagents'

**Nguyên nhân:** deepagents yêu cầu Python 3.11 trở lên.

**Giải pháp:**
1. Kiểm tra Python version: `python3.11 --version`
2. Cài đặt lại với Python 3.11: `python3.11 -m pip install --user -r requirements.txt`
3. Chạy app với Python 3.11: `python3.11 main.py`

### Lỗi: OPENAI_API_KEY không được tìm thấy

Đảm bảo bạn đã:
1. Tạo file `.env` với `OPENAI_API_KEY`
2. Hoặc export environment variable: `export OPENAI_API_KEY=your-key`

### Lỗi: Module not found

Cài đặt lại dependencies với Python 3.11:
```bash
python3.11 -m pip install --user -r requirements.txt
```

### Lỗi khi chạy GUI

Đảm bảo đang dùng Python 3.11:
```bash
python3.11 gui.py
```

## Tài liệu tham khảo

- [Deep Agents Documentation](https://docs.langchain.com/oss/python/deepagents/overview)
- [LangChain Documentation](https://python.langchain.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)

## License

MIT

