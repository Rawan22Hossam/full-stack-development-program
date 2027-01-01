# Lead Capture Workflow Diagram

**Project:** Dot Bookstore - Book Club Waitlist  
**Date:** 1/1/2027 
**Purpose:** Visual representation of the lead capture data flow

---

## Overview Diagram

```text
[CLIENT] ──POST /api/waitlist──► [SERVER] ──append──► [CSV]
   ▲                                │
   └────────── 200 OK / JSON ───────┘
```

---

## Step-by-Step Flow

### Step 1: Client (Browser) - User Action
```
Landing Page (dot.store)
   └─► Form (Name, Email)
         └─► Client-Side Validation (required fields for both fields + @ check for email)
               └─► [Valid] POST /api/waitlist
```

---

### Step 2: Network (HTTP Request)
```
Browser ── Http POST /api/waitlist ──► Backend Server
  Body: email=jane@example.com&name=Jane
```

---

### Step 3: Server (Backend Processing)
```
POST /api/waitlist
   ├─► Parse (email, name)
   ├─► Validate (format, non-empty , duplicate)
   │     ├─► [Invalid] Return 400 + error
   │     └─► [Valid] Append to usersdata.csv
   └─► Return 200 OK {"status": "success"}
```

---

### Step 4: Storage (CSV File "usersdata.csv")
```
timestamp             | email            | name | source            | status
----------------------+------------------+------+-------------------+--------
2025-01-15T10:30:00Z  | jane@example.com | Jane | bookstore-landing | pending
```

---

## Client vs Server Responsibilities

```
CLIENT (Browser)                      SERVER (Flask)
• Render form & collect input         • Re-validate input & Duplicates
• Basic Client-Side validation & feedback      • Add UTC timestamp & write CSV
• No direct file access/plain storage • Return HTTP status & log errors
```

---

## Data Flow Summary

```
Fill Form ─► Client Validate ─► POST ─► Server Validate ─► Write CSV ─► 200 OK
                  │                           │
             [Invalid]                   [Invalid]
                  ▼                           ▼
             Inline Error                 400 Error
```

---

## Error Handling

| Error Type | Where | Response | User Message |
|------------|-------|----------|--------------|
| Missing name | Client | Client Side Error | "Please enter your name" |
| Invalid email | Client | Client Side Error | "Please enter a valid email" |
| Server error | Server | 500 | "Something went wrong. Please try again." |
| Duplicate email | Server | 400 | "This email is already on the waitlist." |
| CSV write fail | Server | 500 | "Could not save. Please try again later." |

---

*End of Workflow Document*