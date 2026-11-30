import logging

from app import config, notifier

log = logging.getLogger(__name__)


def process(
    tasks_count: dict[str, int], 
    previous: dict[str, int] | None,
) -> dict[str, int]:
    """
    Сравнивает текущее состояние с прошлым снимком и шлёт уведомления.
    """
    current = _filter_targets(tasks_count, config.load_targets())
    
    if previous is None:
        notifier.send(f"Мониторинг запущен. ПВЗ с заказами сейчас: {len(current)}")
        return current

    lines = []
    for address, qty in current.items():
        old_qty = previous.get(address, 0)
        if qty > old_qty:
            lines.append(f"📍 {address}: +{qty - old_qty} (всего {qty})")

    if lines:
        notifier.send("🆕 Новые задания:\n" + "\n".join(lines))
        log.info("Уведомление отправлено, ПВЗ: %s", len(lines))

    return current



def _filter_targets(task_counts: dict[str, int], targets: list[str]) -> dict[str, int]:
    if not targets:
        return task_counts

    result = {}

    for address, qty in task_counts.items():
        for target in targets:
            target_parts = target.lower().split()

            if not target_parts:
                continue

            street_parts = target_parts[:-1]
            target_house = target_parts[-1].strip(",")

            address_parts = address.lower().replace(",", " ").split()
            address_house = address_parts[-1].strip(",")

            if (
                all(part in address_parts for part in street_parts) 
                and target_house == address_house
            ):
                result[address] = qty
                break    

    return result
