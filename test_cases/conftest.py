import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="class")
def browser_setup(request):
    browser= request.config.getoption("--browser")
    if browser== "chrome":
        print("\n Opening Chrome browser")
        chrome_options= webdriver.ChromeOptions()

        chrome_options.add_experimental_option("prefs", {"credentials_enable_service": False,
                                                         "profile.password_manager_enabled": False})
        driver = webdriver.Chrome(options=chrome_options)
    elif browser== "firefox":
        print("\n Opening Firefox browser")
    elif browser== "edge":
        print("\n Opening Edge browser")
    elif browser== "--headless":
        print("\n Opening Headless browser")
        chrome_options= webdriver.ChromeOptions()
        chrome_options.add_argument("--headless")
        driver = webdriver.Chrome(options=chrome_options)
    else:
        print("\n Opening Chrome browser")
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("prefs", {"credentials_enable_service": False,
                                                         "profile.password_manager_enabled": False})
        driver = webdriver.Chrome(options=chrome_options)
        driver.maximize_window()
        driver.implicitly_wait(5)
        request.cls.driver = driver
        yield driver
        print("\n Browser Closed")
        driver.quit()

def pytest_metadata(metadata):
    metadata["project Name"]= "Credkart Automation"
    metadata["Environment"]= "QA Environment"
    metadata["Tester Name"]= "Credence"

    del metadata["Platform"]