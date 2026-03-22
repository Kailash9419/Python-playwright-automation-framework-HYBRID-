# Playwright Automation Framework
### UI + API Testing | Python | Sauce Demo + Reqres.in

---

## About
End-to-end test automation framework built with Playwright + Python covering:
- **UI Testing** — Sauce Demo e-commerce site
- **API Testing** — Reqres.in REST API

## Tech Stack
| Tool | Purpose |
|------|---------|
| Python 3.13 | Language |
| Playwright | Browser automation |
| pytest | Test runner |
| Allure | Test reporting |
| python-dotenv | Environment config |
| requests | API testing |

## Project Structure
```
playwright-framework/
├── tests/
│   ├── ui/
│   │   ├── test_login.py        # 6 login tests
│   │   ├── test_inventory.py    # 8 product tests
│   │   └── test_checkout.py     # 6 checkout tests
│   └── api/
│       ├── test_users_api.py    # 8 CRUD tests
│       └── test_auth_api.py     # 6 auth tests
├── pages/                       # Page Object Model
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── utils/
│   └── config.py
├── conftest.py
├── pytest.ini
└── requirements.txt
```

## Setup
```bash
# 1. Clone karo
git clone https://github.com/yourusername/playwright-framework
cd playwright-framework

# 2. Virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Dependencies install karo
pip install -r requirements.txt
playwright install chromium

# 4. Tests run karo
pytest tests/ui/        # UI tests
pytest tests/api/       # API tests
pytest                  # Sab tests

# 5. Allure report dekho
allure serve reports/allure-results
```

## Test Coverage
| Module | Tests | Severity |
|--------|-------|----------|
| Login | 6 | Critical + Normal |
| Products | 8 | Normal |
| Checkout | 6 | Critical + Normal |
| Users API | 8 | Critical + Normal |
| Auth API | 6 | Normal |
| **Total** | **34** | |

## Design Patterns
- **Page Object Model** — locators aur actions alag class mein
- **Fixtures** — shared login state, automatic cleanup
- **Allure Reporting** — steps, severity, screenshot on failure
- **Environment Variables** — credentials hardcoded nahi