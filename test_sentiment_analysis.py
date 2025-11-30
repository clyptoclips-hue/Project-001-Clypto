"""
Unit tests for the sentiment analysis endpoint.
"""
import requests
import json
import sys
import io

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BASE_URL = "http://localhost:7860"

def print_header(text):
    """Prints a formatted header."""
    print("\n" + "=" * 80)
    print(f"  {text}")
    print("=" * 80)

def run_test(description, text, expected_label):
    """Runs a single sentiment test case."""
    try:
        response = requests.post(
            f"{BASE_URL}/sentiment-analysis",
            params={"text": text},
            timeout=10
        )
        if response.status_code == 200:
            data = response.json()
            label = data.get("label")
            passed = label == expected_label
            status = "✓ PASS" if passed else "✗ FAIL"
            print(f"{status} - {description}: Expected '{expected_label}', got '{label}'")
            if not passed:
                print(f"      Response: {data}")
            return passed
        else:
            print(f"✗ FAIL - {description}: Server returned status {response.status_code}")
            print(f"      Response: {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ FAIL - {description}: Request failed: {e}")
        return False

def main():
    """Main function to run all tests."""
    print_header("SENTIMENT ANALYSIS - UNIT TESTS")

    try:
        requests.get(f"{BASE_URL}/health", timeout=5)
    except requests.exceptions.RequestException as e:
        print(f"✗ ABORT - Server not running at {BASE_URL}. Please start it first.")
        print(f"  Error: {e}")
        sys.exit(1)

    print("\n[1/3] Basic Sentiment Tests")
    results = []
    results.append(run_test("Strongly Positive", "This is the best thing ever! Absolutely amazing and fantastic.", "positive"))
    results.append(run_test("Strongly Negative", "I hate this, it's terrible and a complete disaster.", "negative"))
    results.append(run_test("Clearly Neutral", "The report is due next Tuesday.", "neutral"))
    results.append(run_test("Slightly Positive", "I guess I like it, it's not too bad.", "positive"))
    results.append(run_test("Slightly Negative", "I'm not really a fan of this.", "negative"))
    results.append(run_test("Mixed Sentiment", "The beginning was great, but the ending was horrible.", "negative")) # VADER tends to weigh the last part more

    print("\n[2/3] Edge Case Tests")
    results.append(run_test("Empty String", "", "neutral"))
    results.append(run_test("Whitespace String", "   ", "neutral"))
    results.append(run_test("Non-English (Spanish)", "Me encanta este producto, es maravilloso.", "positive"))
    results.append(run_test("Non-English (Indonesian)", "Saya sangat suka dengan layanan ini, luar biasa!", "positive"))
    results.append(run_test("Text with only numbers", "12345 67890", "neutral"))
    results.append(run_test("Text with punctuation", "????? !!!!!", "neutral"))


    print("\n[3/3] Handling of invalid requests")
    try:
        # Test with no 'text' parameter
        response = requests.post(f"{BASE_URL}/sentiment-analysis", timeout=10)
        # FastAPI should return a 422 Unprocessable Entity
        passed = response.status_code == 422
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status} - Missing 'text' parameter: Expected status 422, got {response.status_code}")
        results.append(passed)
    except requests.exceptions.RequestException as e:
        print(f"✗ FAIL - Missing 'text' parameter test failed: {e}")
        results.append(False)


    print_header("TEST SUMMARY")
    total_tests = len(results)
    passed_tests = sum(results)
    failed_tests = total_tests - passed_tests

    print(f"Total tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {failed_tests}")

    if failed_tests == 0:
        print("\n✅ All sentiment analysis tests passed!")
    else:
        print("\n❌ Some sentiment analysis tests failed.")
        sys.exit(1)


if __name__ == "__main__":
    main()
