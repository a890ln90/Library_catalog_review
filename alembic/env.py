import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from logging.config import fileConfig

from sqlalchemy import pool, engine_from_config
from sqlalchemy.engine import Connection

from alembic import context

# Импортировать config и Base
from library_catalog.core.config import settings
from library_catalog.core.database import Base

# Импортировать все модели (ОБЯЗАТЕЛЬНО!)
from library_catalog.data.models import book  # noqa
from library_catalog.data.repositories import base_repository
from library_catalog.data.repositories import book_repository
# this is the Alembic Config object
config = context.config

# Alembic надёжнее гонять через синхронный драйвер; приложение по-прежнему использует asyncpg.
_sync_url = str(settings.database_url).replace(
    "postgresql+asyncpg://", "postgresql+psycopg://", 1
)
config.set_main_option("sqlalchemy.url", _sync_url)

# Interpret the config file for Python logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Установить target_metadata из Base
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode (sync engine — стабильнее с Alembic на Windows)."""
    configuration = config.get_section(config.config_ini_section, {})
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        do_run_migrations(connection)
    connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()