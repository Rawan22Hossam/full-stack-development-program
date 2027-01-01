# RE: Dot Bookstore Lead Capture - Workflow Design Needed

**From:** Priya Patel — Product Manager for Discoverability

---

## Email Body

Hi team,

We have a bit of an urgent situation with the Dot Bookstore landing page. The marketing team is driving a lot of traffic there to promote our new book club waitlist, but they just realized the site is only displaying information—it isn't actually collecting any user email addresses.

Since the page was built as a purely static website, I know we can't just 'turn on' data collection. I need you to put together a clear concept summary for the marketing team explaining why our current static setup can't capture leads. We also need to present our options: should we just embed a simple Google Form, or is it worth designing a custom backend workflow to store this data?

Please review the attached project specification and put together a conceptual workflow document. We need to explain how a POST request will securely send the user's data from their browser to our server, and outline the exact steps for saving that data into a simple structured format like a CSV file.

Let me know if you need any clarification on the requirements. We need this blueprint finalized before we start writing any backend code.

Thanks,  
Priya

---

## Required Technologies

| Tool |
|------|
| Visual Studio Code (VS Code) |

---

## Functional Requirements

| Requirement | Description |
|-------------|-------------|
| FR1 | Write a concept summary document explaining the specific limitations of a purely static website when trying to support business workflows like lead capture. |
| FR2 | Include a section in the concept summary that explains the difference between HTTP GET and POST requests, specifying which one must be used for submitting form data and why. |
| FR3 | Provide a written evaluation comparing the use of a lightweight solution (e.g., Google Forms) versus a custom backend script for this specific book club waitlist project. |
| FR4 | Create a step-by-step workflow detailing how the proposed contact form captures data on the client side and sends it to the server. |
| FR5 | Define the server-side storage plan in the workflow, specifying how the captured data will be structured and saved (e.g., appended as a new row in a CSV file). |
| FR6 | Specify at least two basic client-side validation rules (e.g., requiring an '@' symbol in the email) within the workflow to ensure data quality before submission. |

---

## Non-Functional Requirements

- Structure the concept summary with clear, professional headings (e.g., 'Static Site Limitations', 'Solution Comparison', 'GET vs POST').
- Use beginner-friendly, real-world analogies (like a physical bookstore or a mail delivery system) to explain the client-server relationship.
- Ensure the workflow explicitly labels which actions happen on the 'client' (browser) and which happen on the 'server'.

---

## Expected Deliverables

- A **Concept Summary** (Markdown file) addressing static limitations, HTTP methods, and solution comparisons.
- A **Workflow Document** (Markdown file acting as a text-based annotated diagram) outlining the client-server data flow and CSV storage plan.

---

## Expected Submission Tree

```
dot_bookstore_planning/
├── concept_summary.md
└── lead_capture_workflow.md
```