import requests
import sys
from datetime import datetime

class SimpleAPITester:
    def __init__(self, base_url="https://lactee-upgrade.preview.emergentagent.com"):
        self.base_url = base_url
        self.tests_run = 0
        self.tests_passed = 0

    def run_test(self, name, method, endpoint, expected_status, data=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        headers = {'Content-Type': 'application/json'}

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers, timeout=10)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    print(f"Response: {response_data}")
                    return True, response_data
                except:
                    print(f"Response (non-JSON): {response.text}")
                    return True, response.text
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"Response: {response.text}")
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_root_endpoint(self):
        """Test the root API endpoint"""
        success, response = self.run_test(
            "Root API Endpoint",
            "GET",
            "api/",
            200
        )
        
        if success and isinstance(response, dict) and response.get('message') == 'Hello World':
            print("✅ Root endpoint returns correct message")
            return True
        elif success:
            print(f"❌ Root endpoint returned unexpected response: {response}")
            return False
        else:
            return False

    def test_status_endpoints(self):
        """Test status check endpoints"""
        # Test POST status
        test_data = {"client_name": "test_client"}
        success, response = self.run_test(
            "Create Status Check",
            "POST",
            "api/status",
            200,
            data=test_data
        )
        
        if not success:
            return False
            
        # Test GET status
        success, response = self.run_test(
            "Get Status Checks",
            "GET",
            "api/status",
            200
        )
        
        if success and isinstance(response, list):
            print("✅ Status endpoints working correctly")
            return True
        else:
            print("❌ Status GET endpoint failed")
            return False

    def test_informations_endpoint(self):
        """Test informations endpoint"""
        success, response = self.run_test(
            "Informations Endpoint",
            "GET",
            "api/informations",
            200
        )
        
        if success and isinstance(response, dict) and 'years' in response:
            years = response['years']
            if isinstance(years, list) and len(years) > 0:
                print(f"✅ Informations endpoint returned {len(years)} years")
                # Check for expected years
                year_values = [year.get('year') for year in years]
                expected_years = ['2024-2025', '2022-2023', '2021-2022', '2020-2021', '2019-2020']
                for expected_year in expected_years:
                    if expected_year in year_values:
                        print(f"✅ Found expected year: {expected_year}")
                    else:
                        print(f"❌ Missing expected year: {expected_year}")
                return True
            else:
                print("❌ Informations endpoint returned invalid years data")
                return False
        else:
            print("❌ Informations endpoint failed or returned invalid data")
            return False

    def test_articles_endpoint(self):
        """Test articles endpoint"""
        success, response = self.run_test(
            "Articles Endpoint",
            "GET",
            "api/articles",
            200
        )
        
        if success and isinstance(response, dict) and 'years' in response:
            years = response['years']
            if isinstance(years, list):
                print(f"✅ Articles endpoint returned {len(years)} years")
                return True
            else:
                print("❌ Articles endpoint returned invalid years data")
                return False
        else:
            print("❌ Articles endpoint failed or returned invalid data")
            return False

def main():
    # Setup
    tester = SimpleAPITester()
    
    print("🚀 Starting Backend API Tests")
    print("=" * 50)

    # Test all endpoints
    root_success = tester.test_root_endpoint()
    status_success = tester.test_status_endpoints()
    informations_success = tester.test_informations_endpoint()
    articles_success = tester.test_articles_endpoint()

    # Print results
    print("\n" + "=" * 50)
    print(f"📊 Tests Summary:")
    print(f"Tests run: {tester.tests_run}")
    print(f"Tests passed: {tester.tests_passed}")
    print(f"Success rate: {(tester.tests_passed/tester.tests_run)*100:.1f}%")
    
    all_success = root_success and status_success and informations_success and articles_success
    
    if all_success:
        print("✅ All Backend APIs are working correctly!")
        return 0
    else:
        print("❌ Some Backend APIs have issues!")
        return 1

if __name__ == "__main__":
    sys.exit(main())