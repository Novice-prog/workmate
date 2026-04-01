from app.reports import REPOPTS

def get_report(name:str):
    if name not in REPOPTS:
        raise ValueError(f"Unknown report: {name}")
    return REPOPTS[name]()
