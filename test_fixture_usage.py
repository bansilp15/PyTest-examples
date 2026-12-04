import pytest;

# Fixture that returns page details
@pytest.fixture
def page_details():
    return [
        { "url": "https://sit-test.com", "title": "SIT Website" },
        { "url": "https://uat-test.com", "title": "UAT website" },
        { "url": "https://prod-test.com", "title": "Production Website" }
    ]

# Fixture that returns the environment details
@pytest.fixture
def env_details():
    return [
        { "name": "sit", "version": "3.50" },
        { "name": "uat", "version": "3.49" },
        { "name": "prod", "version": "3.48"}
    ]

class TestFixtureUsage:

    # Test case to verify and print SIT details 
    def test_sit_details(self, page_details, env_details):
        assert env_details[0]['name'] == "sit"
        assert page_details[0]['url'] == "https://sit-test.com"
        print(f"Current env: {env_details[0]['name']} with version: {env_details[0]['version']}")
        print(f"URL loads as {page_details[0]['url']} with title: {page_details[0]['title']}")

    # Test case to verify and print UAT details 
    def test_uat_details(self, page_details, env_details):
        assert env_details[1]['name'] == "uat"
        assert page_details[1]['url'] == "https://uat-test.com"
        print(f"Current env: {env_details[1]['name']} with version: {env_details[1]['version']}")
        print(f"URL loads as {page_details[1]['url']} with title: {page_details[1]['title']}")
    
    # Test case to verify and print Production details 
    def test_prod_details(self, page_details, env_details):
        assert env_details[2]['name'] == "prod"
        assert page_details[2]['url'] == "https://prod-test.com"
        print(f"Current env: {env_details[2]['name']} with version: {env_details[2]['version']}")
        print(f"URL loads as {page_details[2]['url']} with title: {page_details[2]['title']}")