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

def main():
    # Setup
    tester = SimpleAPITester()
    
    print("🚀 Starting Backend API Tests")
    print("=" * 50)

    # Test root endpoint
    root_success = tester.test_root_endpoint()

    # Print results
    print("\n" + "=" * 50)
    print(f"📊 Tests Summary:")
    print(f"Tests run: {tester.tests_run}")
    print(f"Tests passed: {tester.tests_passed}")
    print(f"Success rate: {(tester.tests_passed/tester.tests_run)*100:.1f}%")
    
    if root_success:
        print("✅ Backend API is working correctly!")
        return 0
    else:
        print("❌ Backend API has issues!")
        return 1

if __name__ == "__main__":
    sys.exit(main())