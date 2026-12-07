import json
import yaml
import pytest
from pages.login_page import LoginPage
# from pages.exceptions_page import ExceptionsPage

@pytest.fixture(scope="session")
def config():
    with open("config/config.yaml", "r") as f:
        return yaml.safe_load(f)

@pytest.fixture(scope="session")
def test_data():
    with open("data/test_data.json", "r") as f:
        return json.load(f)

@pytest.fixture
def login_page(page):
    return LoginPage(page)

@pytest.fixture
def exceptions_page(page):
    return ExceptionsPage(page)
