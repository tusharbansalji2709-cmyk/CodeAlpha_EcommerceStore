# ShopAlpha — E-Commerce Store
### CodeAlpha Internship — Task 1 (Full Stack Development)

A full-featured e-commerce web application built with **Django (Python)** and vanilla **HTML/CSS/JavaScript**.

---

## Features

- **Product listings** with category filtering and search
- **Product detail page** with related products
- **Shopping cart** (session-based, works without login)
- **User registration & login** (Django auth)
- **Checkout & order processing**
- **Order history** (My Orders page)
- **Admin panel** for managing products, categories, orders
- **Responsive design** (mobile-friendly)

---

## Tech Stack

| Layer    | Technology                     |
|----------|-------------------------------|
| Backend  | Python 3.10+, Django 4.2      |
| Frontend | HTML5, CSS3, Vanilla JS       |
| Database | SQLite (dev) / PostgreSQL (prod)|
| Auth     | Django built-in auth           |

---

## Setup Instructions

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_EcommerceStore
cd CodeAlpha_EcommerceStore
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Seed sample data (optional)
```bash
python seed_data.py
```

### 6. Create admin superuser
```bash
python manage.py createsuperuser
```

### 7. Start development server
```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000** to see the store.
Admin panel at **http://127.0.0.1:8000/admin/**

---

## Project Structure

```
ecommerce/
├── ecommerce/          # Django project config
│   ├── settings.py
│   └── urls.py
├── store/              # Main app
│   ├── models.py       # Product, Category, Order, OrderItem
│   ├── views.py        # All views
│   ├── urls.py         # URL routing
│   ├── admin.py
│   ├── templates/store/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── product_detail.html
│   │   ├── cart.html
│   │   ├── checkout.html
│   │   ├── order_confirmation.html
│   │   ├── my_orders.html
│   │   ├── login.html
│   │   └── register.html
│   └── static/store/
│       ├── css/style.css
│       └── js/main.js
├── seed_data.py        # Sample data script
├── manage.py
└── requirements.txt
```

---

## GitHub Repository Name
`CodeAlpha_EcommerceStore`
