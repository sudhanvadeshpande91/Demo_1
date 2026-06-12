from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class Login_Page_Class:
    text_email_id= "email"
    text_password= "password"
    click_login_register_button_xpath= "//a[normalize-space()='Login']"
    click_menu_button_xpath= "//a[@role='button']"
    click_logout_button_xpath= "//a[normalize-space()='Logout']"

    def __init__(self, driver):
        self.driver= driver
    def Enter_Email(self, email):
        self.driver.find_element(By.ID, self.text_email_id).send_keys(email)
    def Enter_Password(self, password):
        self.driver.find_element(By.ID, self.text_password).send_keys(password)
    def Click_Login_Register_Button(self):
        self.driver.find_element(By.XPATH, self.click_login_register_button_xpath).click()
    def Click_Menu_button(self):
        self.driver.find_element(By.XPATH, self.click_menu_button_xpath).click()
    def Click_Logout_Button(self):
        self.driver.find_element(By.XPATH, self.click_logout_button_xpath).click()
    def verify_menu_button_visibility(self):
        try:
            wait= WebDriverWait(self.driver, 5)
            wait.until(expected_conditions.visibility_of_element_located((By.XPATH, self.click_menu_button_xpath)))
            self.driver.find_element(By.XPATH, self.click_menu_button_xpath)
            return "pass"
        except:
            return "fail"