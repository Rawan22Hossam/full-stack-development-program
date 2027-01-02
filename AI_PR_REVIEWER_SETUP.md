# AI PR Reviewer Setup Guide

This guide helps you set up an automated AI code reviewer for your GitHub pull requests using free LLM options.

---

## Why Use AI for PR Reviews?

- Get instant feedback on your code
- Catch bugs and security issues early
- Learn best practices as you code
- Especially helpful when learning solo

---

## Recommended Free LLM Options

| LLM | Free Tier | Best For |
|-----|-----------|----------|
| **Google Gemini 1.5 Flash** | Generous free quota | Code review, general tasks |
| **OpenAI GPT-4o** | Some free credits | High-quality reviews |
| **Hugging Face Inference** | Free tier | Lightweight tasks |

**Note:** GitHub Copilot is for IDE autocomplete (real-time suggestions), NOT for PR reviews. It won't work here.

---

## Recommended: Google Gemini (Easiest Free Option)

Gemini 3.5 Flash Lite has a generous free tier and works well for code review.

### Step 1: Get Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy your key (starts with `AIza...`)

### Step 2: Add Secret to GitHub

1. Go to your GitHub repo → **Settings** → **Secrets and variables** → **Actions**
2. Click **"New repository secret"**
3. Add:
   - **Name:** `MODEL_API_KEY`
   - **Value:** Your Gemini API key
4. Click **Add secret**

### Step 3: Configure the Workflow

I've created `.github/workflows/ai-review.yml` in your repo. Replace the placeholder API call with the Gemini version below.

---

## Updated Workflow with Gemini

Copy this to `.github/workflows/ai-review.yml`:

```yaml
name: AI PR Reviewer (Gemini)

on:
  pull_request:
    types: [opened, synchronize, reopened]
    branches:
      - main

permissions:
  contents: read
  pull-requests: write

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repo
        uses: actions/checkout@v4
        with:
          fetch-depth: 0

      - name: Get PR diff
        run: |
          git diff origin/${{ github.base_ref }}...HEAD > pr.diff

      - name: Review with Gemini
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          MODEL_API_KEY: ${{ secrets.MODEL_API_KEY }}
          PR_NUMBER: ${{ github.event.pull_request.number }}
          REPO: ${{ github.repository }}
          PR_TITLE: ${{ github.event.pull_request.title }}
          PR_BODY: ${{ github.event.pull_request.body }}
        run: |
          # Prepare the prompt
          cat << 'EOF' > review_request.json
          {
            "contents": [
              {
                "parts": [
                  {"text": "You are a helpful senior developer reviewing pull requests. Provide concise, constructive feedback.\n\nReview this PR:\n\nTitle: ${{ env.PR_TITLE }}\nDescription: ${{ env.PR_BODY }}\n\nCode changes:\n$(cat pr.diff)\n\nProvide your review in this format:\n\n## Summary\n[Brief overview of changes]\n\n## What Looks Good\n- [Point 1]\n- [Point 2]\n\n## Suggestions for Improvement\n- [Point 1 with code example if needed]\n- [Point 2]\n\n## Potential Issues\n- [Any bugs, security concerns, or errors]\n\n## Learning Notes (if applicable)\n- [Tips to help the developer learn]"}
                ]
              }
            ]
          }
          EOF

          # Call Gemini API
          curl -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=${{ secrets.MODEL_API_KEY }}" \
            -H "Content-Type: application/json" \
            -d @review_request.json > gemini_response.json

          # Extract the review text
          cat gemini_response.json | python3 -c "
import json, sys
data = json.load(sys.stdin)
text = data['candidates'][0]['content']['parts'][0]['text']
# Save for next step
with open('review_comment.md', 'w') as f:
    f.write(text)
print('Review generated successfully')
"

      - name: Post review comment
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          PR_NUMBER: ${{ github.event.pull_request.number }}
          REPO: ${{ github.repository }}
        run: |
          gh pr comment "$PR_NUMBER" --repo "$REPO" --body-file review_comment.md
```

---

## Your Development Workflow

```
1. Create feature branch
   └─ git checkout -b my-feature

2. Make changes and commit
   └─ git add . && git commit -m "Add new feature"

3. Push to GitHub
   └─ git push origin my-feature

4. Open PR on GitHub
   └─ GitHub triggers AI Reviewer workflow

5. AI reviews your code and comments on PR
   └─ Review within 1-2 minutes

6. Address feedback, push more commits
   └─ AI reviews updates automatically

7. Merge when ready
```

---

## Tips for Effective AI Reviews

### Write Good PR Descriptions

The AI reviews better when it knows context:

```markdown
## What This PR Does
- Adds user authentication
- Creates dashboard page

## Testing
- Tested locally with pytest
- All tests pass

## Screenshots (if UI changes)
[Screenshots here]
```

### Review Types of Feedback

| Type | Example |
|------|---------|
| **Bugs** | "This line might cause a null reference" |
| **Style** | "Consider using const instead of let" |
| **Security** | "Avoid storing passwords in plain text" |
| **Learning** | "Here's a better approach using array.filter()" |

---

## Alternative: Using OpenAI (If You Have Credits)

```yaml
- name: Call OpenAI API
  run: |
    cat << 'EOF' > review_request.json
    {
      "model": "gpt-4o",
      "messages": [
        {"role": "system", "content": "You are a helpful code reviewer."},
        {"role": "user", "content": "Review this PR:\n\n$(cat pr.diff)"}
      ],
      "temperature": 0.3
    }
    EOF

    curl -X POST https://api.openai.com/v1/chat/completions \
      -H "Authorization: Bearer ${{ secrets.MODEL_API_KEY }}" \
      -H "Content-Type: application/json" \
      -d @review_request.json > openai_response.json
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| No comments on PR | Check Actions tab for errors |
| API quota exceeded | Wait or use Gemini (more generous free tier) |
| PR not triggering | Ensure PR is to `main` branch |
| Empty review | PR might have no code changes |

**Check workflow runs:**
```
GitHub Repo → Actions → AI PR Reviewer → View runs
```

---

## Summary Checklist

- [ ] Get free API key (Google Gemini recommended)
- [ ] Add `MODEL_API_KEY` secret to GitHub
- [ ] Commit the workflow file
- [ ] Open a PR to test
- [ ] Review AI feedback and learn!

---

## Additional Learning Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Writing Good PR Descriptions](https://www.pullrequest.com/blog/writing-a-great-pull-request-description/)

---

*Setup completed! Happy reviewing!*