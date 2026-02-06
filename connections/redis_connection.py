# import redis.asyncio as redis

# REDIS_URL = "redis://localhost:6379/0"

# import redis
# import json
# from flask import jsonify
# redis=redis.Redis(
#     host="localhost",
#     port=6379,
#     decode_responses=True
# )

# def get_cache(key):
#     data=redis.get(key)
#     return json.loads(data) if data else None

# def set_cache(key,value,ttl=100):
#     redis.setex(key,ttl,json.dumps(value))

# def delete_cache(key):
#     redis.delete(key)
    

# # ------------------------
# # Customer ↔ HubSpot
# # ------------------------
# async def get_customer_hubspot_id(internal_id: int):
#     return await redis.get(f"customer:{internal_id}")

# async def set_customer_mapping(internal_id: int, hubspot_id: str):
#     await redis.set(f"customer:{internal_id}", hubspot_id)

# # ------------------------
# # Ticket ↔ HubSpot
# # ------------------------
# async def get_ticket_hubspot_id(internal_id: int):
#     return await redis.get(f"ticket:{internal_id}")

# async def set_ticket_mapping(internal_id: int, hubspot_id: str):
#     await redis.set(f"ticket:{internal_id}", hubspot_id)

import redis.asyncio as redis

# Redis connection (async)
redis_client = redis.from_url(
    "redis://localhost:6379/0",
    decode_responses=True
)
