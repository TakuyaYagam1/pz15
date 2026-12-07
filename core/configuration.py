from pathlib import Path
import json


def load_settings():
    project_dir = Path(__file__).resolve().parents[1]
    config_path = project_dir / 'config' / 'settings.json'
    config = json.loads(config_path.read_text(encoding='utf-8'))
    config['project_dir'] = project_dir
    return config
