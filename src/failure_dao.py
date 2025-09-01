class FailureDAO:
    def __init__(self):
        self.test_cases = []
    
    def save_failure_case(self, test_case):
        """Save a single test case object"""
        if test_case:
            self.test_cases.append(test_case)
            return True
        return False
    
    def get_extra_info_by_index(self, test_case_index, extra_info_index=0):
        """Get single object from extraInfo array at given indices"""
        if 0 <= test_case_index < len(self.test_cases):
            test_case = self.test_cases[test_case_index]
            if test_case and isinstance(test_case, dict) and 'extraInfo' in test_case:
                extra_info = test_case['extraInfo']
                if isinstance(extra_info, list) and 0 <= extra_info_index < len(extra_info):
                    return extra_info[extra_info_index]
        return None
