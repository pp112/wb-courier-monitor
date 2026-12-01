from app import config


def start():
    config.PROXY_FLAG.parent.mkdir(parents=True, exist_ok=True)
    config.PROXY_FLAG.touch()


def stop():
    config.PROXY_FLAG.unlink(missing_ok=True)