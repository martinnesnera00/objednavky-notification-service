import logging

from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError

from app.config import get_database_settings

engine = create_engine(get_database_settings().url, connect_args={"connect_timeout": 5})

logger = logging.getLogger(__name__)

def is_db_up():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
            return True
    except SQLAlchemyError as e:
        logger.warning("Database connection error:%s",e)
        return False