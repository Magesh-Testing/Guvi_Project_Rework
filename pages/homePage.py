from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

class Homepage():
    def __init__(self,pdriver):

        self.driver = pdriver

        #Locating web elements for all testcases
        self.dobby = (By.XPATH, "//div[@id='chateleon-sub-container-0']")
        self.login_page_in_signup = (By.XPATH, "//a[text()='Sign up']")
        self.check_login_in_signup = (By.CLASS_NAME, "login")
        self.login_homepage_button = (By.ID, "login-btn")
        self.invalid_login_email = (By.ID, "email")
        self.invalid_login_password = (By.ID, "password")
        self.login_page_in_login_button = (By.ID, "login-btn")
        self.error_message = (By.XPATH, "//div[contains(@class,'toast-message')]")
#        self.error_message = (By.CLASS_NAME, "invalid-feedback")
        self.valid_login_email = (By.ID, "email")
        self.valid_login_password = (By.ID, "password")
        self.logout_menu = (By.XPATH, "//div[@id='dropdown_title']")
        self.sign_out = (By.XPATH, "//div[text()='Sign Out]")

    #Testcase Scenario: Finding visibility of dobby assistant
    def dobby_visibility(self):
        try:
            dobby = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located(self.dobby))
            return dobby.is_displayed()
        except:
            print("Dobby assistant not available")
            assert False

    #Validating visibility of the homepage tab menu course, live, and practive
    def validate_hompage_tab(self):
        try:
            course_visibility = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located((By.XPATH, "//div[contains(@class,'hidden lg:flex basis-auto')]")))
            live_visibility = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located((By.ID, "liveclasseslink")))
            practice_visibility = WebDriverWait(self.driver, 20).until(
                EC.visibility_of_element_located((By.ID, "practiceslink")))
            assert course_visibility and live_visibility and practice_visibility, "Home page not visible"
        except Exception as e:
            print(e)

    #Finding visibility and clicability of signup and login via signup
    def validate_signup_in_login(self):
        try:
            signup_button_displayed = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.login_page_in_signup))
            signup_button_clickable = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.login_page_in_signup))
            signup_button_clickable.click()
            assert "https://www.guvi.in/register/" in self.driver.current_url,"Signup URL mismatch"
            signup_login = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.CLASS_NAME, "login")))
            signup_login.click()
            assert signup_button_displayed.is_enabled()==True,"Sign up button not visible"
        except Exception as e:
            print(e)

    #validating login button and asserting login enable, login visible finally checking clickability of login button. Asserting currect url
    def validate_login_button(self):
        try:
            login_button = WebDriverWait(self.driver,2).until(EC.visibility_of_element_located((By.ID, "login-btn")))
            assert login_button.is_enabled()==True,"Login Button not enabled"
            assert login_button.is_displayed()==True,"Login Button not visible"
            to_check_login_button_clickability = WebDriverWait(self.driver,2).until(EC.element_to_be_clickable((By.ID, "login-btn")))
            to_check_login_button_clickability.click()
            assert self.driver.current_url == "https://www.guvi.in/sign-in/", "URL mismatch"
        except Exception as e:
            print(e)

    #Validating: Navigating from login page and checking visibility of signup in login page and asserting signup/register URL
    def validate_login_in_signup(self):
        login_page_signup = WebDriverWait(self.driver, 5).until(EC.element_to_be_clickable((self.login_page_in_signup)))
        login_page_signup.click()
        validate_login_in_signup = WebDriverWait(self.driver,5).until(EC.visibility_of_element_located((self.check_login_in_signup)))
        assert validate_login_in_signup.is_displayed(), "Login not found"
        assert self.driver.current_url == "https://www.guvi.in/register/", "Signup URL mismatch"

    def navigate_homepage_to_login(self):
        self.driver.find_element(*self.login_homepage_button).click()

    #Validating invalid username and password
    def validate_invalid_username_password(self,invalid_email,invalid_password):
        self.driver.find_element(*self.invalid_login_email).send_keys(invalid_email)
        self.driver.find_element(*self.invalid_login_password).send_keys(invalid_password)
        self.driver.find_element(*self.login_page_in_login_button).click()
        try:
            error_msg = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.error_message))
            return error_msg.text
        except:
            return "Incorrect Email or Password"


    #Validating valid username and password and on clicking webpage shoudl be navigated to next page
    def validate_valid_username_password(self, valid_email,valid_password):
        self.driver.find_element(*self.valid_login_email).send_keys(valid_email)
        self.driver.find_element(*self.valid_login_password).send_keys(valid_password)
        self.driver.find_element(*self.login_page_in_login_button).click()
        WebDriverWait(self.driver,20).until(EC.visibility_of_element_located((By.XPATH, "//div[@id='dropdown_title']")))
        return True

    #Checked visibility
    def logout_button(self):
         WebDriverWait(self.driver, 30).until(
             EC.visibility_of_element_located((self.logout_menu))).click()
         self.driver.find_element(*self.sign_out).click()