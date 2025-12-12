# Timeline Display Format - GUI

## Overview

GUI hiển thị tool executions theo format timeline chi tiết, giống như Cursor IDE hoặc GitHub Actions logs.

## Format Display

### 1. **TODO List Display**

```
📋 write_todos
9 of 9 To-dos Completed

✓ ~~Phase 1: Setup cơ bản - Tạo cấu trúc project, dependencies, và config~~
✓ ~~Tạo requirements.txt với các dependencies cần thiết~~
✓ ~~Tạo .env và .env.example với OPENAI_API_KEY~~
○ Phase 6: Xây dựng GUI chat interface
```

- ✓ = Completed (với strikethrough ~~text~~)
- ▶ = In Progress (bold **text**)
- ○ = Pending (normal text)
- ✗ = Cancelled (với strikethrough)

### 2. **File Creation Display**

```
✍️ write_file
Created file: `requirements.txt`

✓ +8 lines added

 1| deepagents>=0.1.0
 2| langchain>=0.3.0
 3| langchain-openai>=0.1.0
 4| langgraph>=0.2.0
 5| python-dotenv>=1.0.0
 6| streamlit>=1.28.0
 7| watchdog>=3.0.0
 8| openai>=1.0.0

[Review] button
```

### 3. **File Edit Display**

```
✏️ edit_file
Edited file: `src/agent.py`

↻ 15 lines modified

🔴 Removed:                    🟢 Added:
from langchain.agents ...     from deepagents import ...
def create_agent():           def create_agent():
    ...                           ...

[Review] button
```

### 4. **Shell Command Display**

```
🖥️ execute_shell
Auto-Ran command:
> cd /home/sonnn/Work/DeepAgent && mkdir -p src/gui workspace

✓ Command completed successfully

📄 Command Output (click to expand)
Exit code: 0
...
```

### 5. **Directory Listing Display**

```
📂 ls
List directory: `/workspace`

file1.py
file2.txt
subfolder/
```

## Implementation Details

### Component Functions

1. **`render_todo_item(todo, index)`**
   - Renders individual todo with status icon
   - Applies strikethrough for completed
   - Bold for in_progress

2. **`render_tool_call_timeline(tool_call, result, index)`**
   - Main timeline rendering function
   - Matches tool calls with results
   - Applies appropriate formatting

3. **`render_chat_message(message)`**
   - Shows timeline FIRST
   - Then shows final response
   - Groups related tool calls

### Custom CSS Styling

```css
/* Timeline styling */
.stMarkdown h3 {
    margin-top: 1rem;
    margin-bottom: 0.5rem;
}

/* Code blocks with line numbers */
.stCodeBlock {
    margin: 0.5rem 0;
    font-family: 'Courier New', monospace;
}

/* Separator lines */
hr {
    margin: 1rem 0;
    border-color: rgba(250, 250, 250, 0.2);
}
```

### Key Features

1. **Line Numbers**: Hiển thị số dòng cho file content (1|, 2|, 3|, ...)
2. **Diff Indicators**: +X lines added, -Y lines removed, ↻ Z lines modified
3. **Status Icons**: ✓ success, ✗ error, ⚠ warning
4. **Review Buttons**: Toggle để show/hide content
5. **Expandable Sections**: Command output có thể collapse
6. **Syntax Highlighting**: Auto-detect language từ file extension

## Timeline Order

```
┌─────────────────────────────────────┐
│  🔧 Execution Timeline              │
├─────────────────────────────────────┤
│                                     │
│  📋 write_todos                     │
│  ✓ Task 1 completed                │
│  ○ Task 2 pending                  │
│                                     │
│  ───────────────────────────────    │
│                                     │
│  ✍️ write_file                      │
│  Created: requirements.txt          │
│  +8 lines                           │
│  [Review]                           │
│                                     │
│  ───────────────────────────────    │
│                                     │
│  🖥️ execute_shell                   │
│  > mkdir -p src/                    │
│  ✓ Success                          │
│                                     │
│  ───────────────────────────────    │
│                                     │
│  💬 Response                        │
│  I've completed the setup...        │
└─────────────────────────────────────┘
```

## Examples

### Complete Message Display

```python
message = {
    "role": "assistant",
    "content": "Đã hoàn thành Phase 1 setup...",
    "tool_calls": [
        {
            "name": "write_todos",
            "args": {
                "todos": [
                    {"content": "Setup dependencies", "status": "completed"},
                    {"content": "Create structure", "status": "completed"}
                ]
            }
        },
        {
            "name": "write_file",
            "args": {
                "file_path": "requirements.txt",
                "content": "deepagents>=0.1.0\n..."
            }
        }
    ],
    "tool_results": [...]
}
```

Renders as:
```
🔧 Execution Timeline

📋 write_todos
2 of 2 To-dos Completed
✓ ~~Setup dependencies~~
✓ ~~Create structure~~

───────────────────────────────

✍️ write_file
Created file: requirements.txt
✓ +8 lines added
[Review]

───────────────────────────────

💬 Response
Đã hoàn thành Phase 1 setup...
```

## Best Practices

1. **Always show tool executions before response** - User cần biết agent đã làm gì
2. **Use clear status indicators** - ✓, ✗, ○, ▶ rõ ràng hơn text
3. **Provide Review buttons** - Cho phép user review changes
4. **Group related operations** - Separator lines giữa các tools
5. **Show line counts** - Giúp user hiểu scope of changes
6. **Expandable long content** - Không làm overwhelm UI
7. **Syntax highlighting** - Dễ đọc code hơn
8. **Numbered lines** - Reference specific lines dễ dàng

## Future Enhancements

- [ ] Interactive diff viewer
- [ ] Undo/Redo operations
- [ ] Export timeline to markdown
- [ ] Collapse/Expand all sections
- [ ] Filter by tool type
- [ ] Search trong timeline
- [ ] Copy command/code buttons
- [ ] Time elapsed for each operation

