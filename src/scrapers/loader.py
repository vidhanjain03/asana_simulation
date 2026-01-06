from src.utils.constants import REAL_COMPANY_NAMES, TEAMS_LIST, PROJECT_TEMPLATES

class DataLoader:
    
    @staticmethod
    def fetch_company_names():
        return REAL_COMPANY_NAMES

    @staticmethod
    def fetch_department_structure():
        return TEAMS_LIST

    @staticmethod
    def fetch_project_templates():
        return PROJECT_TEMPLATES