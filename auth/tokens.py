# import httpx
# from connections.redis_connection import redis
# from config import SYNC_SERVICE_URL  

# TOKEN_KEY = "sync_service_admin_jwt"

# ADMIN_EMAIL = "admin@gmail.com"
# ADMIN_PASSWORD = "diya123"


# async def login_as_admin():
#     async with httpx.AsyncClient() as client:
#         response = await client.post(
#             f"{SYNC_SERVICE_URL}/auth/login",
#             json={
#                 "email": ADMIN_EMAIL,
#                 "password": ADMIN_PASSWORD
#             }
#         )

#     response.raise_for_status()
#     token = response.json()["access_token"]
#     await redis_client.setex(TOKEN_KEY, 3600, token)

#     return token


#     # cache token for 1 hour
#     await redis.setex(TOKEN_KEY, 3600, token)
#     print("🔐 New admin token stored in Redis")

#     return token


# async def get_admin_token():
#     token = redis.get(TOKEN_KEY)

#     if token:
#         print("✅ Using cached admin token")
#         return token.decode() if isinstance(token, bytes) else token

#     print("⚠️ Token missing / expired → logging in")
#     return await login_as_admin()

# from connections.redis_connection import redis_client
# from config import PROJECT1_URL
# import httpx

# TOKEN_KEY = "project1_jwt"

# async def login_to_project():
#     async with httpx.AsyncClient() as client:
#         response = await client.post(
#             f"{PROJECT1_URL}/<REAL_LOGIN_ENDPOINT>",
#             json={
#                 "email": "admin@gmail.com",
#                 "password": "diya123"
#             }
#         )

#     response.raise_for_status()
#     token = response.json()["access_token"]

#     await redis_client.setex(TOKEN_KEY, 3600, token)
#     return token

# async def get_project_token():
#     token = await redis_client.get(TOKEN_KEY)
#     if token:
#         return token
#     return await login_to_project()



import httpx
from connections.redis_connection import redis_client
from config import PROJECT1_URL

TOKEN_KEY = "project1_jwt"

ADMIN_EMAIL = "admin@gmail.com"
ADMIN_PASSWORD = "diya123"


async def login_to_project():
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{PROJECT1_URL}/auth/login",   # ⚠️ change ONLY if endpoint differs
            json={
                "email": ADMIN_EMAIL,
                "password": ADMIN_PASSWORD
            }
        )

    response.raise_for_status()
    token = response.json()["access_token"]

    # ✅ STORE TOKEN IN REDIS
    await redis_client.setex(TOKEN_KEY, 3600, token)

    return token


async def get_project_token():
    token = await redis_client.get(TOKEN_KEY)

    if token:
        print("✅ Using cached admin token")
        return token

    print("🔐 Token missing, logging in...")
    return await login_to_project()

# import httpx
# from connections.redis_connection import redis_client
# from config import PROJECT1_URL

# TOKEN_KEY = "project1_jwt"

# async def login_to_project():
#     async with httpx.AsyncClient() as client:
#         response = await client.post(
#             f"{PROJECT1_URL}/auth/login",
#             json={
#                 "email": "admin@gmail.com",
#                 "password": "diya123"
#             }
#         )

#     response.raise_for_status()
#     token = response.json()["access_token"]

#     # ✅ store token in Redis (async)
#     await redis_client.setex(TOKEN_KEY, 3600, token)

#     return token


# async def get_admin_token():
#     # ✅ ALWAYS await redis calls
#     token = await redis_client.get(TOKEN_KEY)

#     if token:
#         return token


#     return await login_to_project()
