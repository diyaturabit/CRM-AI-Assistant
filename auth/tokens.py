import httpx
from connections.redis_connection import redis_client
from config import PROJECT1_URL

TOKEN_KEY = "project1_jwt"
ADMIN_EMAIL = "admin@gmail.com"
ADMIN_PASSWORD = "diya123"


async def login_to_project():
    print("➡️ login_to_project() CALLED")

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.post(
            f"{PROJECT1_URL}/auth/login",
            json={"email": ADMIN_EMAIL, "password": ADMIN_PASSWORD}
        )

    response.raise_for_status()

    token = response.json().get("access_token")
    if not token:
        raise RuntimeError("❌ access_token missing")

    await redis_client.setex(TOKEN_KEY, 3600, token)
    print("💾 Token saved to Redis")

    return token


async def get_project_token():
    print("🔎 get_project_token() called")

    token = await redis_client.get(TOKEN_KEY)
    print("🧪 Token from Redis:", token)

    if token:
        return token

    return await login_to_project()

if __name__ == "__main__":
    import asyncio

    async def test():
        token = await get_project_token()
        print("TOKEN:", token)

        token2 = await get_project_token()
        print("TOKEN AGAIN:", token2)

    asyncio.run(test())

