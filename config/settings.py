import os
from pathlib import Path
import yaml


def load_config(env: str) -> dict:
    config_file = Path(__file__).parent / "environments.yaml"
    with open(config_file, "r", encoding="utf-8") as f:
        configs = yaml.safe_load(f)

    if env not in configs:
        raise KeyError(f"Unknown environment '{env}'. Available: {list(configs.keys())}")

    env_cfg = configs[env]
    env_cfg["base_url"] = os.getenv("BASE_URL", env_cfg["base_url"])
    return env_cfg
