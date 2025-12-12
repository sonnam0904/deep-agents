# GUI Features - Deep Agent Chat

## Tổng quan

GUI của Deep Agent cung cấp giao diện trực quan để tương tác với AI agent, xem file workspace và theo dõi chi tiết các tool executions.

## Tính năng chính

### 1. **File Explorer** (Sidebar)
- 📁 Hiển thị cấu trúc thư mục workspace
- 📄 Click vào file để preview nội dung
- 🔄 Refresh button để cập nhật file tree
- 🎨 Syntax highlighting cho các loại file khác nhau

### 2. **Chat Interface** (Main Area)
- 💬 Chat với AI agent
- 📝 Message history với user/agent roles
- 🎯 Markdown rendering cho responses
- 🔧 Toggle để hiển thị/ẩn tool logs

### 3. **Tool Execution Tracking** (NEW!)

#### 3.1 Tool Calls Display
Mỗi message từ agent sẽ hiển thị chi tiết các tool đã sử dụng:

**Shell Commands (execute_shell)**
- 🖥️ Icon và tên tool
- 📋 Command được thực thi (với syntax highlighting)
- 📁 Working directory
- 📤 Kết quả thực thi

**File Operations**
- 📖 **read_file**: Hiển thị file path
- ✍️ **write_file**: Hiển thị file path và content preview
- ✏️ **edit_file**: Hiển thị diff (old vs new)
- 📂 **ls**: Hiển thị path được list
- 🔍 **grep/glob**: Hiển thị pattern và path

**Planning Tools**
- 📋 **write_todos**: Hiển thị số lượng tasks và preview

#### 3.2 Execution History Panel (Sidebar)
- 📊 Statistics: Tổng số tool calls, số tools khác nhau
- 📜 View History button: Xem chi tiết lịch sử executions
- 🗑️ Clear History: Xóa lịch sử

#### 3.3 Execution History Modal
Khi click "View History", hiển thị:

**Timeline Tab:**
- ⏱️ Thời gian thực thi
- 🔧 Tool name và status
- 📋 Arguments chi tiết
- 📤 Results

**Statistics Tab:**
- 📊 Total executions
- 📈 Tool usage breakdown với percentages
- 📉 Visual progress bars

### 4. **Control Panel**
- 🗑️ Clear Chat: Xóa toàn bộ conversation
- 🔄 Refresh Files: Cập nhật file tree

## Icons và Màu sắc

### Tool Icons
| Tool | Icon | Màu |
|------|------|-----|
| execute_shell | 🖥️ | blue |
| read_file | 📖 | green |
| write_file | ✍️ | orange |
| edit_file | ✏️ | purple |
| ls | 📂 | cyan |
| grep | 🔍 | red |
| glob | 🔎 | yellow |
| write_todos | 📋 | pink |

### Status Icons
- ✅ Success
- ❌ Error
- ⏳ Pending
- 🔄 In Progress

## Cách sử dụng

### Bật/Tắt Tool Logs
1. Checkbox "🔧 Show Tool Logs" ở góc phải trên
2. Khi bật: Hiển thị chi tiết tool calls trong mỗi message
3. Khi tắt: Chỉ hiển thị response text

### Xem Execution History
1. Click "📜 View History" trong sidebar
2. Chọn tab "Timeline" để xem theo thứ tự thời gian
3. Chọn tab "Statistics" để xem thống kê

### Preview File
1. Click vào file trong File Explorer
2. Nội dung hiển thị ở dưới với syntax highlighting
3. Scroll để xem toàn bộ nội dung

## Technical Details

### Components Architecture

```
src/gui/
├── app.py                    # Main Streamlit app
├── components.py              # UI components
│   ├── render_file_explorer()
│   ├── render_chat_message()
│   ├── render_tool_call()
│   └── render_tool_result()
├── file_explorer.py          # File tree logic
│   ├── get_file_tree()
│   └── watch_workspace()
└── execution_tracker.py      # Execution tracking
    ├── ExecutionTracker class
    ├── render_execution_panel()
    └── render_execution_history_modal()
```

### Session State Variables

```python
st.session_state.agent              # Deep agent instance
st.session_state.messages           # Chat history
st.session_state.file_tree          # Workspace file structure
st.session_state.selected_file      # Currently selected file
st.session_state.show_tool_logs     # Toggle for tool logs
st.session_state.execution_history  # Tool execution history
st.session_state.show_execution_history  # Modal visibility
```

### Message Structure

```python
{
    "role": "assistant",
    "content": "Response text...",
    "tool_calls": [
        {
            "name": "execute_shell",
            "args": {"command": "ls -la"},
            "id": "call_123..."
        }
    ],
    "tool_results": [
        {
            "tool_name": "execute_shell",
            "content": "Exit code: 0\n...",
            "tool_call_id": "call_123..."
        }
    ]
}
```

## Customization

### Thêm Tool Icon mới

Edit `src/gui/components.py`:

```python
tool_icons = {
    "your_tool_name": ("🎯", "color"),
    # ...
}
```

### Thay đổi Max Display Length

Edit `src/gui/components.py`:

```python
# In render_tool_result()
max_length = 500  # Change this value
```

### Custom Tool Display

Edit `src/gui/components.py` trong function `render_tool_call()`:

```python
elif tool_name == "your_custom_tool":
    # Your custom rendering logic
    st.caption(f"Custom: {tool_args.get('param')}")
```

## Tips & Best Practices

1. **Performance**: Execution history được giới hạn ở 20 items gần nhất trong timeline
2. **Storage**: Tool results được truncate ở 500 chars để tiết kiệm memory
3. **Refresh**: Auto refresh file tree sau mỗi agent response
4. **Error Handling**: Errors trong tool execution được highlight với icon ❌

## Troubleshooting

### Tool logs không hiển thị
- Kiểm tra checkbox "Show Tool Logs" đã bật
- Verify agent đang thực sự gọi tools

### File preview không hoạt động
- Kiểm tra file có quyền read
- File encoding phải là UTF-8 hoặc compatible

### Execution history rỗng
- Clear history button có thể đã được click
- Tool calls chưa được track (check integration code)

## Future Enhancements

- [ ] Export execution history to JSON/CSV
- [ ] Filter tool executions by type
- [ ] Real-time streaming của tool executions
- [ ] Visual graph của tool execution flow
- [ ] Search trong execution history
- [ ] Favorites/bookmarks cho file tree

