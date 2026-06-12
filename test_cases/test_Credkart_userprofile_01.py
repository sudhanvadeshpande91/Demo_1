import pytest
from faker import Faker
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from page_objects.Login_page import Login_Page_Class
from page_objects.Registration_page import Registration_Page_Class
from utilities.Logger import log_generator_class
from utilities.Readproperties import ReadConfigClass


# @pytest.mark.usefixtures("browser_setup")
# class Test_User_profile:
#     driver=None
#     def test_verify_credkart_url_001(self):
#        self.driver.get("https://automation.credence.in/login")
#        if self.driver.title== "CredKart":
#             print(f"Driver title: {self.driver.title}")
#             self.driver.save_screenshot(".\\Screenshots\\test_verify_credkart_url_01_pass.png")
#        else:
#             self.driver.get(".\\Screenshots\\test_verify_credkart_url_01_fail.png")
#             assert False
#
#
#     def test_credkart_login_002(self):
#         self.driver.get("https://automation.credence.in")
#
#         email_id= "Credencetest@test.com"
#         pass_word = "Credence@123"
#         self.lp= Login_Page_Class(self.driver)
#
#         self.lp.Enter_Email(email_id)
#         self.lp.Enter_Password(pass_word)
#         self.lp.Click_Login_Register_Button()
#
#         if self.verify_menu_button_visibility()== "pass":
#             self.driver.save_screenshot(f".\\Screenshots\\User login SUCCESSFUL {self.email}.png")
#             self.lp.Click_Menu_Button()
#             self.lp.Click_Logout_Button()
#         else:
#             self.driver.save_screenshot(".\\Screenshots\\User login FAIL {self.email}.png")
#             assert False, "User Login Fail"
#
#     def test_Credekart_registration_003(self):
#         self.driver.get("https://automation.credence.in/register")
#         fake_username= Faker().user_name()
#         fake_email= Faker().email()
#         password_data= "Credence_user_101@123"
#         print(f"fake_username: {fake_username}")
#         print(f"fake_email: {fake_email}")
#
#         self.rp= Registration_Page_Class(self.driver)
#         self.rp.Enter_Name(fake_username)
#         self.rp.Enter_Email(fake_email)
#         self.rp.Enter_Password(password_data)
#         self.rp.Enter_Confirm_Password(password_data)
#         self.rp.Click_Login_Register_Button()
#
#         if self.rp.verify_menu_button_visibility()== "pass":
#             self.driver.save_screenshot(f".\\Screenshots\\User registration SUCCESSFUL {fake_username}.png")
#             self.rp.Click_Menu_Button()
#             self.rp.Click_Logout_Button()
#         else:
#             self.driver.save_screenshot(t".\\Screenshots\\User registration FAIL {fake_username}.png")
#             assert False, "User Registration Fail"

 ########################################################################################################################
    #27 jan 2026
 ########################################################################################################################

# @pytest.mark.usefixtures("browser_setup")
# class Test_User_profile:
#     driver=None
#     email= ReadConfigClass.get_data_for_email()
#     password= ReadConfigClass.get_data_for_password()
#     login_url= ReadConfigClass.get_data_for_login_url()
#     registration_url= ReadConfigClass.get_data_for_registration_url()
#     log= log_generator_class.log_gen_method()
#
#     def test_verify_credkart_url_001(self):
#         self.log.info("Testcase test_verify_credkart_url_001 is started")
#         self.driver.get(self.login_url)
#         self.log.info(f"Opening browser and getting {self.login_url}")
#         self.log.info(f"Checking driver title")
#         if self.driver.title== "CredKart":
#             self.log.info(f"Testcase test_verify_credkart_url_001 is PASSED")
#             self.log.info("Taking screenshot")
#             self.driver.save_screenshot(".\\Screenshots\\test_verify_credkart_url_01_pass.png")
#         else:
#             self.log.info("Testcase test_verify_credkart_url_001 is FAILED")
#             self.log.info("Taking screenshot")
#             self.driver.get(".\\Screenshots\\test_verify_credkart_url_01_fail.png")
#             assert False
#         self.log.info("Testcase test_verify_credkart_url_001 is completed.")

    #
    # def test_credkart_login_002(self):
    #     self.driver.get("https://automation.credence.in")
    #
    #     email_id= "Credencetest@test.com"
    #     pass_word = "Credence@123"
    #     self.lp= Login_Page_Class(self.driver)
    #
    #     self.lp.Enter_Email(email_id)
    #     self.lp.Enter_Password(pass_word)
    #     self.lp.Click_Login_Register_Button()
    #
    #     if self.verify_menu_button_visibility()== "pass":
    #         self.driver.save_screenshot(f".\\Screenshots\\User login SUCCESSFUL {self.email}.png")
    #         self.lp.Click_Menu_Button()
    #         self.lp.Click_Logout_Button()
    #     else:
    #         self.driver.save_screenshot(".\\Screenshots\\User login FAIL {self.email}.png")
    #         assert False, "User Login Fail"
    #
    # def test_Credekart_registration_003(self):
    #     self.driver.get("https://automation.credence.in/register")
    #     fake_username= Faker().user_name()
    #     fake_email= Faker().email()
    #     password_data= "Credence_user_101@123"
    #     print(f"fake_username: {fake_username}")
    #     print(f"fake_email: {fake_email}")
    #
    #     self.rp= Registration_Page_Class(self.driver)
    #     self.rp.Enter_Name(fake_username)
    #     self.rp.Enter_Email(fake_email)
    #     self.rp.Enter_Password(password_data)
    #     self.rp.Enter_Confirm_Password(password_data)
    #     self.rp.Click_Login_Register_Button()
    #
    #     if self.rp.verify_menu_button_visibility()== "pass":
    #         self.driver.save_screenshot(f".\\Screenshots\\User registration SUCCESSFUL {fake_username}.png")
    #         self.rp.Click_Menu_Button()
    #         self.rp.Click_Logout_Button()
    #     else:
    #         self.driver.save_screenshot(t".\\Screenshots\\User registration FAIL {fake_username}.png")
    #         assert False, "User Registration Fail"

 ########################################################################################################################
    #28 jan 2026
 ########################################################################################################################
@pytest.mark.usefixtures("browser_setup")
class Test_User_profile:
    driver=None
    email= ReadConfigClass.get_data_for_email()
    password= ReadConfigClass.get_data_for_password()
    login_url= ReadConfigClass.get_data_for_login_url()
    registration_url= ReadConfigClass.get_data_for_registration_url()
    log= log_generator_class.log_gen_method()

    @pytest.mark.smoke
    @pytest.mark.flaky(reruns=1, rerun_delay=1)
    # @pytest.mark.dependency(name="test_verify_credkart_url_001")
    @pytest.mark.order(1)
    def test_verify_credkart_url_001(self):
        self.log.info("Testcase test_verify_credkart_url_001 is started")
        self.driver.get(self.login_url)
        self.log.info(f"Opening browser and getting {self.login_url}")
        self.log.info(f"Checking driver title")
        if self.driver.title== "CredKart":
            self.log.info(f"Testcase test_verify_credkart_url_001 is PASSED")
            self.log.info("Taking screenshot")
            self.driver.save_screenshot(".\\Screenshots\\test_verify_credkart_url_01_pass.png")
        else:
            self.log.info("Testcase test_verify_credkart_url_001 is FAILED")
            self.log.info("Taking screenshot")
            self.driver.get(".\\Screenshots\\test_verify_credkart_url_01_fail.png")
            assert False
        self.log.info("Testcase test_verify_credkart_url_001 is completed.")


    @pytest.mark.smoke
    @pytest.mark.flaky(reruns=1, rerun_delay=1)
    # @pytest.mark.dependency(name="test_verify_credkart_url_001")
    @pytest.mark.order(2)
    def test_credkart_login_002(self):
        self.log.info(f"Testcase test_credkart_login_002 is STARTED")
        self.driver.get(self.login_url)
        self.log.info(f"Opening browser and getting {self.login_url}")

        # email_id= "Credencetest@test.com"
        # pass_word = "Credence@123"

        self.lp= Login_Page_Class(self.driver)

        self.log.info(f"Entering email {self.email}")
        self.lp.Enter_Email(self.email)

        self.log.info(f"Entering password")
        self.lp.Enter_Password(self.password)

        self.log.info(f"Clicking on Login button")
        self.lp.Click_Login_Register_Button()

        self.log.info("Checking login info")
        if self.lp.verify_menu_button_visibility()== "pass":
            self.log.info("User login passed and taking screenshot")
            self.driver.save_screenshot(f".\\Screenshots\\User login SUCCESSFUL {self.email}.png")
            self.log.info("Clicking on menu button")
            self.lp.Click_Menu_button()
            self.log.info("Clicking on logout button")
            self.lp.Click_Logout_Button()
        else:
            self.log.info("User login failed and taking screenshot")
            self.driver.save_screenshot(".\\Screenshots\\User login FAIL {self.email}.png")
            assert False, "User Login Fail"
        self.log.info(f"Testcase test_credkart_login_002 is completed")

    @pytest.mark.smoke
    @pytest.mark.flaky(reruns=1, rerun_delay=1)
    # @pytest.mark.dependency(name="test_verify_credkart_url_001")
    @pytest.mark.order(3)
    def test_Credekart_registration_003(self):
        self.log.info(f"Testcase test_Credekart_registration_003 is STARTED")
        self.driver.get(self.login_url)
        self.log.info(f"Opening browser and getting {self.login_url}")
        fake_username= Faker().user_name()
        fake_email= Faker().email()
        self.log.info(f"Entering fake username {fake_username} and mail data {fake_email}")
        password_data= "Credence_user_101@123"

        self.rp= Registration_Page_Class(self.driver)
        self.log.info(f"Entering fake username {fake_username}")
        self.rp.Enter_name(fake_username)
        self.log.info(f"Entering fake email {fake_email}")
        self.rp.Enter_Email(fake_email)
        self.log.info(f"Entering fake password")
        self.rp.Enter_Password(password_data)
        self.log.info(f"Entering fake password again")
        self.rp.Enter_Confirm_Password(password_data)
        self.log.info("Clicking on login button")
        self.rp.Click_Login_Register_Button()

        if self.rp.verify_menu_button_visibility()== "pass":
            self.log.info("User login passed and taking screenshot")
            self.driver.save_screenshot(f".\\Screenshots\\User registration SUCCESSFUL {fake_username}.png")
            self.log.info("Clicking on menu button")
            self.rp.Click_Menu_button()
            self.log.info("Clicking on logout button")
            self.rp.Click_Logout_Button()
        else:
            self.log.info("User login failed and taking screenshot")
            self.driver.save_screenshot(t".\\Screenshots\\User registration FAIL {fake_username}.png")
            assert False, "User Registration Fail"

        self.log.info(f"Testcase test_Credkart_registration_003 is completed")