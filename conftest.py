import pytest
import allure

from config.config import time_out


@pytest.fixture(autouse=True)
def setup_page(page):
    # Set default timeout for all tests
    page.set_default_timeout(time_out)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    # Capture screenshot only when the test execution fails
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page:
            try:
                screenshot = page.screenshot(full_page=True)

                allure.attach(
                    screenshot,
                    name=f"{item.name}-failure",
                    attachment_type=allure.attachment_type.PNG
                )

            except Exception as error:
                allure.attach(
                    str(error),
                    name="Screenshot capture error",
                    attachment_type=allure.attachment_type.TEXT
                )
