from enum import StrEnum


class GlucoseLevel(StrEnum):
    LOW = "Низкий"
    NORMAL = "Норма"
    HIGH = "Высокий"


class Section(StrEnum):
    DASHBOARD = "Панель управления"
    TELEMETRY = "Телеметрия"
    ALERTS = "Тревоги"
    SETTINGS = "Настройки"
