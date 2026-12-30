#!/usr/bin/env python3
"""
Test script for Cookie Jar CTF Challenge
Validates all functionality before deployment
"""

import requests
import sys
from itsdangerous import URLSafeTimedSerializer


class Colors:
    """ANSI color codes"""
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'


def test_print(message, status='info'):
    """Print colored test messages"""
    if status == 'pass':
        print(f"{Colors.GREEN}✓{Colors.RESET} {message}")
    elif status == 'fail':
        print(f"{Colors.RED}✗{Colors.RESET} {message}")
    elif status == 'info':
        print(f"{Colors.BLUE}ℹ{Colors.RESET} {message}")
    elif status == 'warn':
        print(f"{Colors.YELLOW}⚠{Colors.RESET} {message}")
    else:
        print(message)


def test_connection(base_url):
    """Test basic connectivity"""
    test_print("Testing basic connectivity...", 'info')
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            test_print(f"Connected to {base_url}", 'pass')
            return True
        else:
            test_print(f"Unexpected status code: {response.status_code}", 'fail')
            return False
    except Exception as e:
        test_print(f"Connection failed: {e}", 'fail')
        return False


def test_pages(base_url):
    """Test all public pages"""
    test_print("\nTesting all pages...", 'info')
    
    pages = {
        '/': 'Home page',
        '/menu': 'Menu page',
        '/jar': 'Cookie jar (should be 403)',
        '/robots.txt': 'Robots.txt',
        '/bakers_note.txt': 'Baker\'s note',
        '/nonexistent': '404 page'
    }
    
    all_passed = True
    
    for path, description in pages.items():
        try:
            url = f"{base_url.rstrip('/')}{path}"
            response = requests.get(url, timeout=5)
            
            if path == '/jar':
                if response.status_code == 403:
                    test_print(f"{description}: Correctly returns 403", 'pass')
                else:
                    test_print(f"{description}: Expected 403, got {response.status_code}", 'fail')
                    all_passed = False
            elif path == '/nonexistent':
                if response.status_code == 404:
                    test_print(f"{description}: Correctly returns 404", 'pass')
                else:
                    test_print(f"{description}: Expected 404, got {response.status_code}", 'fail')
                    all_passed = False
            else:
                if response.status_code == 200:
                    test_print(f"{description}: OK", 'pass')
                else:
                    test_print(f"{description}: Unexpected status {response.status_code}", 'fail')
                    all_passed = False
        except Exception as e:
            test_print(f"{description}: Failed - {e}", 'fail')
            all_passed = False
    
    return all_passed


def test_session_cookie(base_url):
    """Test session cookie creation"""
    test_print("\nTesting session cookie...", 'info')
    
    try:
        session = requests.Session()
        response = session.get(base_url)
        
        if 'bakery_session' in session.cookies:
            test_print("Session cookie created", 'pass')
            
            # Try to decode it
            cookie = session.cookies['bakery_session']
            serializer = URLSafeTimedSerializer(
                'snickerdoodle1987',
                salt='cookie-session'
            )
            
            try:
                data = serializer.loads(cookie)
                if data.get('role') == 'customer':
                    test_print(f"Session contains correct role: {data['role']}", 'pass')
                    return True
                else:
                    test_print(f"Unexpected role in session: {data.get('role')}", 'fail')
                    return False
            except Exception as e:
                test_print(f"Could not decode session: {e}", 'fail')
                return False
        else:
            test_print("No session cookie created", 'fail')
            return False
    except Exception as e:
        test_print(f"Session test failed: {e}", 'fail')
        return False


def test_hints(base_url):
    """Test hint content"""
    test_print("\nTesting hints and clues...", 'info')
    
    all_passed = True
    
    # Test robots.txt
    try:
        response = requests.get(f"{base_url.rstrip('/')}/robots.txt")
        if 'bakers_note.txt' in response.text:
            test_print("robots.txt contains hint to baker's note", 'pass')
        else:
            test_print("robots.txt missing baker's note reference", 'fail')
            all_passed = False
    except Exception as e:
        test_print(f"Could not check robots.txt: {e}", 'fail')
        all_passed = False
    
    # Test baker's note
    try:
        response = requests.get(f"{base_url.rstrip('/')}/bakers_note.txt")
        if 'snickerdoodle1987' in response.text.lower():
            test_print("Baker's note contains the secret key", 'pass')
        else:
            test_print("Baker's note missing secret key", 'fail')
            all_passed = False
    except Exception as e:
        test_print(f"Could not check baker's note: {e}", 'fail')
        all_passed = False
    
    # Test menu for signature cookie
    try:
        response = requests.get(f"{base_url.rstrip('/')}/menu")
        if 'Snickerdoodle' in response.text and 'signature' in response.text.lower():
            test_print("Menu correctly marks Snickerdoodle as signature", 'pass')
        else:
            test_print("Menu doesn't properly highlight signature cookie", 'warn')
    except Exception as e:
        test_print(f"Could not check menu: {e}", 'fail')
        all_passed = False
    
    return all_passed


def test_exploit(base_url):
    """Test the exploit chain"""
    test_print("\nTesting exploit...", 'info')
    
    try:
        # Forge head_baker cookie
        serializer = URLSafeTimedSerializer(
            'snickerdoodle1987',
            salt='cookie-session'
        )
        forged_cookie = serializer.dumps({'role': 'head_baker'})
        test_print("Forged head_baker session cookie", 'pass')
        
        # Access /jar with forged cookie
        response = requests.get(
            f"{base_url.rstrip('/')}/jar",
            cookies={'bakery_session': forged_cookie}
        )
        
        if response.status_code == 200:
            test_print("Successfully accessed /jar with forged cookie", 'pass')
            
            # Check for flag
            if 'COOKIES{' in response.text:
                test_print("Flag is present in response", 'pass')
                return True
            else:
                test_print("Flag not found in response", 'fail')
                return False
        else:
            test_print(f"Failed to access /jar: status {response.status_code}", 'fail')
            return False
    except Exception as e:
        test_print(f"Exploit test failed: {e}", 'fail')
        return False


def test_security(base_url):
    """Test security measures"""
    test_print("\nTesting security measures...", 'info')
    
    all_passed = True
    
    # Check that flag doesn't appear in public pages
    public_pages = ['/', '/menu', '/robots.txt', '/bakers_note.txt']
    
    for page in public_pages:
        try:
            response = requests.get(f"{base_url.rstrip('/')}{page}")
            if 'COOKIES{' in response.text:
                test_print(f"⚠️  WARNING: Flag leaked in {page}", 'fail')
                all_passed = False
        except:
            pass
    
    if all_passed:
        test_print("No flag leakage in public pages", 'pass')
    
    # Check that secret key doesn't appear in JS/CSS
    try:
        response = requests.get(f"{base_url.rstrip('/')}/static/main.js")
        if 'snickerdoodle1987' in response.text.lower():
            test_print("⚠️  WARNING: Secret key in JavaScript", 'fail')
            all_passed = False
        else:
            test_print("Secret key not in JavaScript", 'pass')
    except:
        pass
    
    # Check session cookie flags
    try:
        session = requests.Session()
        session.get(base_url)
        cookie = session.cookies.get('bakery_session', domain='')
        
        # Note: httponly and samesite can't be checked via requests library
        test_print("Session cookie security flags should be checked manually", 'info')
    except:
        pass
    
    return all_passed


def test_ui(base_url):
    """Test UI elements"""
    test_print("\nTesting UI elements...", 'info')
    
    all_passed = True
    
    # Check for GSAP
    try:
        response = requests.get(base_url)
        if 'gsap' in response.text.lower():
            test_print("GSAP library is included", 'pass')
        else:
            test_print("GSAP library not found", 'warn')
    except:
        pass
    
    # Check for CSS
    try:
        response = requests.get(f"{base_url.rstrip('/')}/static/style.css")
        if response.status_code == 200 and len(response.text) > 1000:
            test_print("CSS file is accessible and substantial", 'pass')
        else:
            test_print("CSS file issue", 'fail')
            all_passed = False
    except Exception as e:
        test_print(f"Could not access CSS: {e}", 'fail')
        all_passed = False
    
    return all_passed


def main():
    """Run all tests"""
    if len(sys.argv) > 1:
        base_url = sys.argv[1]
    else:
        base_url = "http://localhost:5000"
    
    print("=" * 60)
    print("Cookie Jar CTF Challenge - Test Suite")
    print("=" * 60)
    print(f"Target: {base_url}\n")
    
    results = []
    
    # Run all test suites
    results.append(("Connection", test_connection(base_url)))
    results.append(("Pages", test_pages(base_url)))
    results.append(("Session Cookie", test_session_cookie(base_url)))
    results.append(("Hints", test_hints(base_url)))
    results.append(("Exploit", test_exploit(base_url)))
    results.append(("Security", test_security(base_url)))
    results.append(("UI", test_ui(base_url)))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = 'pass' if result else 'fail'
        test_print(f"{name}: {'PASS' if result else 'FAIL'}", status)
    
    print(f"\n{passed}/{total} test suites passed")
    
    if passed == total:
        test_print("\n🎉 All tests passed! Challenge is ready.", 'pass')
        return 0
    else:
        test_print(f"\n⚠️  {total - passed} test suite(s) failed.", 'fail')
        return 1


if __name__ == "__main__":
    sys.exit(main())
