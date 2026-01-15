from typing import Dict, List, Set
import os
import json


# --------- helpers ---------

EXTENSION_LANGUAGE_MAP = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".java": "Java",
    ".cpp": "C++",
    ".c": "C",
    ".go": "Go",
    ".rs": "Rust",
    ".php": "PHP",
}

COMMON_CONFIG_EXTENSIONS = {".yml", ".yaml", ".json", ".ini", ".toml", ".env"}


def build_nested_tree(paths: List[str]) -> Dict:
    """
    Converts flat file paths into a nested dictionary tree.
    """
    tree = {}
    for path in paths:
        parts = path.split("/")
        current = tree
        for part in parts:
            current = current.setdefault(part, {})
    return tree


def detect_languages(paths: List[str]) -> List[str]:
    languages: Set[str] = set()
    for path in paths:
        _, ext = os.path.splitext(path)
        if ext in EXTENSION_LANGUAGE_MAP:
            languages.add(EXTENSION_LANGUAGE_MAP[ext])
    return sorted(languages)


def detect_config_files(paths: List[str]) -> List[str]:
    configs = []
    for path in paths:
        _, ext = os.path.splitext(path)
        if ext in COMMON_CONFIG_EXTENSIONS or path.endswith(".env"):
            configs.append(path)
    return configs


def detect_docker_files(paths: List[str]) -> List[str]:
    return [p for p in paths if p.endswith("Dockerfile") or "docker-compose" in p]


def detect_entry_points(paths: List[str], languages: List[str]) -> List[str]:
    entry_points = []

    for path in paths:
        filename = os.path.basename(path)

        # Python
        if "Python" in languages and filename in {"main.py", "app.py"}:
            entry_points.append(path)

        # Node.js
        if "JavaScript" in languages and filename in {"index.js", "server.js"}:
            entry_points.append(path)

    return entry_points


def parse_python_dependencies(paths: List[str], file_lookup: Dict[str, str]) -> List[str]:
    deps = set()
    for path in paths:
        if path.endswith("requirements.txt"):
            content = file_lookup.get(path, "")
            for line in content.splitlines():
                line = line.strip()
                if line and not line.startswith("#"):
                    deps.add(line.split("==")[0])
    return sorted(deps)


def parse_node_dependencies(file_lookup: Dict[str, str]) -> List[str]:
    deps = set()
    if "package.json" in file_lookup:
        try:
            data = json.loads(file_lookup["package.json"])
            for section in ["dependencies", "devDependencies"]:
                if section in data:
                    deps.update(data[section].keys())
        except Exception:
            pass
    return sorted(deps)


# --------- RepoParserNode ---------

def repo_parser_node(state: Dict) -> Dict:
    """
    Reads:
      - state["_raw_repo"]

    Writes:
      - state["repo_context"]

    Deletes:
      - state["_raw_repo"]
    """

    raw_repo = state.get("_raw_repo")
    if not raw_repo:
        raise ValueError("Raw repo data not found. RepoFetcherNode must run first.")

    tree_data = raw_repo["tree"]["tree"]

    # Extract file paths only (ignore directories)
    file_paths = [item["path"] for item in tree_data if item["type"] == "blob"]

    # Build nested tree
    file_tree = build_nested_tree(file_paths)

    # Detect languages
    languages = detect_languages(file_paths)

    # Detect config & docker files
    config_files = detect_config_files(file_paths)
    docker_files = detect_docker_files(file_paths)

    # Entry points
    entry_points = detect_entry_points(file_paths, languages)

    # ---- dependency parsing (lightweight, factual) ----
    # NOTE: file contents are NOT fetched yet in v1
    file_lookup = {}  # placeholder for future content fetching

    libraries = []
    if "Python" in languages:
        libraries.extend(parse_python_dependencies(file_paths, file_lookup))

    if "JavaScript" in languages:
        libraries.extend(parse_node_dependencies(file_lookup))

    # Remove duplicates
    libraries = sorted(set(libraries))

    # ---- overview (strictly factual) ----
    overview = f"Repository containing {len(file_paths)} files using {', '.join(languages)}."

    # Populate repo_context
    state["repo_context"] = {
        "file_tree": file_tree,
        "author": raw_repo["metadata"].get("owner", {}).get("login"),
        "languages": languages,
        "frameworks": [],   # intentionally empty in v1
        "libraries": libraries,
        "config_files": config_files,
        "docker_files": docker_files,
        "entry_points": entry_points,
        "overview": overview,
    }

    # IMPORTANT: remove raw repo data after parsing
    del state["_raw_repo"]

    return state