#!/usr/bin/env python
"""Database migrations setup"""
import os
from alembic.config import Config
from alembic.command import init, upgrade

def init_alembic():
    """Initialize Alembic for migrations"""
    config = Config("alembic.ini")
    config.set_main_option("sqlalchemy.url", os.getenv("DATABASE_URL"))
    
    # Generate migration
    # upgrade(config, "head")

if __name__ == "__main__":
    init_alembic()
