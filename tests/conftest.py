import pytest

from user_backend.db.session import engine
from user_backend.models.user import User
from user_backend.models.base import Base


@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def user_id():
    with engine.begin() as conn:
        result = conn.execute(
            User.__table__.insert().values(name="Ivan Ivanov", age=20, male=True)
        )
        return result.inserted_primary_key[0]
