import json
import os
import requests
from dotenv import load_dotenv
from failure_dao import FailureDAO

load_dotenv(override=True)

# Environment variables
ORDINO_API_KEY = os.getenv('ORDINO_API_KEY')
ORDINO_BASE_URL = os.getenv('ORDINO_BASE_URL', 'https://dev-portal.ordino.ai/api/v1')
ORDINO_PROJECT_ENDPOINT = os.getenv('ORDINO_PROJECT_ENDPOINT', 'public/project')
ORDINO_FAILED_TESTS_ENDPOINT = os.getenv('ORDINO_FAILED_TESTS_ENDPOINT', 'public/test-report/failed-test-cases')

def get_project_id():
    url = f"{ORDINO_BASE_URL}/{ORDINO_PROJECT_ENDPOINT}"
    headers = {"Ordino-Key": ORDINO_API_KEY}
    
    if not ORDINO_API_KEY:
        return None
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        if isinstance(data, list) and len(data) > 0:
            return data[0].get('id')
        elif isinstance(data, dict):
            return data.get('id')
        else:
            return None
    except:
        return None

def get_failed_test_cases(project_id):
    if not project_id:
        return None
        
    url = f"{ORDINO_BASE_URL}/{ORDINO_FAILED_TESTS_ENDPOINT}/{project_id}"
    headers = {"Ordino-Key": ORDINO_API_KEY}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except:
        return None

def analyze_failure_by_index(extra_info_index=0):
    """Public method to get failed test object by index - can be called from other files"""
    dao = FailureDAO()
    
    project_id = get_project_id()
    failed_tests_json = get_failed_test_cases(project_id)
    
    # Filter out unwanted attributes
    if failed_tests_json and isinstance(failed_tests_json, dict):
        test_case = {k: v for k, v in failed_tests_json.items() if k not in ['isSuccess', 'message']}
    else:
        test_case = failed_tests_json
    
    # Save test case using DAO
    dao.save_failure_case(test_case)
    
    # Return single object from extraInfo array at specified index
    return dao.get_extra_info_by_index(0, extra_info_index)




