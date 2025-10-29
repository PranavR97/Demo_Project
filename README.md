# 🧾 Django Sales Insight Dashboard

A simple **Django + PostgreSQL** web application that demonstrates:

- ✅ CRUD operations via REST APIs  
- 🌍 Third-party API integration (Live USD→INR exchange rates)  
- 📊 Data visualization of sales using Chart.js  
- 🧩Backend (Django) connected to PostgreSQL (local DB)

---

## 🚀 Features

| Feature | Description |
|----------|-------------|
| **Products CRUD** | Create, Read, Update, Delete products via REST APIs |
| **Orders CRUD** | Link orders with products and track quantities |
| **Reports API** | Aggregates sales data per product |
| **Visualization Page** | Chart.js graph showing total sales |
| **Third-Party API Integration** | Fetches live USD→INR rates and saves to DB |
| **Admin Dashboard** | Manage data visually using Django Admin |

---

## 🏗️ Tech Stack

- **Backend:** Django (Python)
- **Database:** PostgreSQL 
- **Frontend:** HTML + Chart.js
- **API Integration:** [ExchangeRate.host](https://exchangerate.host)
- **Deployment:** Render / Localhost

---

## ⚙️ Installation & Setup

### Clone Repository
```bash
git clone https://github.com/<your-username>/django-sales-insight-dashboard.git
cd django-sales-insight-dashboard
```


### Clone the Repository
```bash
git clone https://github.com/<your-username>/django-sales-insight-dashboard.git
cd django-sales-insight-dashboard
```

### Create and Activate Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Update settings.py:
```bash
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'sales_db',
        'USER': 'postgres',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Migrate
```bash
python manage.py makemigrations
python manage.py migrate
```

### Create Superuser
```bash
python manage.py createsuperuser
```

### Run Server
```bash
python manage.py runserver
```

```bash
| Resource           | Method             | Endpoint               | Description                             |
| ------------------ | ------------------ | ---------------------- | --------------------------------------- |
| Products           | GET / POST         | `/api/products/`       | List or create new products             |
| Product            | GET / PUT / DELETE | `/api/products/<id>/`  | Retrieve, update, or delete a product   |
| Orders             | GET / POST         | `/api/orders/`         | List or create new orders               |
| Order              | GET / PUT / DELETE | `/api/orders/<id>/`    | Manage a specific order                 |
| Sales Report       | GET                | `/api/reports/sales/`  | Returns total sold quantity per product |
| Exchange Rates     | GET                | `/api/exchange-rates/` | Shows stored exchange rates             |
| Visualization Page | GET                | `/report/`             | Displays Chart.js sales chart           |
```