import json
import unittest
import os
from src.azure_request import AzureDevOpFetcher
import logging

PAT = os.environ.get("ADO_PAT")
ORGANIZATION = "STMN-Group"
PROJECT = "Data capturing Solutions ART"


class Test_auzure_request(unittest.TestCase):
    
    def setUp(self):
        self.adf = AzureDevOpFetcher(organization=ORGANIZATION,
                                project=PROJECT,
                                pat=PAT)

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s")



    def test_get_test_case_list(self):
        test_plan_id = 2935
        test_suite_id = 11701

        result = self.adf.get_test_cases(test_suite_id, test_plan_id)
        self.assertIsInstance(obj=result, cls=list)
        logging.info("PASS test result is a list")
        self.assertTrue(len(result) > 0)
        logging.info("PASS list is > 0")

    def test_get_testcase_details(self):
        test_case = 11704
        test_plan_id = 2935
        test_suite_id = 11701
        result = self.adf.get_test_case_details(test_case=test_case, test_plan_id=test_plan_id, test_suite_id=test_suite_id)
        self.assertIsInstance(obj=result, cls=dict)
        logging.info("PASS test result is a dict")
        self.assertTrue(len(result) > 0)
        logging.info("PASS list is > 0")
        # print(type(result))
        print(result)
        # print(json.dumps(result, indent=2))

