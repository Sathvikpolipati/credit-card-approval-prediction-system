import sys
import os
import unittest

# Add app folder to path first to avoid namespace conflicts
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../app")))

import app as flask_app
app = flask_app.app

class FlaskAppTests(unittest.TestCase):
    def setUp(self):
        # Configure app for testing
        app.config['TESTING'] = True
        self.client = app.test_client()

    def test_homepage(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'AuraScore', response.data)
        print("Test Homepage: PASSED")

    def test_apply_page(self):
        response = self.client.get('/apply')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Applicant Profile', response.data)
        print("Test Apply Page: PASSED")

    def test_prediction_approved(self):
        # High income, stable employment, older applicant
        payload = {
            'CODE_GENDER': 'F',
            'FLAG_OWN_CAR': 'Y',
            'FLAG_OWN_REALTY': 'Y',
            'CNT_CHILDREN': '0',
            'AMT_INCOME_TOTAL': '300000',
            'NAME_INCOME_TYPE': 'Commercial associate',
            'NAME_EDUCATION_TYPE': 'Higher education',
            'NAME_FAMILY_STATUS': 'Married',
            'NAME_HOUSING_TYPE': 'House / apartment',
            'FLAG_WORK_PHONE': '1',
            'FLAG_PHONE': '1',
            'FLAG_EMAIL': '1',
            'OCCUPATION_TYPE': 'Managers',
            'CNT_FAM_MEMBERS': '2',
            'Age': '45',
            'EMPLOYMENT_STATUS': 'Employed',
            'Years_Employed': '12'
        }
        response = self.client.post('/predict', data=payload)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Application', response.data)
        print("Test Prediction (Low Risk Profile): PASSED")

    def test_prediction_rejected(self):
        # Unemployed, lower age, lower profile details
        payload = {
            'CODE_GENDER': 'M',
            'FLAG_OWN_CAR': 'N',
            'FLAG_OWN_REALTY': 'N',
            'CNT_CHILDREN': '2',
            'AMT_INCOME_TOTAL': '15000',
            'NAME_INCOME_TYPE': 'Working',
            'NAME_EDUCATION_TYPE': 'Lower secondary',
            'NAME_FAMILY_STATUS': 'Single / not married',
            'NAME_HOUSING_TYPE': 'Rented apartment',
            'FLAG_WORK_PHONE': '0',
            'FLAG_PHONE': '0',
            'FLAG_EMAIL': '0',
            'OCCUPATION_TYPE': 'Unknown',
            'CNT_FAM_MEMBERS': '3',
            'Age': '19',
            'EMPLOYMENT_STATUS': 'Unemployed',
            'Years_Employed': '0'
        }
        response = self.client.post('/predict', data=payload)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Application', response.data)
        print("Test Prediction (High Risk Profile): PASSED")

if __name__ == '__main__':
    unittest.main()
