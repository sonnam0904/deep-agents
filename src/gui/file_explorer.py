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

