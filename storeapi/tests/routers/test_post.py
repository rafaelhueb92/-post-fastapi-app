import pytest
from httpx import AsyncClient


async def create_post(body: dict, async_client: AsyncClient) -> dict:
    response = await async_client.post("/posts/", json={"body": body})
    return response.json()


@pytest.mark.anyio
async def test_create_post(async_client: AsyncClient):
    body = "test Post"
    response = await async_client.post("/posts/", json={"body": body})
    assert response.status_code == 200
    assert response.json()["body"] == body


@pytest.mark.anyio
async def test_create_post_empty_body(async_client: AsyncClient):
    response = await async_client.post("/posts/", json={})
    assert response.status_code == 422
