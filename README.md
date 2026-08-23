# Velmot Drive 🚗💨

A comprehensive, feature-rich automotive web platform built with Django for discovering, comparing, buying, and selling new and pre-owned vehicles.

---

## 🔗 Quick Links

- **GitHub Repository**: [https://github.com/DiscoveringRohit/Velmot-Drive](https://github.com/DiscoveringRohit/Velmot-Drive)
- **Issue Tracker**: [https://github.com/DiscoveringRohit/Velmot-Drive/issues](https://github.com/DiscoveringRohit/Velmot-Drive/issues)

---

## ✨ Features

- 🚘 **Vehicle Showroom & Listings**: Browse new and used cars with rich filtering (fuel type, transmission, seating, price range, and city location).
- ⚖️ **Side-by-Side Car Comparison**: Compare multiple vehicles on price, mileage, engine specs, and features.
- 🛠️ **Car Registration & Valuation**: Sell or list your vehicle with instant estimation and image uploads.
- 📰 **Automotive News & Reviews**: Stay updated with the latest car launches, EV trends, and automotive insights.
- 📩 **Contact & Inquiry Management**: Customer message submission with automated status tracking (Pending / In Progress / Resolved).
- 🔐 **User Authentication**: Secure user registration, login, and profile sessions.
- 📊 **Dashboards**:
  - **Employee / Dealer Dashboard**: Manage inventory, leads, and client messages.
  - **Admin Dashboard**: Full CRUD management and analytics.

---

## 🛠️ Tech Stack

- **Backend**: Python 3, [Django](https://www.djangoproject.com/)
- **Database**: SQLite (Default / Local)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap
- **Authentication**: Django Auth System

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- `pip` package manager
- `git`

### Installation & Local Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/DiscoveringRohit/Velmot-Drive.git
   cd Velmot-Drive
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install django
   ```

4. **Apply database migrations:**
   ```bash
   cd myproject
   python manage.py migrate
   ```

5. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

6. Open your browser and navigate to `http://127.0.0.1:8000/`.

---

## 📂 Project Structure

```text
Velmot-Drive/
├── README.md
├── .gitignore
└── myproject/
    ├── manage.py
    ├── db.sqlite3
    ├── media/               # Uploaded car images and assets
    ├── myapp/               # Core application logic
    │   ├── models.py        # CarListing, ClientMessage, etc.
    │   ├── views.py         # Views and request handlers
    │   ├── urls.py          # App URL routing
    │   ├── admin.py         # Admin site configurations
    │   ├── tests.py         # Automated test suite
    │   └── templates/       # HTML templates (home, compare, used-cars, etc.)
    └── myproject/           # Project settings and root URLs
```

---

## 🧪 Running Tests

To run the automated test suite:

```bash
cd myproject
python manage.py test
```

---

## 👤 Author

- **Rohit Kumar** - [@DiscoveringRohit](https://github.com/DiscoveringRohit)
