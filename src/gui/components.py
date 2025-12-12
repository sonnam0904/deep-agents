import streamlit as st
from pathlib import Path
from typing import Dict, List, Optional
import json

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
                    render_tree(value, f"{prefix}/{name}" if prefix else name, depth + 1)
            else:
                # File
                file_path = f"{prefix}/{name}" if prefix else name
                if st.button(f"📄 {name}", key=f"file_{file_path}", use_container_width=True):
                    selected = file_path
    
    render_tree(file_tree)
    return selected

def render_todo_item(todo: Dict, index: int):
    """Render một todo item với format đẹp"""
    content = todo.get("content", "")
    status = todo.get("status", "pending")
    
    # Status icons và style
    status_config = {
        "completed": ("✓", "🟢", "~~"),
        "in_progress": ("▶", "🔵", "**"),
        "pending": ("○", "⚪", ""),
        "cancelled": ("✗", "🔴", "~~"),
    }
    
    icon, color, style_marker = status_config.get(status, ("•", "⚪", ""))
    
    # Format text với strikethrough nếu completed
    if style_marker == "~~":
        formatted_text = f"{icon} ~~{content}~~"
    elif style_marker == "**":
        formatted_text = f"{icon} **{content}**"
    else:
        formatted_text = f"{icon} {content}"
    
    st.markdown(formatted_text)

def render_tool_call_timeline(tool_call: Dict, result: str = None, index: int = 0):
    """Render tool call theo format timeline như trong ảnh"""
    tool_name = tool_call.get("name", "unknown")
    tool_args = tool_call.get("args", {})
    
    # Container với border
    with st.container():
        st.markdown("---")
        
        # Tool header với icon
        tool_icons = {
            "execute_shell": "🖥️",
            "read_file": "📖",
            "write_file": "✍️",
            "edit_file": "✏️",
            "ls": "📂",
            "grep": "🔍",
            "glob": "🔎",
            "write_todos": "📋",
        }
        
        icon = tool_icons.get(tool_name, "🔧")
        st.markdown(f"### {icon} {tool_name}")
        
        # Render theo loại tool
        if tool_name == "write_todos":
            # Hiển thị TODO list với format đẹp
            todos = tool_args.get("todos", [])
            st.markdown(f"**📋 {len(todos)} To-dos {'Completed' if todos else ''}**")
            st.markdown("")
            
            for idx, todo in enumerate(todos):
                render_todo_item(todo, idx)
        
        elif tool_name == "execute_shell":
            # Shell command với format giống terminal
            command = tool_args.get("command", "")
            working_dir = tool_args.get("working_dir", "")
            
            # Show command với prompt style
            prompt_prefix = f"cd {working_dir} && " if working_dir else ""
            st.markdown("**Auto-Ran command:**")
            st.code(f"> {prompt_prefix}{command}", language="bash")
            
            # Result nếu có
            if result:
                # Parse exit code nếu có
                if "Exit code:" in result:
                    lines = result.split("\n")
                    exit_code_line = [l for l in lines if "Exit code:" in l]
                    if exit_code_line:
                        exit_code = exit_code_line[0].split(":")[-1].strip()
                        if exit_code == "0":
                            st.success(f"✓ Command completed successfully")
                        else:
                            st.error(f"✗ Command failed with exit code: {exit_code}")
                    
                    # Show output
                    output_lines = [l for l in lines if not l.startswith("Exit code:") and l.strip()]
                    if output_lines:
                        with st.expander("📄 Command Output", expanded=len(output_lines) < 10):
                            st.code("\n".join(output_lines), language="text")
                else:
                    with st.expander("📄 Command Output"):
                        st.code(result, language="text")
        
        elif tool_name == "write_file":
            # File creation
            file_path = tool_args.get("file_path", "")
            content = tool_args.get("content", "")
            
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"**Created file:** `{file_path}`")
            with col2:
                # Review button
                if st.button("Review", key=f"review_{index}_{file_path}", type="secondary"):
                    st.session_state[f"show_content_{index}"] = not st.session_state.get(f"show_content_{index}", False)
            
            # Show content với language detection
            show_content = st.session_state.get(f"show_content_{index}", True)
            
            if show_content:
                file_ext = file_path.split(".")[-1] if "." in file_path else ""
                lang_map = {
                    "py": "python",
                    "js": "javascript",
                    "ts": "typescript",
                    "json": "json",
                    "md": "markdown",
                    "yaml": "yaml",
                    "yml": "yaml",
                    "sh": "bash",
                    "txt": "text",
                }
                language = lang_map.get(file_ext, "text")
                
                # Hiển thị với line numbers giống ảnh
                lines = content.split("\n")
                
                # Show diff style với +8 -1 format
                additions = len(lines)
                st.success(f"✓ +{additions} lines added")
                
                # Numbered content
                numbered_content = "\n".join([f"{i+1:2d}| {line}" for i, line in enumerate(lines)])
                st.code(numbered_content, language=language)
                
                if len(lines) > 20:
                    st.caption(f"📄 {len(lines)} total lines")
        
        elif tool_name == "edit_file":
            # File edit với diff
            file_path = tool_args.get("file_path", "")
            old_string = tool_args.get("old_string", "")
            new_string = tool_args.get("new_string", "")
            
            col1, col2 = st.columns([4, 1])
            with col1:
                st.markdown(f"**Edited file:** `{file_path}`")
            with col2:
                # Review button
                if st.button("Review", key=f"review_edit_{index}_{file_path}", type="secondary"):
                    st.session_state[f"show_diff_{index}"] = not st.session_state.get(f"show_diff_{index}", False)
            
            show_diff = st.session_state.get(f"show_diff_{index}", True)
            
            if show_diff:
                # Calculate changes
                old_lines = len(old_string.split("\n"))
                new_lines = len(new_string.split("\n"))
                
                if new_lines > old_lines:
                    st.success(f"✓ +{new_lines - old_lines} lines added")
                elif new_lines < old_lines:
                    st.error(f"✗ -{old_lines - new_lines} lines removed")
                else:
                    st.info(f"↻ {new_lines} lines modified")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**🔴 Removed:**")
                    st.code(old_string, language="diff")
                with col2:
                    st.markdown("**🟢 Added:**")
                    st.code(new_string, language="diff")
        
        elif tool_name == "read_file":
            file_path = tool_args.get("file_path", "")
            st.markdown(f"**Read file:** `{file_path}`")
            
            if result:
                # Show first few lines
                all_lines = result.split("\n")
                preview_lines = all_lines[:10]
                st.code("\n".join(preview_lines), language="text")
                if len(all_lines) > 10:
                    remaining = len(all_lines) - 10
                    st.caption(f"... and {remaining} more lines")
        
        elif tool_name == "ls":
            path = tool_args.get("path", "/")
            st.markdown(f"**List directory:** `{path}`")
            
            if result:
                st.code(result, language="text")
        
        else:
            # Generic display
            st.markdown("**Arguments:**")
            st.json(tool_args)
            
            if result:
                st.markdown("**Result:**")
                st.code(result[:500] if len(result) > 500 else result, language="text")

def render_tool_call_compact(tool_call: Dict, result: str = None, index: int = 0):
    """Render tool call compact version cho collapse mode"""
    tool_name = tool_call.get("name", "unknown")
    tool_args = tool_call.get("args", {})
    
    # Tool icons
    tool_icons = {
        "execute_shell": "🖥️",
        "read_file": "📖",
        "write_file": "✍️",
        "edit_file": "✏️",
        "ls": "📂",
        "grep": "🔍",
        "glob": "🔎",
        "write_todos": "📋",
    }
    
    icon = tool_icons.get(tool_name, "🔧")
    
    # Separator giữa các tools
    if index > 0:
        st.markdown("---")
    
    # Tool header
    st.markdown(f"**{icon} {tool_name}**")
    
    # Compact display theo loại tool
    if tool_name == "execute_shell":
        command = tool_args.get("command", "")
        st.code(f"> {command}", language="bash")
        
        if result and "Exit code: 0" in result:
            st.success("✓ Success")
        elif result:
            st.error("✗ Failed")
    
    elif tool_name == "write_file":
        file_path = tool_args.get("file_path", "")
        content = tool_args.get("content", "")
        lines_count = len(content.split("\n"))
        st.info(f"📄 Created: `{file_path}` (+{lines_count} lines)")
    
    elif tool_name == "edit_file":
        file_path = tool_args.get("file_path", "")
        st.info(f"✏️ Edited: `{file_path}`")
    
    elif tool_name == "read_file":
        file_path = tool_args.get("file_path", "")
        st.info(f"📖 Read: `{file_path}`")
    
    elif tool_name == "write_todos":
        todos = tool_args.get("todos", [])
        st.info(f"📋 {len(todos)} tasks updated")
    
    elif tool_name == "ls":
        path = tool_args.get("path", "/")
        st.info(f"📂 Listed: `{path}`")
    
    elif tool_name in ["grep", "glob"]:
        pattern = tool_args.get("pattern", "")
        st.info(f"🔍 Searched: `{pattern}`")
    
    # Detail expander cho từng tool (nested)
    if result or tool_name in ["write_file", "edit_file", "write_todos"]:
        with st.expander("📋 Details", expanded=False):
            render_tool_call_timeline(tool_call, result, index)

def render_tool_call(tool_call: Dict, index: int):
    """Render chi tiết một tool call (backward compatibility)"""
    render_tool_call_timeline(tool_call, None, index)

def render_tool_result(tool_result: str, tool_name: str):
    """Render kết quả của tool execution"""
    if not tool_result:
        return
    
    # Truncate long results
    max_length = 500
    truncated = len(tool_result) > max_length
    display_result = tool_result[:max_length] + "..." if truncated else tool_result
    
    # Determine language for syntax highlighting
    lang = None
    if tool_name == "execute_shell":
        lang = "bash"
    elif tool_name in ["read_file", "write_file", "edit_file"]:
        lang = "text"
    
    with st.expander(f"📤 Result {'(truncated)' if truncated else ''}"):
        st.code(display_result, language=lang)

def render_chat_message(message: Dict):
    """Render một message trong chat với response text chủ yếu"""
    role = message.get("role", "user")
    content = message.get("content", "")
    
    with st.chat_message(role):
        # Show the RESPONSE FIRST - đây là phần chính
        if content:
            st.markdown(content)
        
        # Tool executions ở dưới, collapse được
        tool_calls = message.get("tool_calls", [])
        tool_results = message.get("tool_results", [])
        
        if tool_calls:
            # Count tools
            tool_count = len(tool_calls)
            tool_names = [tc.get("name", "unknown") for tc in tool_calls]
            
            # Summary line với icons
            tool_icons = {
                "execute_shell": "🖥️",
                "read_file": "📖",
                "write_file": "✍️",
                "edit_file": "✏️",
                "ls": "📂",
                "grep": "🔍",
                "glob": "🔎",
                "write_todos": "📋",
            }
            
            icons_str = " ".join([tool_icons.get(name, "🔧") for name in tool_names])
            
            # Collapsible section với summary
            with st.expander(f"🔧 Tool Executions ({tool_count}) {icons_str}", expanded=False):
                # Match tool calls with results
                for idx, tool_call in enumerate(tool_calls):
                    tool_name = tool_call.get("name", "unknown")
                    tool_id = tool_call.get("id", "")
                    
                    # Find matching result
                    result_content = None
                    for result in tool_results:
                        if result.get("tool_call_id") == tool_id:
                            result_content = result.get("content", "")
                            break
                    
                    # Render timeline entry (compact)
                    render_tool_call_compact(tool_call, result_content, idx)

