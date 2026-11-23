# GitHub Copilot Instructions for Ecommerce_store

## Project Overview
- Modern Django eCommerce store using Django 6+ and Python 3.12+.
- Apps in workspace:
  - `main`: Product catalog, views (`ProductListView`, `product_detail`, `about`, `contacts`, `register`). Templates in `main/templates/main/`.
  - `order`: Cart and checkout (`cart_detail`, `add_to_cart`, `update_cart`, `create_order`). Templates in `order/templates/order/`.
  - `store`: Project configuration (`settings.py`, `urls.py`, `wsgi.py`).

## Coding Guidelines for AI Completions

### 1. Django Views & Redirects
- Always return HTTP responses or redirects: use `return redirect('route_name')`, NEVER call `redirect(...)` without `return`.
- Use `render(request, 'app_name/template_name.html', context)`. Always prefix template paths with their app subdirectory (e.g. `'main/login.html'`, `'main/register.html'`), NEVER invent fake app names or paths like `'app/...'` or `'app?...'`.
- Authentication uses Django's built-in auth views (`LoginView`, `LogoutView`) with templates located in `main/templates/main/`.
- `LOGIN_REDIRECT_URL = 'main'` and `LOGOUT_REDIRECT_URL = 'main'` are configured in settings. Do NOT generate unnecessary `/accounts/profile/` views unless explicitly requested.

### 2. URL Routing
- Always use modern `path('route/', view, name='route_name')`. Never use deprecated `url()` regex patterns.
- Trailing slashes should be included on routes (e.g., `path('login/', ...)`).

### 3. Models & ORM
- Main models: `Category` (name, slug), `Product` (category, name, slug, image, description, price, available, created, updated).
- Order models: `Order`, `OrderItem`.
- Use `objects.filter(available=True)` and standard Django QuerySet methods.

### 4. Templates
- All templates extend `"main/base.html"`.
- Use semantic HTML and the CSS classes defined in `main/static/main/style.css` (`.button`, `.button-small`, `.auth-card`, `.form`, `.product-card`, etc.).
