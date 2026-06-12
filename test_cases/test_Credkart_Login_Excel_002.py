import pytest

from page_objects.Login_page import Login_Page_Class
from utilities.Logger import log_generator_class
from utilities.Readproperties import ReadConfigClass
from utilities.XLUtils import Excel_methods


@pytest.mark.usefixtures("browser_setup")
class Test_User_profile:
    driver=None
    email= ReadConfigClass.get_data_for_email()
    password= ReadConfigClass.get_data_for_password()
    login_url= ReadConfigClass.get_data_for_login_url()
    registration_url= ReadConfigClass.get_data_for_registration_url()
    log= log_generator_class.log_gen_method()
    excel_path= ".\\Test_Data\\Credkart_Test_Data.xlsx"
    sheet_name= "login_data"

    @pytest.mark.smoke
    @pytest.mark.flaky(reruns=1, rerun_delay=1)
    # @pytest.mark.dependency(name="test_verify_credkart_url_001")
    @pytest.mark.order(1)
    def test_login_excel_ddt_004(self):

        self.log.info("Testcase test_login_excel_ddt_004 started")
        self.lp= Login_Page_Class(self.driver)
        self.log.info("Reading data from excel")
        self.rows= Excel_methods.get_count_rows(self.excel_path,self.sheet_name)
        self.log.info(f"Number of total rows {self.rows}")

        result_list=[]
        for i in range(2, self.rows+1):
            self.driver.get(self.login_url)
            self.log.info(f"Opening browser and getting {self.login_url}")
            self.email= Excel_methods.read_data_from_excel(self.excel_path,self.sheet_name,i,2)
            self.password= Excel_methods.read_data_from_excel(self.excel_path,self.sheet_name,i,3)
            self.expected_result= Excel_methods.read_data_from_excel(self.excel_path,self.sheet_name,i,4)
            self.log.info(f"Entering email {self.email}")
            self.lp.Enter_Email(self.email)
            self.log.info("Entering password")
            self.lp.Enter_Password(self.password)
            self.log.info("Clicking on login button")
            self.lp.Click_Login_Register_Button()
            self.log.info("Checking login status")

            if self.lp.verify_menu_button_visibility()== "pass":
                self.log.info("User login passed and taking screenshot")
                self.driver.save_screenshot(f".\\Screenshots\\User login SUCCESSFUL {self.email}.png")
                self.log.info("Clicking on menu button")
                self.lp.Click_Menu_button()
                self.log.info("Clicking on logout button")
                self.lp.Click_Logout_Button()
                actual_result= "login_pass"
                Excel_methods.write_data_from_excel(self.excel_path,self.sheet_name,i,5, actual_result)
            else:
                self.log.info(f"User login fail and taking screenshot")
                self.driver.save_screenshot(f".\\Screenshots\\User Login Fail_{self.email}.png")
                actual_result = "login_fail"
                Excel_methods.write_data_from_excel(self.excel_path, self.sheet_name, i, 5, actual_result)

            if self.expected_result == actual_result:
                Test_status = "Pass"
                Excel_methods.write_data_from_excel(self.excel_path, self.sheet_name, i, 6, Test_status)
            else :
                Test_status = "Fail"
                Excel_methods.write_data_from_excel(self.excel_path, self.sheet_name, i, 6, Test_status)

                result_list.append(Test_status)

        if "Fail" not in result_list:
            self.log.info("All testcases are PASS")
        else:
            self.log.info("Some testcases are FAILED")
            assert False

        self.log.info(f"Testcase test_Credkart_login_excel_ddt_004 is completed")