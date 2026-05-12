import requests

def test_sql_injection(url):
    payload = "' OR '1'='1"
    test_url = url + "?id=" + payload
    try:
        res = requests.get(test_url, timeout=5)
        if payload in res.text:
            return "⚠️ Possible SQL Injection vulnerability"
        else:
            return "✅ No SQL Injection detected"
    except:
        return "❌ Error testing SQL Injection"

def test_xss(url):
    payload = "<script>alert(1)</script>"
    test_url = url + "?q=" + payload
    try:
        res = requests.get(test_url, timeout=5)
        if payload in res.text:
            return "⚠️ Possible XSS vulnerability"
        else:
            return "✅ No XSS detected"
    except:
        return "❌ Error testing XSS"

def main():
    url = input("Enter target URL (with http/https): ")

    print("\n--- Scanning ---")
    print(test_sql_injection(url))
    print(test_xss(url))

if __name__ == "__main__":
    main()