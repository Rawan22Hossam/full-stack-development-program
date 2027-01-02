import json
import sys

try:
    with open('response.json', 'r') as f:
        data = json.load(f)
    
    if 'error' in data:
        print('## AI Review (API Error)')
        print(json.dumps(data, indent=2))
    else:
        text = data['candidates'][0]['content']['parts'][0]['text']
        print(text)
except Exception as e:
    print('## AI Review Failed')
    print(f'Error: {str(e)}')
    print('Check workflow logs for details.')
