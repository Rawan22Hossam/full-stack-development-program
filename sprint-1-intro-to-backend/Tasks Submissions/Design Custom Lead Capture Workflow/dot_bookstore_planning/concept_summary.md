# Concept Summary & Workflow Plan: Dot Bookstore Lead Capture

**Project:** Dot Bookstore - Book Club Waitlist
**Team:** Discoverability Team, LitSphere
**Prepared For:** Priya (Product Manager), Marketing Director
**Prepared By:** Rawan Hossam, Junior Backend Developer
**Date:** 1/1/2027

---

## 1. Limitations of Current Static Site

Our Dot Bookstore website is currently built as a **purely static site**, meaning it consists only of static files that appear directly to users' browsers without the ablity to enter any data .A static site has no way to:

- **Receive data from visitors** — The browser can only display content; it cannot send information back to the server for processing or storage.
- **Process form submissions** — When a user fills out a form on a static page, there's no server to receive that data, validate it, or save it anywhere.
- **Store user information** — Static files exist on a web server but cannot create or modify to this data or files, or other storage systems.

Think of it like a physical bookstore display window: customers can see the books (static content), but they have no way to hand you their contact information to join a waitlist because there's no counter, no staff member, and no filing system to receive and store their details.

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
| **Data visibility** | Visible in URL | Hidden from user |
| **Data length limit** | ~2000 characters | No practical limit |
| **Idempotency** | Same request = same result | Can change server state |
| **Use case** | Retrieving data | Submitting data |

POST is the only appropriate method for securely capturing user data like email addresses and storing them on our server.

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

Our lead capture flow follows these four stages:

1. **Client (Browser)** — User fills form, client-side code validates input, then submits a POST request.
2. **Network** — The HTTP POST request travels from browser to server over the network.
3. **Server (Backend)** — backend server receives the request, validates data again, and appends it to the CSV file.
4. **Storage (CSV)** — Lead data is permanently stored in leads.csv for future marketing use.

*See lead_capture_workflow.md for detailed visual diagrams of this flow.*