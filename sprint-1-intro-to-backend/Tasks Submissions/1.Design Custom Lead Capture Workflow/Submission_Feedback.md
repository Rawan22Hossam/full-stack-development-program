# Submission Feedback: Dot Bookstore Lead Capture Assignment

## Overall Assessment

**Grade:** Pass with Good Mark

Both deliverables are correctly located in the `dot_bookstore_planning/` folder and cover all functional requirements from the brief. The work demonstrates solid understanding of static vs. dynamic sites, HTTP methods, and the client-server model.

---

## Quality Feedback

### Strong Points
- Clear headings and tidy structure throughout both documents
- Text diagrams make the path from browser to storage easy to follow
- Error table clearly shows what the user sees in each failure case
- Practical comparison between Google Forms and custom backend (branding, data ownership, flexibility)

### Areas for Improvement

#### 1. POST Request Security Clarification Needed
**Issue:** POST does not hide or encrypt data by itself.

**Correction:** The form must be served over **HTTPS** so that data is protected while traveling from the browser to the server. The data is hidden from the URL bar, but without HTTPS, it can still be intercepted.

**Fix applied:** Updated Section 2 to clarify that HTTPS encrypts the request body in transit.

---

#### 2. Wording Errors in Section 1
**Issues to fix:**
- "without the ablity" → "without the ability"
- "A static site" missing space before it
- "static files cannot create or modify to this data" → unclear wording

**Correction:** A browser CAN send form data; the static host simply has no backend program to receive and process it.

**Fix applied:** Rewrote Section 1 with clearer explanations and removed the phrasing errors.

---

#### 3. Missing Explanations
**Issues:**
- "Flask" appears once without explanation
- Workflow does not describe what the visitor sees after a successful signup

**Fix applied:** Added a note explaining Flask is a Python web framework, and added a success state description in the workflow.

---

## Scope Feedback

### What Was Nailed
| Requirement | How It Was Met |
|-------------|----------------|
| Explain why static site cannot capture leads | concept_summary.md Section 1 with bookstore display window analogy |
| Compare GET vs POST with reasons | Section 2 table and justification for POST |
| Google Form vs Custom Backend comparison | Section 3 with pros, cons, and recommendation |
| Label Client, Network, Server, Storage steps | lead_capture_workflow.md with text diagrams |
| CSV storage plan | Appends rows with timestamp, email, name, source, status |
| Client-side validation rules | Section 5 with @ symbol check and required field check |
| Server-side validation | Described in Section 4 of concept_summary |

### Points Deducted (5 points each)

#### 1. Missing Beginner-Friendly Client-Server Analogy
**Issue:** The bookstore window analogy covers static sites but does not extend to the client-server relationship.

**Improvement needed:** Compare:
- Browser → Customer placing an order
- HTTP Request → A letter or order form sent to the shop
- Server → The shop counter/staff who receives and processes orders

**Fix applied:** Added this analogy to Section 1.

---

#### 2. Section 1 Does Not Reference the Supplied Page
**Issue:** The brief asks to describe the supplied page, which shows read-only Name and Email fields, a disabled button, and an inactive message.

**Fix applied:** Added a description of the `dot_bookstore_landing.html` page to Section 1, highlighting the disabled form elements.

---

#### 3. Inconsistent CSV Naming and Format
**Issues:**
- Files named CSV differently (leads.csv vs usersdata.csv)
- Sample shown as a table with bars instead of proper CSV format

**Improvement needed:**
- Use one consistent filename
- Show header and sample row as actual CSV in a code block
- Mention that the server writes the header when creating a new file

**Fix applied:** Standardized to `leads.csv` with proper code block format and header creation note.

---

## Summary of Fixes Applied

| File | Fix |
|------|-----|
| concept_summary.md | Clarified POST security (HTTPS), fixed wording errors, added Flask explanation, described the supplied landing page, added client-server analogy, standardized CSV format |
| lead_capture_workflow.md | Standardized CSV filename, added success state description, clarified HTTPS requirement |

---

## Files Delivered

```
dot_bookstore_planning/
├── concept_summary.md           (Fixed and improved)
├── lead_capture_workflow.md     (Fixed and improved)
├── README.md                    (Project instructions)
└── dot_bookstore_landing.html   (Reference page)
```

---

*Feedback prepared for LitSphere Discoverability Team*