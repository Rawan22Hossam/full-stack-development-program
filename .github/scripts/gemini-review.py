#!/usr/bin/env python3
"""
AI PR Reviewer - Uses Google Gemini to review pull request diffs.
"""

import urllib.request
import json
import os


def main():
    # Read the diff
    with open('pr.diff', 'r') as f:
        diff_content = f.read()

    # Get PR info from environment
    pr_title = os.environ.get('PR_TITLE', '')
    pr_body = os.environ.get('PR_BODY', '')

    # Build the prompt
    prompt = f"""You are a helpful senior developer reviewing pull requests.

PR Title: {pr_title}
PR Description: {pr_body}

Code changes (git diff):
{diff_content}

Provide a concise review with these sections:
## Summary
Brief overview of changes.

## What Looks Good
- Point 1
- Point 2

## Suggestions
- Point 1
- Point 2

## Potential Issues
- Any bugs, security concerns, or errors

## Learning Notes
Tips for the developer.
"""

    # Call Gemini API
    api_key = os.environ.get('MODEL_API_KEY', '')
    url = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}'

    request_data = json.dumps({
        'contents': [{'parts': [{'text': prompt}]}]
    }).encode('utf-8')

    req = urllib.request.Request(
        url,
        data=request_data,
        headers={'Content-Type': 'application/json'}
    )

    with urllib.request.urlopen(req) as response:
        response_data = json.loads(response.read().decode('utf-8'))

    # Extract the review text
    review_text = response_data['candidates'][0]['content']['parts'][0]['text']

    # Write to file for GitHub Actions to use
    with open('review.md', 'w') as f:
        f.write(review_text)

    print('Review generated successfully!')


if __name__ == '__main__':
    main()