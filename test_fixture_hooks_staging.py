class TestFixtureHooksSIT:
    # Establish DB connection to user database
    def test_db_connection(self, db_connection):
        assert db_connection == "connected"
        print(f"Test passed in SIT.")

    # Establish DB connection to admin database
    def test_db_connection_another(self, db_connection):
        assert db_connection == "connected"
        print(f"Test another passed in SIT.")

class TestFixtureHooksUAT:
    # Establish DB connection to user database
    def test_db_connection(self, db_connection):
        assert db_connection == "connected"
        print(f"Test passed in UAT.")

    # Establish DB connection to admin database
    def test_db_connection_another(self, db_connection):
        assert db_connection == "connected"
        print(f"Test another passed in UAT.")     