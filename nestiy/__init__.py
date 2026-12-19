"""nestiy - extract · build · cluster · analyze · report."""


def __getattr__(name):
    # Lazy imports so `nestiy install` works before heavy deps are in place.
    _map = {
        "extract": ("nestiy.extract", "extract"),
        "collect_files": ("nestiy.extract", "collect_files"),
        "build_from_json": ("nestiy.build", "build_from_json"),
        "cluster": ("nestiy.cluster", "cluster"),
        "score_all": ("nestiy.cluster", "score_all"),
        "cohesion_score": ("nestiy.cluster", "cohesion_score"),
        "god_nodes": ("nestiy.analyze", "god_nodes"),
        "surprising_connections": ("nestiy.analyze", "surprising_connections"),
        "suggest_questions": ("nestiy.analyze", "suggest_questions"),
        "generate": ("nestiy.report", "generate"),
        "to_json": ("nestiy.export", "to_json"),
        "to_html": ("nestiy.export", "to_html"),
        "to_svg": ("nestiy.export", "to_svg"),
        "to_canvas": ("nestiy.export", "to_canvas"),
        "to_wiki": ("nestiy.wiki", "to_wiki"),
        "reflect": ("nestiy.reflect", "reflect"),
        "save_query_result": ("nestiy.ingest", "save_query_result"),
    }
    if name in _map:
        import importlib
        mod_name, attr = _map[name]
        mod = importlib.import_module(mod_name)
        return getattr(mod, attr)
    raise AttributeError(f"module 'nestiy' has no attribute {name!r}")
