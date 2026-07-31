import logging

class LoggerFactory:

    _configured = False

    @staticmethod
    def get_logger(name: str) -> logging.Logger:
        if not LoggerFactory._configured:
            logging.basicConfig(
                level=logging.DEBUG,
                format='[%(levelname)s] %(asctime)s %(name)s:%(lineno)d - %(message)s'
            )

            LoggerFactory._configured = True

        return logging.getLogger(name)