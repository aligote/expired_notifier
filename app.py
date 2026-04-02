#!/usr/bin/env python
import asyncio
import asyncpg
import logging
from config import DB_CONFIG

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

async def process_expired():
    logger.info("Processing expired configs...")
    # заглушка
    return 0

async def main():
    logger.info("Expired Notifier started")
    await process_expired()

if __name__ == "__main__":
    asyncio.run(main())
