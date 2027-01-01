# Making Dot More Useful: Turning a Static Site into a Dynamic One

Enhancing a static website with backend logic, forms, and data storage to create interactive, user-driven experiences.

## Why This Matters

Businesses quickly outgrow brochure-style sites; customers expect to search catalogs, send inquiries, and receive confirmations instantly. Knowing how to layer basic backend logic onto a static site unlocks contact management, inventory visibility, and order processing without a complete rewrite.

## Core Idea

A static site serves the same HTML to every visitor, but the moment you need user input—like a contact form—you must shift to a dynamic model where the browser sends a `POST` request containing data. A backend script written in Python, JavaScript, or even Google Apps Script intercepts that request, validates the fields, and saves the information to a persistent store such as a TXT file, CSV, spreadsheet, or database. The server then returns an updated page or confirmation, closing the feedback loop.

This simple **request → process → store → respond** pattern underpins everything from tiny feedback forms to full e-commerce systems.

## Key Terms

| Term | Definition |
|---|---|
| Static Website | A site that serves pre-built HTML/CSS/JS files without server-side processing. |
| Dynamic Website | A site whose pages are generated or modified on the server in response to user input or data changes. |
| GET Request | HTTP method used by the browser to retrieve data from the server. |
| POST Request | HTTP method used to send data from the client to the server for processing or storage. |
| Backend Script | Server-side code, such as Python, JavaScript, or Apps Script, that handles requests and business logic. |
| CSV (Comma-Separated Values) | A simple text format for tabular data where each row is a record and columns are separated by commas. |
| Validation | The process of checking user-supplied data against rules before accepting or storing it. |

## Process / Steps

1. **Add a Frontend Form** — Insert an HTML form or Google Form that asks for name, phone, and message, and points to a `POST` endpoint.
2. **Configure the Server Endpoint** — Create a route such as `/contact` that accepts `POST` requests in the chosen backend environment.
3. **Validate Incoming Data** — Check that required fields are present and correctly formatted before proceeding.
4. **Persist the Submission** — Store the cleaned data in a TXT file, CSV, spreadsheet, or database row so it can be reviewed later.
5. **Send a Response** — Return a success message or error feedback to the user, closing the interaction loop.

## Diagrams

### Form Submission Flow

```text
Browser
   |
   | 1. Submit form (POST)
   v
Backend Server
   |
   | 2. Validate data
   v
Data Storage
   |
   | 3. Save submission
   v
Backend Server
   |
   | 4. Success or error response
   v
Browser
```

## Code Demos

### Flask Endpoint Storing CSV

A minimal Python backend that appends each form submission to `contacts.csv` and redirects the user.

```python
from flask import Flask, request, redirect
import csv
import datetime

app = Flask(__name__)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name', '').strip()
    phone = request.form.get('phone', '').strip()
    message = request.form.get('message', '').strip()

    if not (name and phone and message):
        return 'All fields required', 400

    with open('contacts.csv', 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.datetime.now(datetime.timezone.utc),
            name,
            phone,
            message
        ])

    return redirect('/thank-you')

if __name__ == '__main__':
    app.run(debug=True)
```

#### How the API works

This Flask app listens for `POST /contact` requests:

1. **Extracts data** — Reads `name`, `phone`, and `message` from the form body using `request.form.get()`.
2. **Validates** — Returns a `400 Bad Request` if any field is missing or empty after trimming whitespace.
3. **Stores** — Appends the submission as a new row in `contacts.csv` with a UTC timestamp.
4. **Responds** — Redirects the browser to `/thank-you` (you'll need to define that route separately, otherwise it returns 404).

---

## Making API Requests

You can call this `/contact` endpoint from anywhere using any tool that sends HTTP `POST` requests.

### Using **Command Prompt (cmd)**

Windows includes `curl.exe` by default. Use `-d` for form fields:

```cmd
curl -X POST http://localhost:5000/contact ^
     -d "name=Jane Doe" ^
     -d "phone=555-1234" ^
     -d "message=Hello there"
```

Or URL-encode values manually with `--data`:

```cmd
curl -X POST http://localhost:5000/contact ^
     -d "name=Jane+Doe&phone=555-1234&message=Hello+there"
```

### Using **PowerShell**

PowerShell aliases `curl` to `Invoke-WebRequest`, which uses `-Body` instead of `-d`.

#### Native PowerShell (`Invoke-WebRequest`)

```powershell
Invoke-WebRequest -Uri 'http://localhost:5000/contact' -Method POST -Body @{
    name    = 'Jane Doe'
    phone   = '555-1234'
    message = 'Hello there'
} -UseBasicParsing | Select-Object -ExpandProperty StatusCode
```

#### Real `curl.exe` from PowerShell

```powershell
& "$env:SystemRoot\System32\curl.exe" -X POST http://localhost:5000/contact `
     -d "name=Jane Doe" `
     -d "phone=555-1234" `
     -d "message=Hello there"
```

#### Temporarily remove the alias to use real `curl`

```powershell
Remove-Item alias:curl
curl -X POST http://localhost:5000/contact `
     -d "name=Jane Doe" `
     -d "phone=555-1234" `
     -d "message=Hello there"
```

### Using **Python (any directory)**

First install the `requests` library once:

```powershell
py -m pip install requests --user
```

Then run this script (`test_api.py`) from anywhere:

```python
import requests

url = 'http://localhost:5000/contact'
data = {'name': 'Jane Doe', 'phone': '555-1234', 'message': 'Hello there'}

try:
    r = requests.post(url, data=data)
    print(f"Status: {r.status_code}")
    print(f"Location header: {r.headers.get('Location', 'no-location')}")
except requests.exceptions.ConnectionError:
    print("Connection refused — is the Flask server running?")
```

Run it:

```powershell
py test_api.py
```

---

**Tip:** Always start the Flask server before making requests:

```powershell
cd "c:\path\to\your\project"
py app.py
```

### Google Apps Script on Form Submit

Apps Script automatically triggers when a Google Form is submitted and appends the data to a linked sheet.

```javascript
function onFormSubmit(e) {
  const sheet = SpreadsheetApp
    .getActiveSpreadsheet()
    .getSheetByName('Responses');

  const row = [
    new Date(),
    e.namedValues.Name[0],
    e.namedValues.Phone[0],
    e.namedValues['Your Question'][0]
  ];

  sheet.appendRow(row);
}
```

## Real-World Application

### Local Bookstore Feedback Loop

A neighborhood bookstore embeds a contact form on `dot.bookstore.com`. Shoppers can suggest new titles or report stock issues; each submission is captured by a small Flask app that writes to a Google Sheet the owner reviews daily to adjust inventory.

## Quick Facts

- `POST` requests carry data in the request body, not the URL.
- CSV files can be opened by Excel, Google Sheets, and most databases.
- Google Forms plus Apps Script offers a no-server option for lightweight backends.
- Validation should occur both client-side and server-side for security.
- Dynamic logic can start small; a full CMS is not needed to add one form.

## Common Mistakes

| Mistake | Fix |
|---|---|
| Relying solely on client-side validation. | Repeat validation on the server to prevent malicious or malformed data. |
| Hard-coding form data into HTML pages. | Store user submissions in a persistent file or database so they are not lost on redeploy. |
| Exposing sensitive form endpoints without HTTPS. | Always serve `POST` endpoints over TLS to protect user data in transit. |
| Ignoring error handling on file writes. | Wrap storage operations in `try`/`except` blocks or equivalent and return meaningful errors. |

## Mini Recap

Moving Dot from static pages to dynamic interactions starts with a single `POST` form, a short backend script, and structured storage—unlocking possibilities for search, orders, and feedback.

## References

- MDN Web Docs – HTTP Methods
- Flask Documentation
- Google Apps Script Guide
- WHATWG HTML Form Submission
- RFC 4180 – Common Format and MIME Type for CSV
