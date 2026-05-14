from typing import Any, Dict, List, Sequence
import requests
import os
import json
import xml.etree.ElementTree as ET
from src.unicode_cleanup import Ucode

"""
To do :
For a test suite find all test case under
For each test case ID get the every test step
Build json like structure which be
    test suite id: integer
    Test suite title: string
    Test suite description: string
    Test suite requirement list: [string, ...]
    Test case : [{
        ado id: integer,
        test title: string,
        test step: [{
            step: integer,
            step description: string
            requirment: string
            expected result: string
            tm and oe: string
            },
            { second test step...}
        {second test case [{test step...}]
       }]


"""



class AzureDevOpFetcher():

    def __init__(self, organization: str, project: str, pat: str) -> None:
        """
        Initialize the AzureDevOpsClient.

        Args:
            organization (str): The name of the Azure DevOps organization.
            project (str): The name of the Azure DevOps project.
            pat (str): Personal Access Token for authentication.
        """
        self.organization = organization
        self.project = project
        self.base_url = f"https://dev.azure.com/{organization}"
        self.session = requests.Session()
        self.session.auth = ("", pat)
        self.session.headers.update({"Content-Type": "application/json"})

    def get_test_cases(self, test_suite_id: int, test_plan_id: int) -> List[int]:
        print("get_test_case")
        test_cases = []
        url = (f"{self.base_url}/"
               f"{self.project}"
               f"/_apis/testplan/Plans/"
               f"{test_plan_id}/Suites/"
               f"{test_suite_id}/"
               f"TestCase?api-version=7.1")
        response = self.session.get(url)
        for test_case in response.json()["value"]:
            test_cases.append(test_case["workItem"]["id"])
        return test_cases

    def get_test_case_details(self, test_case: int, test_suite_id: int, test_plan_id: int):
        print(f"get test case details {test_case}")
        url = (f"{self.base_url}/"
               f"{self.project}"
               f"/_apis/testplan/Plans/"
               f"{test_plan_id}/"
               f"Suites/"
               f"{test_suite_id}/"
               f"TestCase/"
               f"{test_case}"
               f"?api-version=7.0")

        response = self.session.get(url)
        print(response.status_code)
        # print(response.text)
        # print(response.json()["value"][0]["workItem"]["workItemFields"][0]['Microsoft.VSTS.TCM.Steps'])
        test_step = self.test_step_parser(response.json()["value"][0]["workItem"]["workItemFields"][0]['Microsoft.VSTS.TCM.Steps'])
        # print(json.dumps(test_step, indent=4))
        return test_step


    def test_step_parser(self, step_xml):
        root = ET.fromstring(step_xml)
        results = {"Steps": []}

        for step in root.findall("step"):
            step_id = str(int(step.attrib.get("id"))-1)
            strings = step.findall("parameterizedString")
            action_block = Ucode.clean_text(strings[0].text) if len(strings) > 0 else ""
            expected_block = Ucode.clean_text(strings[1].text) if len(strings) > 1 else ""

            #
            # Parse Action + Requirement
            #
            action = action_block
            requirements = ""

            if "Requirement(s):" in action_block:
                parts = action_block.split("Requirement(s):", 1)
                action = parts[0].strip()
                requirements = parts[1].strip()

            #
            # Parse Expected Result + Test Method
            #
            expected_results = expected_block
            test_method = ""

            if "Test Method/Objective Evidence:" in expected_block:
                parts = expected_block.split(
                    "Test Method/Objective Evidence:",
                    1
                )

                expected_results = parts[0].strip()
                test_method = parts[1].strip()

            #
            # Build JSON object
            #
            results["Steps"].append({
                "id": step_id,
                "Action": action,
                "Requirements": requirements,
                "Expected Results": expected_results,
                "Test Method/Objective Evidence": test_method
            })
        return results
