import json
import re
import urllib.request
import urllib.parse
from http.server import BaseHTTPRequestHandler

# Assumptions: Since Python standard library does not include a built-in web server equivalent to PHP's global $_POST/$_GET handling,
# this script assumes execution via a CLI argument or an environment where 'number' and 'amount' are provided.

def process_request(number, amount, user_agent="API Request"):
    if not number or not re.match(r'^01\d{9}$', number):
        return {"success": False, "message": "Invalid number. Must be 11 digits and start with 01."}

    amount = int(amount)
    if amount < 1 or amount > 20:
        return {"success": False, "message": "Amount must be between 1 and 20."}

    results = {
        'sent': 0,
        'failed': 0,
        'remaining': amount,
        'details': []
    }

    url = 'https://b08.abcd43.com/api/auth/registerNumber'
    
    for i in range(amount):
        try:
            data = {
                'countryCode': '+880',
                'mobileNumber': number[1:],
                'promoCode': '',
                'atag': '',
                'clickId': '',
                'userAgent': user_agent,
                'fbp': '',
                'fbc': '',
                'channel': 'WHATSAPP'
            }
            
            headers = {'Content-Type': 'application/json'}
            req = urllib.request.Request(url, data=json.dumps(data).encode('utf-8'), headers=headers, method='POST')
            
            with urllib.request.urlopen(req, timeout=10) as response:
                if response.status == 200:
                    results['sent'] += 1
                    results['details'].append({'attempt': i + 1, 'status': 'success'})
                else:
                    results['failed'] += 1
                    results['details'].append({'attempt': i + 1, 'status': 'failed'})
        except Exception as e:
            results['failed'] += 1
            results['details'].append({'attempt': i + 1, 'status': 'error', 'message': str(e)})
        
        results['remaining'] -= 1

    return {
        'success': True,
        'message': 'Processing completed',
        'results': results
    }

if __name__ == "__main__":
    # Example usage: Replace with actual input collection logic
    import sys
    test_number = "01700000000"
    test_amount = 5
    print(json.dumps(process_request(test_number, test_amount), indent=4))
