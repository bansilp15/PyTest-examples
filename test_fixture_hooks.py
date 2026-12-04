import pytest;

@pytest.fixture
def db_connection():
    status = "connected"
    print(f"Current db connection status is {status}")

    yield status

    status = "disconnected"
    print(f"Current db connection status is {status}")

class TestFixtureHooks:
    # Establish DB connection to user database
    def test_db_connection(self, db_connection):
        assert db_connection == "connected"
        print(f"Test passed.")

    # Establish DB connection to admin database
    def test_db_connection_another(self, db_connection):
        assert db_connection == "connected"
        print(f"Test passed.")