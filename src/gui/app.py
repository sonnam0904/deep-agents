import streamlit as st
from pathlib import Path
import os
from src.agent import create_agent
from src.config import WORKSPACE_DIR
from src.gui.components import render_file_explorer, render_chat_message
from src.gui.file_explorer import get_file_tree
from src.gui.execution_tracker import render_execution_panel, render_execution_history_modal, ExecutionTracker

# Page config
st.set_page_config(
    page_title="Deep Agent Chat",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better timeline display
st.markdown("""
<style>
    /* Timeline styling */
    .stMarkdown h3 {
        margin-top: 1rem;
        margin-bottom: 0.5rem;
    }
    
    /* Code blocks */
    .stCodeBlock {
        margin: 0.5rem 0;
    }
    
    /* Separator lines */
    hr {
        margin: 1rem 0;
        border-color: rgba(250, 250, 250, 0.2);
    }
    
    /* Todo items */
    .stMarkdown ul {
        padding-left: 0;
        list-style: none;
    }
    
    /* Better spacing */
    .element-container {
        margin-bottom: 0.5rem;
    }
    
    /* File preview in sidebar */
    .stExpander {
        border: 1px solid rgba(250, 250, 250, 0.1);
        border-radius: 4px;
        margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "agent" not in st.session_state:
    try:
        st.session_state.agent = create_agent()
        st.session_state.messages = []
        st.session_state.file_tree = {}
        st.session_state.selected_file = None
        st.session_state.show_tool_logs = True  # Toggle to show/hide tool logs
    except Exception as e:
        st.error(f"Lỗi khởi tạo agent: {e}")
        st.stop()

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
    
    if selected_file:
        st.session_state.selected_file = selected_file
    
    # Show selected file content
    if st.session_state.selected_file:
        st.divider()
        st.subheader("File Preview")
        try:
            file_path = WORKSPACE_DIR / st.session_state.selected_file
            if file_path.is_file():
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                # Determine language for syntax highlighting
                suffix = file_path.suffix[1:] if file_path.suffix else None
                lang_map = {
                    'py': 'python',
                    'js': 'javascript',
                    'ts': 'typescript',
                    'md': 'markdown',
                    'json': 'json',
                    'yaml': 'yaml',
                    'yml': 'yaml',
                    'html': 'html',
                    'css': 'css',
                    'sh': 'bash',
                    'txt': None
                }
                language = lang_map.get(suffix, suffix)
                
                st.code(content, language=language)
        except Exception as e:
            st.error(f"Không thể đọc file: {e}")
    
    # Execution Tracker Panel
    render_execution_panel()

# Main area - Chat Interface
col1, col2 = st.columns([3, 1])
with col1:
    st.title("🤖 Deep Agent Chat")
    st.caption("Tương tác với AI agent để làm việc với workspace")
with col2:
    # Info about collapsible tools
    st.caption("💡 Tool executions are collapsible below each response")

# Show execution history modal if requested
render_execution_history_modal()

# Chat messages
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
                
                # Extract all messages from result
                all_messages = result.get("messages", [])
                
                # Get the final response
                response = all_messages[-1].content if all_messages else "No response"
                
                # Extract tool calls from AIMessages
                tool_calls = []
                tool_results = []
                tracker = ExecutionTracker()
                
                for msg in all_messages:
                    # Check if message has tool_calls attribute
                    if hasattr(msg, 'tool_calls') and msg.tool_calls:
                        for tc in msg.tool_calls:
                            tool_info = {
                                "name": tc.get("name", "unknown"),
                                "args": tc.get("args", {}),
                                "id": tc.get("id", "")
                            }
                            tool_calls.append(tool_info)
                    
                    # Check if this is a ToolMessage
                    if hasattr(msg, 'type') and msg.type == 'tool':
                        tool_name = getattr(msg, 'name', 'unknown')
                        content = getattr(msg, 'content', '')
                        tool_results.append({
                            "tool_name": tool_name,
                            "content": content,
                            "tool_call_id": getattr(msg, 'tool_call_id', '')
                        })
                        
                        # Add to execution tracker
                        # Find corresponding tool call
                        corresponding_call = None
                        for tc in tool_calls:
                            if tc.get("id") == getattr(msg, 'tool_call_id', ''):
                                corresponding_call = tc
                                break
                        
                        if corresponding_call:
                            tracker.add_execution(
                                tool_name=tool_name,
                                args=corresponding_call.get("args", {}),
                                result=content[:500] if content else None,
                                status="success" if not content.startswith("Error") else "error"
                            )
                
                # Display response
                st.markdown(response)
                
                # Create message object with tool info
                message_obj = {
                    "role": "assistant",
                    "content": response,
                }
                
                # Always include tool info (will be collapsed)
                if tool_calls:
                    message_obj["tool_calls"] = tool_calls
                
                if tool_results:
                    message_obj["tool_results"] = tool_results
                
                # Add to messages
                st.session_state.messages.append(message_obj)
                
                # Refresh file tree if needed
                st.session_state.file_tree = get_file_tree(WORKSPACE_DIR)
                
            except Exception as e:
                error_msg = f"Lỗi: {str(e)}"
                st.error(error_msg)
                import traceback
                st.code(traceback.format_exc())
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    st.rerun()

# Control buttons
col1, col2, col3 = st.columns([1, 1, 3])
with col1:
    if st.button("🗑️ Clear Chat", type="secondary", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
with col2:
    if st.button("🔄 Refresh Files", type="secondary", use_container_width=True):
        st.session_state.file_tree = get_file_tree(WORKSPACE_DIR)
        st.rerun()

