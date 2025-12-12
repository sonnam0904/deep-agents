"""
Module để track và hiển thị execution history của agent
"""
import streamlit as st
from typing import List, Dict
from datetime import datetime

class ExecutionTracker:
    """Track tất cả tool executions trong session"""
    
    def __init__(self):
        if "execution_history" not in st.session_state:
            st.session_state.execution_history = []
    
    def add_execution(self, tool_name: str, args: Dict, result: str = None, status: str = "success"):
        """Thêm một execution vào history"""
        execution = {
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "tool_name": tool_name,
            "args": args,
            "result": result,
            "status": status
        }
        st.session_state.execution_history.append(execution)
    
    def get_history(self) -> List[Dict]:
        """Lấy toàn bộ execution history"""
        return st.session_state.execution_history
    
    def clear_history(self):
        """Xóa execution history"""
        st.session_state.execution_history = []
    
    def render_summary(self):
        """Render summary statistics"""
        history = self.get_history()
        
        if not history:
            st.info("Chưa có tool executions")
            return
        
        # Statistics
        total = len(history)
        tool_counts = {}
        for exec in history:
            tool_name = exec["tool_name"]
            tool_counts[tool_name] = tool_counts.get(tool_name, 0) + 1
        
        # Display
        st.metric("Total Executions", total)
        
        # Tool breakdown
        st.subheader("Tool Usage")
        for tool, count in sorted(tool_counts.items(), key=lambda x: x[1], reverse=True):
            percentage = (count / total) * 100
            st.progress(percentage / 100)
            st.caption(f"{tool}: {count} times ({percentage:.1f}%)")
    
    def render_timeline(self):
        """Render execution timeline"""
        history = self.get_history()
        
        if not history:
            return
        
        st.subheader("Execution Timeline")
        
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
        
        for idx, exec in enumerate(reversed(history[-20:])):  # Last 20
            icon = tool_icons.get(exec["tool_name"], "🔧")
            status_icon = "✅" if exec["status"] == "success" else "❌"
            
            with st.expander(f"{status_icon} {icon} {exec['timestamp']} - {exec['tool_name']}", expanded=False):
                # Args
                st.caption("**Arguments:**")
                
                if exec["tool_name"] == "execute_shell":
                    st.code(exec["args"].get("command", ""), language="bash")
                elif exec["tool_name"] in ["read_file", "write_file", "edit_file"]:
                    st.caption(f"📄 File: `{exec['args'].get('file_path', '')}`")
                else:
                    st.json(exec["args"])
                
                # Result
                if exec.get("result"):
                    st.caption("**Result:**")
                    result = exec["result"]
                    if len(result) > 300:
                        st.code(result[:300] + "...", language="text")
                    else:
                        st.code(result, language="text")

def render_execution_panel():
    """Render execution tracking panel"""
    tracker = ExecutionTracker()
    
    st.sidebar.divider()
    st.sidebar.subheader("📊 Execution Tracker")
    
    # Summary stats
    history = tracker.get_history()
    col1, col2 = st.sidebar.columns(2)
    with col1:
        st.metric("Tools Used", len(set(e["tool_name"] for e in history)) if history else 0)
    with col2:
        st.metric("Total Calls", len(history))
    
    # View detail button
    if st.sidebar.button("📜 View History", use_container_width=True):
        st.session_state.show_execution_history = True
    
    # Clear history
    if history and st.sidebar.button("🗑️ Clear History", use_container_width=True):
        tracker.clear_history()
        st.rerun()

def render_execution_history_modal():
    """Render modal/dialog với execution history chi tiết"""
    if not st.session_state.get("show_execution_history", False):
        return
    
    tracker = ExecutionTracker()
    
    with st.expander("📊 Execution History", expanded=True):
        col1, col2 = st.columns([4, 1])
        with col1:
            st.subheader("Tool Execution History")
        with col2:
            if st.button("❌ Close"):
                st.session_state.show_execution_history = False
                st.rerun()
        
        # Tabs
        tab1, tab2 = st.tabs(["Timeline", "Statistics"])
        
        with tab1:
            tracker.render_timeline()
        
        with tab2:
            tracker.render_summary()

