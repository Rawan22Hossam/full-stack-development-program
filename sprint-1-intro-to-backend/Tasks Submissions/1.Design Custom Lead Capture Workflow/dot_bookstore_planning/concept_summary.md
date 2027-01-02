# Concept Summary & Workflow Plan: Dot Bookstore Lead Capture

**Project:** Dot Bookstore - Book Club Waitlist
**Team:** Discoverability Team, LitSphere
**Prepared For:** Priya (Product Manager), Marketing Director
**Prepared By:** Rawan Hossam, Junior Backend Developer
**Date:** 1/1/2027

---

## 1. Limitations of Current Static Site

### The Supplied Landing Page

The provided `dot_bookstore_landing.html` page shows exactly the problem the marketing team faces. The page displays a visually complete form with:
- **Name input field** — Read-only (user cannot type in it)
- **Email input field** — Read-only (user cannot type in it)
- **"Sign Up" button** — Disabled (clicking does nothing)
- **Status message** — "Data collection is currently inactive"

The page is purely decorative. It looks like a form, but it cannot accept or store any user data.

### Why Static Sites Cannot Capture Leads

Our Dot Bookstore website is currently built as a **purely static site**, meaning it consists only of HTML, CSS, and JavaScript files that are served directly to users' browsers. A static site has no backend code to process data.

Think of it like this client-server analogy:

| Component | Analogy |
|-----------|---------|
| **Browser** | A customer in a bookstore |
| **HTTP Request** | A filled-out order form or letter |
| **Server** | The shop counter/staff |

The customer (browser) can fill out a form (enter data), but if there's no staff at the counter (no backend server), nobody receives the order. The browser CAN send form data — the problem is that a **static host has no program to receive and process it**.

Key limitations:
- **No data receiver** — A static host only serves files; it cannot receive or process incoming form data.
- **No form processing** — When a user fills out a form on a static page, there's no server-side code to validate, save, or act on that data.
- **No data storage** — Static files cannot write to databases, CSV files, or any persistent storage.

For a waitlist, we need a **backend server** (like Flask) running on the host to receive the data, validate it, and save it to a file.

---

## 2. GET vs POST Requests

### What is a GET Request?
A **GET request** is an HTTP method used to **retrieve** data from a server. When you type a URL into your browser, you're sending a GET request and GET requests should never be used to send sensitive or large amounts of data.

**Example:** `GET /books` It will get all the books in our bookstore .

### What is a POST Request?
A **POST request** is an HTTP method used to **send** data to the server for processing. The data is passed in the request body , making it more secure for sensitive information and allowing larger payloads.

**Example:** Submitting a signup form with name and email.

### Which One Should We Use?
For our lead capture form, we **must use POST**. Here's why:

| Factor | GET | POST |
|--------|-----|------|
| **Data location** | In the URL (visible in address bar) | In the request body (not in URL) |
| **Data length limit** | ~2000 characters | No practical limit |
| **Idempotency** | Same request = same result | Can change server state |
| **Use case** | Retrieving data | Submitting data |

**Important security note:** POST does not encrypt data by itself. To protect user data, the form must be served over **HTTPS**, which encrypts the entire request (including the body) during transmission. Without HTTPS, the data in a POST request could be intercepted.

POST is the appropriate method for submitting form data because:
1. Data is not exposed in the URL, reducing accidental sharing
2. No length restrictions for email addresses or long messages
3. Allows the server to create or modify data (like adding a new lead)

---

## 3. Google Forms vs Custom Backend

### Option A: Embedded Google Form

**Pros:**
- **Fast setup** — No coding required; create a form in Google Forms and embed the code.
- **No hosting needed** — Google handles the form infrastructure and data storage.
- **Free** — No server costs or maintenance.
- **Built-in validation** — Google Forms handles required fields and basic email validation.
- **Auto-sheets sync** — Responses automatically appear in a linked Google Sheet.

**Cons:**
- **Branding mismatch** — Form appearance is limited by Google's design; difficult to match Dot Bookstore branding.
- **Limited customization** — Cannot easily modify validation logic or add custom workflows.
- **Data control** — Data lives in Google's ecosystem; less control over security and compliance.
- **User experience** — Users may see "Powered by Google" and feel less confident about a professional storefront.

---

### Option B: Custom Backend Script

**Pros:**
- **Full control** — Complete customization of form design, validation rules, and user experience.
- **Branding consistency** — Form looks and feels like part of the Dot Bookstore website.
- **Data ownership** — All data stored on your own server or database; complete control and visibility.
- **Custom workflows** — Can trigger emails, add to marketing lists, or integrate with inventory systems.
- **Scalability** — Can be extended to support additional features (order tracking, wishlists, etc.).

**Cons:**
- **Development time** — Requires writing backend code, testing, and deployment.
- **Server costs** — Requires hosting infrastructure (even a simple Python server).
- **Maintenance** — Need to update, monitor, and secure the server code.
- **Validation responsibility** — Must implement all validation rules yourself.

---

### Evaluation & Recommendation

**Recommendation: Custom Backend Script**

The **custom backend approach is the better choice**. While Google Forms offers speed, the long-term benefits of a custom solution outweigh the quick setup:

1. **Brand credibility** — A seamless, embedded form maintains the professional image of Dot Bookstore.
2. **Data ownership** — Storing leads directly in our own CSV system keeps all data under our control.
3. **Flexibility** — We can easily add features like email confirmations or integration with other systems later.

Given that this is a book club waitlist (not a one-time campaign), the investment in a custom solution pays off through better user experience and operational control.

---

## 4. Proposed Lead Capture Workflow

### What is Flask?

**Flask** is a lightweight Python web framework — a set of tools that makes it easy to build web servers. With Flask, we can create a simple backend that:
- Listens for HTTP requests (like POST from our form)
- Processes the data (validates, formats)
- Saves it to a CSV file
- Returns a response to the browser

### What the Visitor Sees

- **Before submission:** The form fields are editable, and the button is enabled.
- **On submit:** A brief loading indicator (optional).
- **On success:** A "Thank you! You've been added to the waitlist" message.
- **On error:** A clear error message explaining what went wrong.

### Our Lead Capture Flow

Our lead capture flow follows these four stages:

1. **Client (Browser)** — User fills form, client-side code validates input, then submits a POST request.
2. **Network** — The HTTP POST request travels from browser to server over the network.
3. **Server (Backend)** — Flask receives the request, validates data again, and appends it to the CSV file.
4. **Storage (CSV)** — Lead data is permanently stored in `leads.csv` for future marketing use.

*See lead_capture_workflow.md for detailed visual diagrams of this flow.*