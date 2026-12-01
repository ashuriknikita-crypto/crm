from backend.extensions import db


def init_models():
    """Инициализация моделей и создание таблиц (заглушка для будущих моделей)."""
    return db


__all__ = ["init_models"]