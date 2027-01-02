import json
import sys

# Read the diff
with open('pr.diff', 'r') as f:
    diff = f.read()[:3000]  # Truncate to 3000 chars

# Build proper JSON request
request = {
    "contents": [{
        "parts": [{
            "text": f"Review this code diff concisely. Focus on bugs, improvements, and best practices:\n\n{diff}"
        }]
    }]
}

# Write to file
with open('request.json', 'w') as f:
    json.dump(request, f)

print("Request built successfully")
