import json
import pytest
import pytest_html
import selenium.webdriver
import os

@pytest.fixture(scope='session')
def config():
    # Read the file:
    with open('config.json') as config_file:
        config = json.load(config_file)
    # Assert values are acceptable:
    assert config['browser'] in ['Chrome', 'Firefox', 'Headless Chrome']
    assert isinstance(config['implicit_wait'], int)
    assert config['implicit_wait'] > 0

    return config

@pytest.fixture
def driver(config):
    # Initialize the WebDriver instance
    if config['browser'] == 'Chrome':
        browser = selenium.webdriver.Chrome()
    elif config['browser'] == 'Firefox':
        browser = selenium.webdriver.Firefox()
    elif config['browser'] == 'Headless Chrome':
        opts = selenium.webdriver.ChromeOptions()
        opts.add_argument('headless')
        browser = selenium.webdriver.Chrome(options=opts)
    else:
        raise Exception(f'Browser {config["browser"]} is not supported')

    # Return the WebDriver instance for the setup
    yield browser

    # Quit the WebDriver instance for the cleanup
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("screenshots", exist_ok=True)
            screenshot_path = f"screenshots/{item.name}.png"
            driver.save_screenshot(screenshot_path)
            print(f"\n[Screenshot saved] {screenshot_path}")

            # інтеграція зі звітом pytest-html
            html_plugin = item.config.pluginmanager.getplugin("html")
            if html_plugin is not None:
                extra = getattr(rep, "extra", [])
                extra.append(html_plugin.extras.image(screenshot_path))
                rep.extra = extra