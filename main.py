from core.config import ConfigLoader

config = ConfigLoader.load()

print(config.server.id)
print(config.server.name)

print(config.api.url)

print(config.monitor.interfaces)

print(config.monitor.ports)