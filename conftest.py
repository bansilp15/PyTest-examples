import pytest
import time

# This fixture simulates a database connection setup and teardown process.
# Use scope="session" to ensure the fixture is executed only once per test session, regardless of the number of test classes or methods that use it.
# Use scope="module" to ensure the fixture is executed once per test module, regardless of the number of test classes or methods in that module.
# Use scope="class" to ensure the fixture is executed once per test class, regardless of the number of test methods in that class.
# Use scope="function" to ensure the fixture is executed once per test function, regardless of the number of test methods in that function.

@pytest.fixture(scope="session")
def db_connection():
    status = "connected"
    print(f"Current db connection status is {status}")

    time.sleep(3)  # Simulate some setup time for the database connection
    yield status

    status = "disconnected"
    print(f"Current db connection status is {status}")