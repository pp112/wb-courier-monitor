import logging

import requests

from app import config

log = logging.getLogger(__name__)


class AuthError(Exception):
    pass


_rejected_auth = None


def fetch_task_counts() -> dict[str, int]:
    """
    Возвращает {адрес ПВЗ: количество заданий}.
    """
    result: dict[str, int] = {}

    for item in _request_tasks():
        raw_address = item["src_office"]["address_name"]
        address = raw_address.partition("Новосибирск, ")[2] or raw_address
        result[address] = sum(task["qty"] for task in item["tasks"])

    return result


def _request_tasks() -> list[dict]:
    global _rejected_auth

    auth = config.load_auth()
    if not auth:
        raise AuthError("Данных авторизации нет. Зайдите в приложение.")
    if auth == _rejected_auth:
        raise AuthError("Данные авторизации устарели. Зайдите в приложение.")
    
    r = requests.get(url=auth["url"], headers=auth["headers"], timeout=10)
    if r.status_code in (401, 403):
        _rejected_auth = auth
        raise AuthError("Данные авторизации устарели. Зайдите в приложение.")
    r.raise_for_status()

    log.info("Запрос к API WB выполнен успешно.")
    return r.json()
