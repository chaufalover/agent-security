from core.logger import LoggerFactory
from core.config import ConfigLoader


logger = LoggerFactory.get_logger(__name__);

def main():
    
    logger.info("Inciando agente de seguridad")
    config = ConfigLoader.load()
    
    logger.info(f"ID: {config.server.id}")
    logger.info(f"Name: {config.server.name}")

    logger.info(f"API URL: {config.api.url}")

    logger.info(f"Interfaces: {config.monitor.interfaces}")

    logger.info(f"Puertos: {config.monitor.ports}")

    logger.info("Configuración cargada exitosamente")

if __name__ == "__main__":
    main()