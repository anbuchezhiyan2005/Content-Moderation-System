# DAY 1: Building Content Moderation API
## Problem-First Learning Approach

**Timeline:** 6-8 hours focused work  
**Goal:** Get a working API endpoint that moderates text content

---

## Phase 1: Understanding Your Mission (30 minutes)

### Your Situation
You want to build a content moderation system. Before writing any code, you need to understand what you're building.

### Your Task
Open a text file called `notes.md` and answer these questions:

1. If you were manually moderating content, what steps would you take?
2. What information do you need from the user?
3. What information should you give back?
4. What happens in between receiving and responding?

Draw a simple flow diagram on paper:
```
User → [Your System] → Response
```

Fill in what happens at each stage.

---

## Phase 2: The Framework Decision (1 hour)

### Your Situation
You need to create an API that accepts HTTP requests. You know Python but have never built an API before.

### Action 1: Research
Search for: "how to create REST API in Python"

Read 2-3 articles/blog posts. You'll encounter terms like Flask, FastAPI, Django REST Framework.

### Action 2: Compare
Visit the official documentation homepage for each:
- Flask: https://flask.palletsprojects.com/
- FastAPI: https://fastapi.tiangolo.com/
- Django REST: https://www.django-rest-framework.org/

Spend 10 minutes on each homepage. Look at:
- The "quickstart" or "first steps" example
- How many lines of code for a basic endpoint?
- Do they mention performance/speed?
- How good is the documentation?

### Action 3: Decide
In `notes.md`, write your choice and justify it:
```
Framework Choice: [Your choice]
Reason: [Why you chose it]
Alternative considered: [What you almost chose]
```

*If you encounter confusion about: what APIs are, HTTP methods, or REST - research "REST API explained" and "HTTP methods GET POST PUT DELETE"*

---

## Phase 3: The Dependency Problem (45 minutes)

### Your Situation
You're ready to install your chosen framework. You've done `pip install` before.

### Action 4: Install Globally First
```bash
pip list
# Note how many packages you see

pip install [your-chosen-framework]

pip list
# See how many packages are there now
```

Notice that installing one package installed several others too.

### Action 5: The Future Problem
Imagine:
- This project needs FastAPI version 0.100
- In 3 months, you start a new project needing FastAPI version 0.115
- If you upgrade, the old project might break

Think: How do developers solve this problem?

*If you encounter confusion about: dependency conflicts, version management - research "python virtual environment why" and "pip install version conflict"*

### Action 6: Implement Solution
Once you understand WHY virtual environments exist:
1. Research "how to create python virtual environment"
2. Follow the official Python documentation
3. Create a venv for your project
4. Activate it
5. Verify with `pip list` (should be minimal packages)

### Action 7: Project Structure
Create your project folders:
```
content-moderation-system/
├── backend/
└── frontend/
```

Navigate to `backend/` and set up your venv there.

---

## Phase 4: Your First Endpoint (1.5 hours)

### Your Situation
You have a framework installed. Now you need to make it actually work.

### Action 8: Follow Official Tutorial
Go to your chosen framework's official documentation. Find the "Getting Started" or "First Steps" section.

**Type out the example yourself.** Do not copy-paste.

For FastAPI, it will look something like:
- Import the framework
- Create an app instance
- Define a function with a decorator
- Return some data

### Action 9: Run It
The docs will show you a command to run the server. Try it.

*If you encounter: "command not found" errors, missing dependencies, or import errors - research what additional packages your framework needs to run*

### Action 10: Test It
Open your browser and visit the URL shown in terminal (usually http://localhost:8000)

### Action 11: Experiment
Modify the example:
1. Change the return message
2. Add a new endpoint (like `/about`)
3. Try visiting `/docs` in your browser
4. Break something intentionally (remove a decorator, change indentation)
5. Read the error messages
6. Fix it

*If you encounter confusion about: decorators (@app.get), URL routing, or function signatures - research "python decorators explained" and "URL routing web framework"*

---

## Phase 5: Accepting Data (1 hour)

### Your Situation
Your endpoint works, but it only returns static data. You need to accept data from users.

### Action 12: Research Request Data
Search: "how to accept JSON data [your framework]"

You'll discover concepts like:
- Request body
- Data validation
- Type hints

### Action 13: Try Without Validation
Create a POST endpoint that accepts data:
```python
@app.post("/moderate")
def moderate_content(data):
    # Just return what was sent
    return {"received": data}
```

Test it with your browser. Can you send POST requests from browser address bar?

Think: How do developers test POST endpoints?

*If you encounter difficulty testing POST requests - research "how to test POST API endpoint", "curl command", "Postman alternative"*

### Action 14: Test Your Endpoint
Try sending data using the method you discovered.

Send these test cases:
1. Valid JSON: `{"content": "test"}`
2. Invalid JSON: `{"content": "test"` (missing closing brace)
3. Wrong structure: `{"wrong_field": "test"}`
4. Empty body: ``

Observe what happens in each case.

### Action 15: Add Validation
You probably noticed your endpoint accepts anything without validation.

Research: "[your framework] request validation"

You'll likely discover Pydantic models (if using FastAPI) or similar validation approaches.

Read about:
- What validation libraries do
- How to define data schemas
- Required vs optional fields

Implement validation for your endpoint.

*If you encounter confusion about: type hints, validation errors, or schema definition - research "Pydantic BaseModel", "Python type hints", "data validation"*

---

## Phase 6: The Moderation Logic (2 hours)

### Your Situation
Your API accepts text, but doesn't actually moderate it yet. You need AI to detect toxic content.

### Action 16: Research Solutions
Search: "content moderation API"
Search: "toxicity detection API free"

You'll find several options. Spend 15 minutes reading about:
- OpenAI Moderation API
- Perspective API (Google)
- AWS Rekognition
- Commercial services

### Action 17: Choose One
Pick the one that seems:
- Free or cheap for testing
- Well-documented
- Easy to get started

Write in `notes.md` why you chose it.

### Action 18: Get Access
Follow the provider's documentation to:
1. Create an account
2. Generate API credentials
3. Note any rate limits or quotas

### Action 19: The Secret Problem
You now have an API key. Your first instinct might be to put it directly in your code:
```python
api_key = "sk-abc123xyz..."
```

Before you do this, search: "should I put API keys in code"

Read 2-3 articles about what happens when people commit API keys to GitHub.

*If you encounter questions about: environment variables, .env files, security best practices - research "how to store API keys securely python"*

### Action 20: Install API Library
The service you chose likely has a Python library. Find it in their docs.

Install it: `pip install [library-name]`

### Action 21: First API Call
Following their documentation, make a simple test call to the moderation API.

Create a separate test file `test_api.py`:
- Load your API credentials securely
- Make a simple moderation request
- Print the response

Test with: "This is a normal message"

Then test with: "This is fucking terrible"

Observe the difference in responses.

### Action 22: Integrate Into Your Endpoint
Now modify your `/moderate` endpoint to:
1. Accept text from user
2. Call the moderation API
3. Return the results

Test it end-to-end.

*If you encounter: authentication errors, rate limiting, timeout issues - research the specific error messages and your chosen API's troubleshooting guide*

---

## Phase 7: Testing Systematically (1 hour)

### Your Situation
Your endpoint works for basic cases. But does it handle everything?

### Action 23: Create Test Cases
Create a file `test_cases.txt` with these categories:
1. Clean content (5 examples)
2. Profanity (5 examples)
3. Hate speech (5 examples)
4. Sexual content (3 examples)
5. Edge cases (empty string, very long text, special characters)

### Action 24: Manual Testing
Test each case by sending requests to your API.

Document in `notes.md`:
- What got flagged correctly?
- What was missed?
- Any false positives?

### Action 25: The Indian Context Problem
Add these test cases:
1. "Yaar, kal ka match dekha kya?" (normal Hinglish)
2. "Tu bahut bada chutiya hai" (Hinglish abuse)
3. "Bhenchod, kya kar raha hai" (Hinglish profanity)

Test them. What results do you get?

Think: Why might the API not catch these?

*If you want to understand why English-trained models miss Hinglish abuse - research "language model training data bias", "Hinglish NLP challenges"*

---

## Phase 8: Custom Rules (1.5 hours)

### Your Situation
The existing API misses Indian language abuse. You need custom logic.

### Action 26: Pattern Matching Research
Search: "python pattern matching text"
Search: "python regex tutorial"

Learn about:
- Regular expressions
- String matching
- Case-insensitive search

### Action 27: Build Basic Rules
Create a new file `custom_rules.py`

Implement a function that checks for common Hinglish abuse terms.

Start simple:
```python
def check_hinglish(text):
    # Your logic here
    pass
```

Test it with your Hinglish examples from Action 25.

### Action 28: Handle Variations
Users will try to bypass filters:
- "chutiya" vs "chutia" vs "ch*tiya"
- "bhenchod" vs "bhencho" vs "bc"

Think: How can your pattern matching handle variations?

*If you encounter difficulty with: regex patterns, word boundaries, special characters - research "regex word boundaries", "regex special characters escape", "regex case insensitive"*

### Action 29: Combine Both Systems
Modify your endpoint to:
1. Check with external API (English content)
2. Check with your custom rules (Hinglish)
3. Combine the results
4. Return comprehensive response

Think about: What if both systems flag content? What if only one does?

---

## Phase 9: Better Testing (45 minutes)

### Your Situation
You've been testing manually in browser or copying curl commands. There's a better way.

### Action 30: Explore Testing Options
Visit: http://localhost:8000/docs (if using FastAPI)

Or search: "how to test API endpoints easily"

Discover what tools are available:
- Built-in framework tools
- Postman
- curl
- Python requests library

### Action 31: Learn Curl Basics
Search: "curl tutorial"

Try these progressively:
```bash
# Simple GET
curl http://localhost:8000

# GET with verbose output
curl -v http://localhost:8000

# POST with data
curl -X POST http://localhost:8000/moderate \
  -H "Content-Type: application/json" \
  -d '{"content": "test"}'
```

Understand what each flag does:
- What is `-X`?
- What is `-H`?
- What is `-d`?

*If you encounter: curl command not found, syntax errors, or data formatting issues - research your operating system's curl documentation*

### Action 32: Automate Testing
Create `test_moderation.py`:
- Use Python's `requests` library
- Loop through your test cases
- Print results in readable format
- Track: total tests, passed, failed

Run it and observe the results.

---

## Phase 10: Documentation & Version Control (45 minutes)

### Your Situation
Your code works, but only on your machine. And if something breaks, you can't go back.

### Action 33: Requirements File
You've installed several packages. List them:
```bash
pip list
```

Search: "python requirements.txt"

Learn:
- What is requirements.txt?
- Why do projects need it?
- How to generate it?

Create your requirements.txt with proper version pinning.

*If you encounter questions about: version pinning, semantic versioning - research "pip freeze vs pip list", "semantic versioning explained"*

### Action 34: Git Setup
Search: "git basics tutorial"

If you've never used git:
- Spend 20 minutes on a git tutorial
- Understand: commit, add, status, log

Initialize git in your project:
```bash
git init
git status
```

### Action 35: The Security Problem
Before committing, think: What files should NOT be in version control?
- Your .env file with API keys?
- The venv folder?
- Python cache files?

Search: "python .gitignore template"

Create .gitignore file.

### Action 36: First Commit
```bash
git add .
git status  # Review what's being committed
git commit -m "Your message here"
```

Think about what makes a good commit message.

### Action 37: README
Create `README.md`

Include:
- What the project does
- How to set it up
- How to run it
- What endpoints exist
- Example requests/responses

Write it as if explaining to your future self in 6 months.

---

## Phase 11: Reflection (30 minutes)

### Your Tasks

In `notes.md`, answer:

1. **What did I build today?**
   - List all features working

2. **What problems did I encounter?**
   - What was hardest?
   - What took longest?
   - What surprised me?

3. **What did I learn?**
   - New concepts
   - New tools
   - New patterns

4. **What questions do I still have?**
   - What wasn't clear?
   - What do I want to understand better?

5. **What would I do differently?**
   - If starting over, what would you change?

6. **Interview Questions I Can Now Answer:**
   - List technical questions this project helps you answer
   - Example: "How do you structure a Python API?"

---

## Success Checklist

By end of Day 1, you should have:

- [ ] Working API with health check endpoint
- [ ] POST endpoint that accepts text for moderation
- [ ] Integration with external moderation API
- [ ] Custom Hinglish abuse detection
- [ ] Proper data validation
- [ ] Environment variables for secrets
- [ ] Git repository with meaningful commits
- [ ] Requirements.txt with dependencies
- [ ] README with setup instructions
- [ ] Test cases documented
- [ ] Notes on learnings and challenges

---

## What You Should Understand (Not Just Code)

✅ Why virtual environments exist
✅ Why API keys go in environment variables
✅ What problem each library solves
✅ How HTTP methods differ (GET vs POST)
✅ Why validation matters
✅ What regex patterns do
✅ How to test APIs
✅ Why version control matters
✅ What trade-offs exist in your design choices

---

## Common Stumbling Points

### "My server won't start"
- Check if venv is activated
- Check if all dependencies installed
- Read the error message carefully
- Search for the specific error

### "API call fails"
- Check API key is loaded correctly
- Check internet connection
- Check API service status
- Look at API rate limits

### "Tests don't work"
- Check server is running
- Check URL is correct
- Check JSON syntax
- Check Content-Type header

### "Git won't commit"
- Check .gitignore includes .env
- Check you're in right directory
- Check git is initialized
- Use `git status` to debug

---

## Resources to Explore When Stuck

**Only use these when you're genuinely stuck (tried for 20+ minutes):**

- Official documentation of your chosen framework
- Python official docs for language questions
- Stack Overflow for specific errors
- GitHub for example projects
- Real Python tutorials for concept explanations

**Rules:**
- Read documentation, don't just copy code
- Understand before implementing
- Type code yourself, never copy-paste
- Ask yourself "why" for every solution

---

## Tomorrow's Preview

Day 2 will tackle:
- Image moderation
- Database integration
- Storing moderation history
- More complex testing scenarios

But only after you've truly understood Day 1!

---

## Final Notes

**This is learning, not a race.**
- If something takes longer, that's fine
- Understanding > Speed
- Struggle = Learning
- Errors = Opportunities

**You're building real skills:**
- Not just "how to code"
- But "how to think like a developer"
- How to research
- How to debug
- How to make decisions

**Document everything:**
- Your decisions
- Your mistakes
- Your learnings
- Your questions

This becomes your portfolio of **thinking**, not just code.

---

**End of Day 1 Plan**

Good luck! Remember: Every expert was once a beginner who didn't give up.