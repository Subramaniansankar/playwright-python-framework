import json
from pathlib import Path
from framework.config.settings import ENVIRONMENT


class ConfigReader:
    def __init__(self):
        config_path = (
            Path(__file__).parent
            / "environments"
            / f"{ENVIRONMENT}.json"
        )

        with open(config_path, "r") as file:
            self.config = json.load(file)

    def get(self, key):
        return self.config.get(key)