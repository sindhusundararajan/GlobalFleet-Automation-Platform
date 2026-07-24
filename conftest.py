import pytest
import requests
import mysql.connector
import os
import uuid
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture()
def driver():
    # SETUP
    options = webdriver.ChromeOptions()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    # Set maximum window size
    options.add_argument("--window-size=1920,1080")

    # Check whether its running in Docker
    if os.environ.get("DOCKER"):
        hub_url = os.environ.get(
            "SELENIUM_HUB_URL", "http://chrome:4444/wd/hub")
        driver = webdriver.Remote(command_executor=hub_url, options=options)
        driver.set_page_load_timeout(60)

    else:
        driver = webdriver.Chrome(service=Service(
            ChromeDriverManager().install()), options=options)

    # Hands to the test
    yield driver

    # TearDown
    driver.quit()  # close browser window and kill chromedriver process; close() only closes the window


# What goes in the conftest.py --> Base URL, Setup, Teardown
# Base URL
load_dotenv()


@pytest.fixture(scope="session")
def ui_base_url():
    url = os.getenv("UI_BASE_URL")
    return url


@pytest.fixture(scope="session")
def test_password():
    user_password = os.getenv("TEST_PASSWORD")
    return user_password


@pytest.fixture(scope="session")
def api_base_url():
    url = os.getenv("API_BASE_URL")
    return url


@pytest.fixture(scope="session")
def auth_headers():
    return {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": "Bearer mock_token_12345"
    }


@pytest.fixture
def dynamic_test_user(api_base_url, auth_headers):
    unique_id = uuid.uuid4().hex[:8]
    username = f"testuser_{unique_id}"
    password = "SecurePass123!"
    email = f"{username}@example.com"

    signup_payload = {
        "username": username,
        "password": password,
        "email": email
    }
    response = requests.post(
        f"{api_base_url}/signup", json=signup_payload, headers=auth_headers)
    assert response.status_code in [
        200, 201], f"Signup failed: {response.status_code}"

    user_data = response.json()
    user_id = user_data.get("id")

    # Hand control to test
    yield {"username": username, "password": password, "user_id": user_id}

    # Teardown
    if user_id:
        delete_response = requests.delete(
            f"{api_base_url}/users/{user_id}", headers=auth_headers)
        assert delete_response.status_code in [
            200, 204, 404], f"Cleanup failed for user {user_id}"


@pytest.fixture
def managed_dispatch_lifecycle(api_base_url, auth_headers):
    """
    Handles the complete Test Data lifecycle management
    1. SETUP: Dynamically create the test resources before the test runs 


    """
    # SET UP Phase
    payload = {
        "name": "GlobalFleet Automated Test Dispatch",
        "service_type": "express"
    }

    response = requests.post(
        f"{api_base_url}/users", json=payload, headers=auth_headers)
    assert response.status_code in [
        200, 201], f"Setup failed: couldnt create test data. Status: {response.status_code}"

    dispatch_data = response.json()
    '''
    dispatch_data is created for 2 main reasons.
        - To pass unique ids and capture it.
        - To handle cleanup

    '''
    resource_id = dispatch_data.get("id")

    # Yield- hand control over to the test function
    yield dispatch_data

    # Teardown phase
    if resource_id:
        delete_response = requests.delete(
            f"{api_base_url}/users/{resource_id}", headers=auth_headers)
        # Accepting standard success
        assert delete_response.status_code in [
            200, 204, 404], f"TearDown failed: Couldnt able to delete the resourse {resource_id}"


@pytest.fixture()
def db_cursor():
    # 1. import mysql.connector — where does this import go?
    # 2. open a connection using host/user/password/database from .env
    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    # 3. create a cursor from that connection
    cursor = conn.cursor()
    # 4. yield the cursor
    yield cursor
    # 5. teardown: close the cursor, then close the connection
    cursor.close()
    conn.close()
