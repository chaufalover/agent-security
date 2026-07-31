
from core.config import ConfigLoader
from pathlib import Path

config = ConfigLoader.load(path=Path("config.yaml"))

print(config.server.id)
print(config.server.name)

print(config.api.url)

print(config.monitor.interfaces)

print(config.monitor.ports)