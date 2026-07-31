from dataclasses import dataclass
import yaml
from pathlib import Path

@dataclass
class ServerConfig:
    id: int
    name: str

@dataclass
class ApiConfig:
    url: str

@dataclass
class MonitorConfig:
    interfaces: list[str]
    ports: list[int]

@dataclass
class Config:
    server: ServerConfig
    api: ApiConfig
    monitor: MonitorConfig

class ConfigLoader:

    @staticmethod
    def load(path: Path = Path("config.yaml")) -> Config:
        with open(path) as file:
            data = yaml.safe_load(file)

        server = ServerConfig(
            id = data["server"]["id"],
            name = data["server"]["name"]
        )

        api = ApiConfig(
            url=data["api"]["url"]
        )

        monitor = MonitorConfig(
            interfaces=data["monitor"]["interfaces"],
            ports=data["monitor"]["ports"]
        )

        return Config(
            server=server,
            api=api,
            monitor=monitor
        )
    
        

