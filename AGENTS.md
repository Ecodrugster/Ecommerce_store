# Project Guidelines: Ecommerce Store (Django)

## Stack
- **Framework**: Django 6.x
- **Python**: 3.12+
- **Database**: SQLite (dev)
- **Virtual Environment**: `./venv`

## Architecture & Apps
- `main`: Core catalog app
  - Models: `Category` (name, slug), `Product` (category, name, slug, image, description, price, available, created, updated)
  - Views: `ProductListView` (CBV for main & catalog), `product_detail`, `about`, `contacts`, `register`
  - Templates: `main/templates/main/`
- `order`: Cart and checkout app
  - Cart: session-based cart at `/orders/cart/` (`cart_detail`, `add_to_cart`, `update_cart`)
  - Order: checkout at `/orders/create/` (`create_order`), success at `order_created`
  - Templates: `order/templates/order/`
- `store`: Project configuration (`settings.py`, `urls.py`)

## Rules for AI Completions & Code Generation

### 1. Settings & Authentication
- Auth routes:
  - Login: `LOGIN_URL = 'login'` -> redirects to `/login/`
  - Login success: `LOGIN_REDIRECT_URL = 'main'` (or `'/'`)
  - Logout success: `LOGOUT_REDIRECT_URL = 'main'`
- Do NOT generate `/accounts/profile/` or views for it.

### 2. Views & Navigation
- Always use `return redirect('route_name')`, NEVER call `redirect(...)` without `return`.
- Always prefix template paths with their app subdirectory: e.g. `'main/login.html'`, `'main/register.html'`, `'order/create_order.html'`. NEVER use `'app/...'` or invalid paths.

### 3. URL Patterns
- Use `path('route/', view_func, name='route_name')`.
- All routes should end with a trailing slash `/`.

### 4. Code Autocompletion Safety
- When completing identifiers or settings in `settings.py`, complete only the value or the full line without appending duplicate variable names.
- Replace words cleanly without duplicating tokens.
