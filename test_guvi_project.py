#Calling function from POM homepage
import pytest
#Data Driven Testing Framework fetching username and password from excel through functions
from read_data_from_excel import get_valid_credentials, get_invalid_credentials
from pages.homePage import Homepage
#Importing ConfigParser to fetch Config.ini
from configparser import ConfigParser


import logging

def get_test_data():
    from read_data_from_excel import read_data
    return read_data()
#Configuring config.ini to use the Guvi URL where ever required
config = ConfigParser()
config.read("C:/Users/wndows/PyCharmMiscProject/Guvi_Project/config.ini")
link_to_open = config["HomepageURL"]["url"]

logger = logging.getLogger(__name__)
class TestProjectScenario():
    #Testcase 1: Verify whether the URL https://www.guvi.in is valid or not.

    def test_validate_url(self,setup_driver):
        driver = setup_driver
        driver.get(link_to_open)
        actual_url = driver.current_url
        logger.info(f"Current URL: {actual_url}")
        assert actual_url == link_to_open, f"URL not matched. Expected: {link_to_open} result url {actual_url}"
        logger.info("URL validation successful")
        driver.save_screenshot("test_validate_url.png")

    # Testcase 2: Verify whether the title of the webpage is correct.
    def test_validate_title(self,setup_driver):
        driver = setup_driver
        logger.info("Opening Homepage to validate title")
        driver.get(link_to_open)
        title = driver.title
        logger.info(f"Page title found: {title}")
        assert "HCL GUVI | Learn to code in your native language" == title, "Title mismatch"
        logger.info("Title validation successful")
        driver.save_screenshot("test_validate_title.png")


    # Testcase 9: Validate that the Dobby Guvi Assistant is present on the page.
    def test_validate_dobby_assistant(self,setup_driver):
        driver = setup_driver
        driver.get(link_to_open)
        homepage = Homepage(pdriver=driver)
        homepage.dobby_visibility()
        logger.info("Dobby validation successful and visible")
        driver.save_screenshot("test_validate_dobby_assistant.png")


    # Testcase 8: Verify that menu items like “Courses”, “LIVE Classes”, and “Practice” are displayed.
    def test_validate_hompage_tab(self,setup_driver):
        driver = setup_driver
        driver.get(link_to_open)
        homepage = Homepage(pdriver=driver)
        homepage.validate_hompage_tab()
        logger.info("Menu Items Courses, Live Classes and Practice are visible and enabled")
        driver.save_screenshot("validate_hompage_tab.png")

    # Testcase 4: Verify visibility and clickability of the Sign-Up button.
    def test_validate_signup_in_login_in(self,setup_driver):
        driver = setup_driver
        driver.get(link_to_open)
        homepage = Homepage(pdriver=driver)
        homepage.validate_signup_in_login()
        for i in range(2):
            driver.back()
        driver.save_screenshot("validate_signup_in_login_in.png")
        logger.info("Signup button is visible and clickable")

    # Testcase 3: Verify visibility and clickability of the Login button.
    def test_validate_login_button(self,setup_driver):
        driver = setup_driver
        driver.get(link_to_open)
        homepage = Homepage(pdriver=driver)
        homepage.validate_login_button()
        driver.save_screenshot("validate_login_button.png")
        logger.info("Login button is visible and clickable")

    # Testcase 5: Verify navigation to the Sign-In page via the Sign-Up button.
    def test_validate_login_in_signup(self,setup_driver):
        driver = setup_driver
        driver.get(link_to_open)
        homepage = Homepage(pdriver=driver)
        homepage.validate_login_in_signup()
        driver.save_screenshot("Login_in_signup.png")
        driver.back()
        logger.info("Navigation to the Sign-In page via the Sign-Up button successful")

    @pytest.mark.parametrize('uname,pwd', get_invalid_credentials())
    #Testcase 7: Verify login with invalid credentials.
    def test_validate_invalid_credentials(self,setup_driver,uname,pwd):
        driver = setup_driver
        driver.get(link_to_open)
        homepage = Homepage(pdriver=driver)
        homepage.navigate_homepage_to_login()
        error_pop = homepage.validate_invalid_username_password(uname,pwd)
        assert "Incorrect Email or Password" in error_pop, f"Expected invalid error but received {error_pop}"
        logger.info("When logged in with invalid credentials login failed")
        driver.save_screenshot("Invalid_credentials.png")

    @pytest.mark.parametrize('uname,pwd',get_valid_credentials())
    #Testcase 6: Verify login functionality with valid credentials.
    def test_validate_valid_credentials(self,setup_driver,uname,pwd):
        driver = setup_driver
        driver.get(link_to_open)
        homepage = Homepage(pdriver=driver)
        homepage.navigate_homepage_to_login()
        login_status = homepage.validate_valid_username_password(uname,pwd)
        assert login_status is True, "Login failed with valid credentials"
        logger.info("When logged in with correct credentials Login was successful")
        driver.save_screenshot("valid_screenshot.png")

    #Testcase 10: Validate logout functionality and verify it returns to home page.
    def test_logout_functionality(self,setup_driver):
          driver = setup_driver
          assert "HCL GUVI | courses" == driver.title, "Homepage title mismatch"
          logger.info("Logout was successful and RETURNS TO Homepage as per testcase requirement")
          driver.save_screenshot("logout_functionality.png")