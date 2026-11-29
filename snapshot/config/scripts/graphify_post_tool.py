import sys
import json
import os
import subprocess
from pathlib import Path

def find_project_root(file_path: Path) -> Path | None:
    try:
        current = file_path if file_path.is_dir() else file_path.parent
        for p in [current, *current.parents]:
            if (p / "graphify-out" / "graph.json").is_file():
                return p
    except Exception:
        pass
    return None

def main():
    try:
        raw = sys.stdin.read()
        if raw.strip():
            payload = json.loads(raw)
        else:
            payload = {}
    except Exception:
        payload = {}

    try:
        target_dirs = set()
        
        # 1. Check file path from toolCall
        tool_call = payload.get("toolCall", {})
        args = tool_call.get("args", {})
        target_path_str = args.get("Path") or args.get("path")
        
        if target_path_str:
            root = find_project_root(Path(target_path_str).resolve())
            if root:
                target_dirs.add(root)
        
        # 2. Check workspacePaths
        workspace_paths = payload.get("workspacePaths", [])
        for wp in workspace_paths:
            try:
                wp_path = Path(wp).resolve()
                if (wp_path / "graphify-out" / "graph.json").is_file():
                    target_dirs.add(wp_path)
            except Exception:
                pass
                
        # 3. Trigger graphify update in background
        for d in target_dirs:
            try:
                subprocess.Popen(
                    ["graphify", "update", str(d)],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    shell=True
                )
            except Exception:
                pass
    except Exception:
        pass

    # PostToolUse contract expects an empty JSON object on stdout
    sys.stdout.write("{}\n")
    sys.stdout.flush()

if __name__ == "__main__":
    main()
