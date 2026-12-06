import ast
import os
import git

class SeamMiner:
    """Analyzes repository AST and Git structure to extract candidate code seams for task synthesis."""
    
    def __init__(self, repo_path):
        self.repo_path = repo_path

    def extract_seams(self):
        seams = []
        for root, _, files in os.walk(self.repo_path):
            for file in files:
                if file.endswith(".py") and not file.startswith("test_"):
                    full_path = os.path.join(root, file)
                    rel_path = os.path.relpath(full_path, self.repo_path)
                    try:
                        with open(full_path, "r", encoding="utf-8") as f:
                            tree = ast.parse(f.read(), filename=rel_path)
                            
                        for node in ast.walk(tree):
                            if isinstance(node, ast.ClassDef):
                                seams.append({
                                    "file": rel_path,
                                    "type": "class",
                                    "name": node.name,
                                    "line": node.lineno
                                })
                            elif isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
                                seams.append({
                                    "file": rel_path,
                                    "type": "function",
                                    "name": node.name,
                                    "line": node.lineno
                                })
                    except Exception as e:
                        continue
        return seams

if __name__ == "__main__":
    print("[+] Seam Miner module ready.")
