import base64
import os

import pytest
from selenium import webdriver

driver = None



def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )


@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    driver.implicitly_wait(5)



    options = webdriver.ChromeOptions()
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)
    options.add_argument("--disable-features=PasswordLeakDetection")

    driver = webdriver.Chrome(options=options)


    driver.implicitly_wait(4)

    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    yield driver
    driver.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    """
    Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
            os.makedirs(reports_dir, exist_ok=True)  # Creates 'reports' folder if missing

            # Sanitize filename to remove special characters like [ ] or /
            safe_name = report.nodeid.replace("::", "_").replace("/", "_").replace("[", "_").replace("]", "")
            file_name = os.path.join(reports_dir, safe_name + ".png")
            print("file name is " + file_name)

            _capture_screenshot(file_name)
            if os.path.exists(file_name):
                # Encode image as base64 so it always renders in any browser
                with open(file_name, "rb") as image_file:
                    encoded_string = base64.b64encode(image_file.read()).decode()

                html = (
                    f'<div><img src="data:image/png;base64,{encoded_string}" '
                    f'alt="screenshot" style="width:304px;height:228px;" '
                    f'onclick="window.open(this.src)" align="right"/></div>'
                )
                extra.append(pytest_html.extras.html(html))
        report.extras = extra


def _capture_screenshot(file_name):
    if driver:
        driver.get_screenshot_as_file(file_name)

