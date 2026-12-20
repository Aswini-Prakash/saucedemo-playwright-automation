import pytest

from config.config import time_out


@pytest.fixture(autouse=True)
def setup_page(page):

    # Set default timeout for all tests
    page.set_default_timeout(time_out)
