import pytest
from global_fleet.pages.login_page import LoginPage


class TestLogin:
    @pytest.mark.parametrize("username,expected_outcome", [
        ("standard_user", "success"),
        ("locked_out_user", "Epic sadface: Sorry, this user has been locked out."),
        ("problem_user", "success"),
        ("performance_glitch_user", "success"),
        ("error_user", "success"),
        ("visual_user", "success"),])
    def test_login(self, driver, ui_base_url, username, test_password, expected_outcome):
        page = LoginPage(driver)
        page.load(ui_base_url)
        page.login(username, test_password)
        if expected_outcome == "success":
            assert page.is_login_successful(), \
                f"Expected success but login failed"
        else:
            error = page.get_error_message()
            assert expected_outcome in error, \
                f"Expected '{expected_outcome}' in error, but got '{error}'"

    # def test_login_with_dynamic_user(driver, ui_base_url, dynamic_test_user):
    #     page = LoginPage(driver)
    #     page.load(ui_base_url)
    #     page.login(dynamic_test_user["username"], dynamic_test_user["password"])
    #     assert page.is_login_successful()