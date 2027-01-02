# Lead Capture Workflow Diagram

**Project:** Dot Bookstore - Book Club Waitlist  
**Date:** 1/1/2027  
**Purpose:** Visual representation of the lead capture data flow

---

## Overview Diagram

```
┌─────────────┐                      ┌─────────────┐                      ┌─────────────┐
│   CLIENT    │                      │   NETWORK   │                      │   SERVER    │
│  (Browser)  │                      │  (Request)  │                      │  (Backend)  │
└──────┬──────┘                      └──────┬──────┘                      └──────┬──────┘
       │                                    │                                    │
       │  1. User fills form                │                                    │
       │     (Name + Email)                 │                                    │
       │                                    │                                    │
       ├───────────────────────────────────►│                                    │
       │                                    │                                    │
       │  2. Send POST request              │                                    │
       │     /api/waitlist                  │                                    │
       │                                    │                                    │
       │                                    ├───────────────────────────────────►
       │                                    │                                    │
       │                                    │  3. Receive & validate request     │
       │                                    │                                    │
       │                                    │                                    ├─────────────►
       │                                    │                                    │   STORAGE
       │                                    │                                    │   (CSV File)
       │                                    │                                    │
       │  4. Success response ◄─────────────┼────────────────────────────────────┤
       │     (200 OK or redirect)           │                                    │
       │                                    │                                    │
       ▼                                    ▼                                    ▼
```

---

## Step-by-Step Flow

### Step 1: Client (Browser) - User Action

```
┌─────────────────────────────────────────────────────────┐
│                     USER ACTION                         │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ┌───────────────┐                                     │
│   │ Landing Page  │                                     │
│   │  (dot.store)  │                                     │
│   └───────┬───────┘                                     │
│           │                                             │
│           ▼                                             │
│   ┌─────────────────────────────┐                       │
│   │     Lead Capture Form       │                       │
│   │  ┌───────────────────────┐  │                       │
│   │  │ Name: ______________  │  │                       │
│   │  │ Email: _____________  │  │                       │
│   │  │ [ Join Waitlist ]     │  │                       │
│   │  └───────────────────────┘  │                       │
│   └─────────────────────────────┘                       │
│           │                                             │
│           ▼                                             │
│   ┌─────────────────────────────────────────────────┐   │
│   │           Client-Side Validation                 │   │
│   │   • Email format check (@ symbol)                │   │
│   │   • Required field check (not empty)             │   │
│   │   • Duplicate check (optional)                   │   │
│   └─────────────────────────────────────────────────┘   │
│           │                                             │
│           │  IF VALID:                                 │
│           ▼                                             │
│   ┌─────────────────────────────────────────────────┐   │
│   │         Submit POST Request                      │   │
│   │   POST /api/waitlist                             │   │
│   │   Content-Type: application/x-www-form-urlencoded│   │
│   │   Body: email=user@example.com&name=John         │   │
│   │   (Sent over HTTPS for security)                 │   │
│   └─────────────────────────────────────────────────┘   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

### Step 2: Network (HTTP Request)

```
┌─────────────────────────────────────────────────────────┐
│                  NETWORK TRANSMISSION                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ════════════════════════════════════════════════════  │
│   ║                  INTERNET                          ║
│   ║                                                   ║
│   ║    Browser ───────HTTPS POST──────────► Server     ║
│   ║    (Client)         /api/waitlist      (Flask)    ║
│   ║                      (encrypted)                    ║
│   ║                                                   ║
│   ════════════════════════════════════════════════════  │
│                                                         │
│   Request Details:                                       │
│   ─────────────────────────────────────────────────     │
│   POST /api/waitlist HTTP/1.1                           │
│   Host: dotbookstore.local                              │
│   Content-Type: application/x-www-form-urlencoded       │
│   (Data encrypted in transit via HTTPS)                 │
│                                                         │
│   Request Body (decrypted):                              │
│   ─────────────────────────────────────────────────     │
│   email=jane%40example.com&name=Jane+Doe                 │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

### Step 3: Server (Backend Processing)

```
┌─────────────────────────────────────────────────────────┐
│                  SERVER PROCESSING                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   ┌─────────────────────────────────────────────────┐   │
│   │           Flask Application                      │   │
│   │   @app.route('/api/waitlist', methods=['POST']) │   │
│   └────────────────────┬────────────────────────────┘   │
│                        │                                 │
│                        ▼                                 │
│   ┌─────────────────────────────────────────────────┐   │
│   │         1. Parse Request Body                    │   │
│   │         Extract: email, name                     │   │
│   └────────────────────┬────────────────────────────┘   │
│                        │                                 │
│                        ▼                                 │
│   ┌─────────────────────────────────────────────────┐   │
│   │         2. Server-Side Validation               │   │
│   │         • Email format valid?                   │   │
│   │         • Name not empty?                       │   │
│   │         • Email not duplicate?                  │   │
│   └────────────────────┬────────────────────────────┘   │
│                        │                                 │
│           ┌────────────┴────────────┐                    │
│           │                         │                    │
│           ▼                         ▼                    │
│   ┌──────────────┐         ┌──────────────┐             │
│   │  VALID       │         │  INVALID     │             │
│   │              │         │              │             │
│   │ Proceed to   │         │ Return 400   │             │
│   │ Step 3       │         │ with error   │             │
│   └──────┬───────┘         └──────────────┘             │
│          │                                             │
│          ▼                                             │
│   ┌─────────────────────────────────────────────────┐   │
│   │         3. Prepare Data Row                     │   │
│   │                                                 │   │
│   │   timestamp: 2025-01-15T14:30:00Z (UTC)        │   │
│   │   email:      jane@example.com                  │   │
│   │   name:       Jane Doe                          │   │
│   │   source:     bookstore-landing                 │   │
│   │   status:     pending                           │   │
│   │                                                 │   │
│   └────────────────────┬────────────────────────────┘   │
│                        │                                 │
│                        ▼                                 │
│   ┌─────────────────────────────────────────────────┐   │
│   │         4. Append to CSV File                   │   │
│   │                                                 │   │
│   │   File: leads.csv                               │   │
│   │   If file is new: write header first            │   │
│   │   Open in append mode, write row, close file    │   │
│   │                                                 │   │
│   └────────────────────┬────────────────────────────┘   │
│                        │                                 │
│                        ▼                                 │
│   ┌─────────────────────────────────────────────────┐   │
│   │         5. Return Response                      │   │
│   │                                                 │   │
│   │   HTTP/1.1 200 OK                               │   │
│   │   Content-Type: application/json                │   │
│   │   {"status": "success", "message": "Joined!"}   │   │
│   │                                                 │   │
│   └─────────────────────────────────────────────────┘   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

### Step 4: Storage (CSV File)

```
┌─────────────────────────────────────────────────────────┐
│                  CSV STORAGE                            │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   File: leads.csv                                       │
│   Location: /data/leads.csv (or same directory)         │
│                                                         │
│   The server writes the header row when creating        │
│   a new file. Each new lead appends one row.            │
│                                                         │
│   Contents of leads.csv:                                │
│   ─────────────────────────────────────────────────     │
│   ```csv                                                │
│   timestamp,email_address,full_name,source,status       │
│   2025-01-15T10:30:00Z,jane@example.com,Jane Doe,bookstore-landing,pending  │
│   2025-01-15T11:45:22Z,bob@reader.org,Bob Smith,bookstore-landing,confirmed │
│   2025-01-15T14:02:18Z,alice@books.net,Alice Wong,bookstore-landing,pending │
│   ```                                                   │
│                                                         │
│   Column Definitions:                                    │
│   ─────────────────────────────────────────────────     │
│   • timestamp - When lead was captured (UTC, ISO 8601)  │
│   • email_address - User's email address                │
│   • full_name - User's full name                        │
│   • source - Origin of lead (bookstore-landing)         │
│   • status - Lead status (pending/confirmed)            │
│                                                         │
│   Access Methods:                                        │
│   ─────────────────────────────────────────────────     │
│   • Open directly in Excel or Google Sheets             │
│   • Parse with Python (csv module)                      │
│   • Import into database for advanced analysis          │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## Client vs Server Responsibilities

```
┌────────────────────────────────────────────────────────────────┐
│                     CLIENT (Browser)                           │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ✓ Display form to user                                       │
│  ✓ Accept user input (name, email)                            │
│  ✓ Validate email format (@ symbol)                           │
│  ✓ Check required fields (not empty)                          │
│  ✓ Provide instant feedback on errors                         │
│  ✓ Send data over HTTPS to protect during transmission        │
│  ✗ Never store sensitive data in plain text                   │
│  ✗ Never directly write to server files                       │
│                                                                │
└────────────────────────────────────────────────────────────────┘
                              │
                              │  HTTPS POST Request
                              ▼
┌────────────────────────────────────────────────────────────────┐
│                     SERVER (Backend)                           │
├────────────────────────────────────────────────────────────────┤
│                                                                │
│  ✓ Receive HTTPS POST request                                 │
│  ✓ Validate data again (defense in depth)                     │
│  ✓ Check for duplicates                                       │
│  ✓ Generate timestamp                                         │
│  ✓ Write to leads.csv file                                    │
│  ✓ Return appropriate HTTP response                           │
│  ✓ Log errors for debugging                                   │
│                                                                │
└────────────────────────────────────────────────────────────────┘
```

---

## Data Flow Summary

```
User visits page
       │
       ▼
User fills form
       │
       ▼
Client validates (JS) ──Error──► Show error message
       │ Valid
       ▼
Browser sends HTTPS POST request
       │
       ▼
Server receives request
       │
       ▼
Server validates again
       │ Invalid
       ▼
Server writes new row to leads.csv
       │
       ▼
Server returns success response
       │
       ▼
User sees confirmation message
```

---

## What the Visitor Sees

| State | Visitor Experience |
|-------|-------------------|
| **Before submission** | Form fields are editable, button is enabled |
| **On submit** | Brief loading indicator (optional) |
| **On success** | "Thank you! You've been added to the waitlist" |
| **On error** | Clear error message (e.g., "Please enter a valid email") |

---

## Error Handling

| Error Type | Where | Response | User Message |
|------------|-------|----------|--------------|
| Missing name | Client | Inline error | "Please enter your name" |
| Invalid email | Client | Inline error | "Please enter a valid email" |
| Missing field | Server | 400 Bad Request | "All fields are required" |
| Invalid email format | Server | 400 Bad Request | "Invalid email format" |
| Duplicate email | Server | 400 Bad Request | "This email is already on the waitlist" |
| Server error | Server | 500 Internal Error | "Something went wrong. Please try again." |
| CSV write fail | Server | 500 Internal Error | "Could not save. Please try again later." |

---

## Why HTTPS Matters

Without HTTPS, data in POST requests can be intercepted. With HTTPS:
- All data is encrypted in transit
- The browser verifies the server's identity
- Users can trust that their email is protected

The form must be served over HTTPS for the data to be protected during transmission.

---

*End of Workflow Document*