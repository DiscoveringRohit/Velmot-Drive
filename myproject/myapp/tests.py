from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import ClientMessage, clint_message


class ViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="testpassword123",
            first_name="Test",
            last_name="User"
        )

    def test_home_view(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home.html")

    def test_usedCar_view(self):
        response = self.client.get(reverse("usedCar"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "used-cars.html")

    def test_compare_view(self):
        response = self.client.get(reverse("compare"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "compare.html")

    def test_news_view(self):
        response = self.client.get(reverse("news"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "news.html")

    def test_more_view(self):
        response = self.client.get(reverse("more"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "more.html")

    def test_about_view(self):
        response = self.client.get(reverse("about"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "about.html")

    def test_contact_view_get(self):
        response = self.client.get(reverse("contact"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "contact.html")

    def test_contact_view_post(self):
        post_data = {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "phone": "9876543210",
            "message": "Interested in buying a car."
        }
        response = self.client.post(reverse("contact"), post_data)
        self.assertRedirects(response, "/")
        self.assertEqual(clint_message.objects.count(), 1)
        msg = clint_message.objects.first()
        self.assertEqual(msg.name, "Jane Doe")
        self.assertEqual(msg.email, "jane@example.com")
        self.assertEqual(str(msg), "Jane Doe (Pending) - jane@example.com")

    def test_login_view_get(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "login.html")

    def test_login_view_post_success(self):
        response = self.client.post(reverse("login"), {
            "username": "testuser",
            "password": "testpassword123"
        })
        self.assertRedirects(response, "/")

    def test_login_view_post_failure(self):
        response = self.client.post(reverse("login"), {
            "username": "testuser",
            "password": "wrongpassword"
        })
        self.assertEqual(response.status_code, 200)

    def test_register_view_get(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "register.html")

    def test_register_view_post_success(self):
        response = self.client.post(reverse("register"), {
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "password123",
            "confirm_password": "password123",
            "first_name": "New",
            "last_name": "User"
        })
        self.assertRedirects(response, reverse("login"))
        self.assertTrue(User.objects.filter(username="newuser").exists())
        new_u = User.objects.get(username="newuser")
        self.assertEqual(new_u.first_name, "New")
        self.assertEqual(new_u.last_name, "User")

    def test_register_view_post_password_mismatch(self):
        response = self.client.post(reverse("register"), {
            "username": "mismatchuser",
            "email": "mismatch@example.com",
            "password": "password123",
            "confirm_password": "differentpassword",
            "first_name": "Mismatch",
            "last_name": "User"
        })
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username="mismatchuser").exists())

    def test_register_view_post_existing_user(self):
        response = self.client.post(reverse("register"), {
            "username": "testuser",
            "email": "another@example.com",
            "password": "password123",
            "confirm_password": "password123",
            "first_name": "Duplicate",
            "last_name": "User"
        })
        self.assertEqual(response.status_code, 200)

    def test_logout_view(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("logout"))
        self.assertRedirects(response, "/")

    def test_employee_dashboard_access_denied_for_regular_user(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("employee_dashboard"))
        self.assertRedirects(response, reverse("login"))

    def test_employee_dashboard_access_granted_for_staff(self):
        staff_user = User.objects.create_user(username="staff1", password="password123", is_staff=True)
        self.client.force_login(staff_user)
        response = self.client.get(reverse("employee_dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "employee_dashboard.html")

    def test_admin_dashboard_access_denied_for_regular_and_staff(self):
        staff_user = User.objects.create_user(username="staff2", password="password123", is_staff=True)
        self.client.force_login(staff_user)
        response = self.client.get(reverse("admin_dashboard"))
        self.assertRedirects(response, "/")

    def test_admin_dashboard_access_granted_for_superuser(self):
        admin_user = User.objects.create_superuser(username="admin1", password="password123", email="admin@test.com")
        self.client.force_login(admin_user)
        response = self.client.get(reverse("admin_dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "admin_dashboard.html")

    def test_update_message_status(self):
        staff_user = User.objects.create_user(username="staff3", password="password123", is_staff=True)
        msg = ClientMessage.objects.create(name="Test", email="t@test.com", phone_number="123", message="Hi")
        self.client.force_login(staff_user)
        response = self.client.post(reverse("update_message_status", args=[msg.id]), {"status": "Resolved"})
        msg.refresh_from_db()
        self.assertEqual(msg.status, "Resolved")

    def test_delete_message(self):
        staff_user = User.objects.create_user(username="staff4", password="password123", is_staff=True)
        msg = ClientMessage.objects.create(name="Test", email="t@test.com", phone_number="123", message="Hi")
        self.client.force_login(staff_user)
        response = self.client.post(reverse("delete_message", args=[msg.id]))
        self.assertFalse(ClientMessage.objects.filter(id=msg.id).exists())

    def test_toggle_staff_status(self):
        admin_user = User.objects.create_user(username="admin2", email="admin2@test.com", password="password123", is_superuser=True, is_staff=True)
        target_user = User.objects.create_user(username="user_to_promote", email="p@test.com", password="password123")
        self.client.force_login(admin_user)

        response = self.client.post(reverse("toggle_staff_status", args=[target_user.id]), {})
        self.assertEqual(response.status_code, 302)
        target_user.refresh_from_db()
        self.assertTrue(target_user.is_staff)

    def test_create_employee_view(self):
        admin_user = User.objects.create_user(username="admin3", email="admin3@test.com", password="password123", is_superuser=True, is_staff=True)
        self.client.force_login(admin_user)

        post_data = {
            "username": "new_emp",
            "email": "emp@test.com",
            "password": "emppassword123",
            "first_name": "Emp",
            "last_name": "Loyee"
        }
        response = self.client.post(reverse("create_employee"), post_data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="new_emp").exists())
        created_emp = User.objects.get(username="new_emp")
        self.assertTrue(created_emp.is_staff)

    def test_add_car_view(self):
        staff_user = User.objects.create_user(username="staff_car", password="password123", is_staff=True)
        self.client.force_login(staff_user)

        # Test listing a new car
        new_car_data = {
            "condition": "New",
            "car_name": "Hyundai Creta 2026",
            "brand": "Hyundai",
            "fuel_type": "Petrol",
            "transmission": "Automatic",
            "seats": 5,
            "price": 1250000,
            "price_range_location": "Delhi: ₹12L-15L | Mumbai: ₹12.5L-15.5L",
            "location": "Mumbai",
            "manufacture_year": 2026,
            "color": "White",
            "engine_capacity": "1.5L Turbo",
            "description": "Brand new SUV with sunroof."
        }
        from django.core.files.uploadedfile import SimpleUploadedFile
        test_image = SimpleUploadedFile("car.jpg", b"file_content", content_type="image/jpeg")
        new_car_data["image"] = test_image

        response = self.client.post(reverse("add_car"), new_car_data)
        self.assertRedirects(response, "/employee/dashboard/?tab=cars")
        from .models import CarListing
        self.assertEqual(CarListing.objects.count(), 1)
        car = CarListing.objects.first()
        self.assertEqual(car.car_name, "Hyundai Creta 2026")
        self.assertEqual(car.condition, "New")
        self.assertTrue(car.get_photo_url.endswith(".jpg") or "car" in car.get_photo_url)


        # Test listing a used car with distance run
        used_car_data = {
            "condition": "Used",
            "car_name": "Maruti Swift VXi",
            "brand": "Maruti",
            "fuel_type": "Petrol",
            "transmission": "Manual",
            "seats": 5,
            "price": 550000,
            "distance_run": 32000,
            "location": "Delhi",
            "manufacture_year": 2021
        }
        response = self.client.post(reverse("add_car"), used_car_data)
        self.assertRedirects(response, "/employee/dashboard/?tab=cars")
        self.assertEqual(CarListing.objects.count(), 2)
        used_car = CarListing.objects.get(car_name="Maruti Swift VXi")
        self.assertEqual(used_car.condition, "Used")
        self.assertEqual(used_car.distance_run, 32000)

    def test_edit_car_view(self):
        staff_user = User.objects.create_user(username="staff_edit", password="password123", is_staff=True)
        from .models import CarListing
        car = CarListing.objects.create(
            condition="New",
            car_name="Tata Nexon EV",
            price=1400000,
            fuel_type="EV",
            transmission="Automatic",
            seats=5
        )
        self.client.force_login(staff_user)

        edit_data = {
            "condition": "New",
            "car_name": "Tata Nexon EV Max",
            "price": 1500000,
            "fuel_type": "EV",
            "transmission": "Automatic",
            "seats": 5,
            "is_available": "on"
        }
        response = self.client.post(reverse("edit_car", args=[car.id]), edit_data)
        self.assertRedirects(response, "/employee/dashboard/?tab=cars")
        car.refresh_from_db()
        self.assertEqual(car.car_name, "Tata Nexon EV Max")
        self.assertEqual(float(car.price), 1500000.0)

    def test_delete_car_view(self):
        staff_user = User.objects.create_user(username="staff_del", password="password123", is_staff=True)
        from .models import CarListing
        car = CarListing.objects.create(
            condition="Used",
            car_name="Toyota Fortuner",
            price=2400000,
            fuel_type="Diesel",
            distance_run=50000
        )
        self.client.force_login(staff_user)

        response = self.client.post(reverse("delete_car", args=[car.id]))
        self.assertRedirects(response, "/employee/dashboard/?tab=cars")
        self.assertFalse(CarListing.objects.filter(id=car.id).exists())


