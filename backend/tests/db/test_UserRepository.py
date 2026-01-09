import pytest
from app.db.UserRepository import UserRepository

@pytest.mark.asyncio
async def test_create_user():
    repo = UserRepository()
    user_id = await repo.create_user(username='test', first_name='test', last_name='test')
    assert user_id is not None
    assert isinstance(user_id, str)



