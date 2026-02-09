from sqlalchemy.ext.asyncio import AsyncSession
from ...core.database import get_db


# Re-export get_db for easier imports
get_db = get_db