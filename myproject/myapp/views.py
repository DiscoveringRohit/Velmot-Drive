from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User

from .models import ClientMessage, clint_message, CarListing

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        message = request.POST.get("message")
        ClientMessage.objects.create(
            name=name,
            phone_number=phone,
            email=email,
            message=message,
        )
        messages.success(request, "Thank you! Your message has been sent successfully.")
        return redirect('/')
    return render(request, "contact.html")


def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, "Welcome back, " + user.username + "!")
            return redirect('/')
        else:
            messages.error(request, "Invalid username or password. Please try again.")
    return render(request, "login.html")


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")

        if password != confirm_password:
            messages.error(request, "Passwords do not match. Please try again.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Please choose another one.")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.first_name = first_name
            user.last_name = last_name
            user.save()
            messages.success(request, "Account created successfully! You can now log in.")
            return redirect('login')
    return render(request, "register.html")


def logout(request):
    auth_logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect('/')


def home(request):
    new_cars = CarListing.objects.filter(condition='New', is_available=True)
    return render(request, "home.html", {'new_cars': new_cars})


def compare(request):
    return render(request, "compare.html")


def more(request):
    return render(request, "more.html")


def news(request):
    return render(request, "news.html")


def usedCar(request):
    used_cars = CarListing.objects.filter(condition='Used', is_available=True)
    return render(request, "used-cars.html", {'used_cars': used_cars})


def about(request):
    return render(request, "about.html")


def employee_dashboard(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        messages.error(request, "Access restricted to authorized employees only.")
        return redirect('login')

    status_filter = request.GET.get('status', 'All')
    search_query = request.GET.get('q', '').strip()
    car_condition_filter = request.GET.get('car_condition', 'All')
    car_search = request.GET.get('car_q', '').strip()
    active_tab = request.GET.get('tab', 'cars') # default to car listings tab

    messages_qs = ClientMessage.objects.all()

    if status_filter in ['Pending', 'In Progress', 'Resolved']:
        messages_qs = messages_qs.filter(status=status_filter)

    if search_query:
        messages_qs = messages_qs.filter(
            name__icontains=search_query
        ) | messages_qs.filter(
            email__icontains=search_query
        ) | messages_qs.filter(
            message__icontains=search_query
        )

    cars_qs = CarListing.objects.all()
    if car_condition_filter in ['New', 'Used']:
        cars_qs = cars_qs.filter(condition=car_condition_filter)

    if car_search:
        cars_qs = cars_qs.filter(
            car_name__icontains=car_search
        ) | cars_qs.filter(
            brand__icontains=car_search
        ) | cars_qs.filter(
            location__icontains=car_search
        ) | cars_qs.filter(
            fuel_type__icontains=car_search
        )

    context = {
        'client_messages': messages_qs,
        'total_count': ClientMessage.objects.count(),
        'pending_count': ClientMessage.objects.filter(status='Pending').count(),
        'in_progress_count': ClientMessage.objects.filter(status='In Progress').count(),
        'resolved_count': ClientMessage.objects.filter(status='Resolved').count(),
        'current_status': status_filter,
        'search_query': search_query,

        # Car listing context
        'car_listings': cars_qs,
        'total_cars': CarListing.objects.count(),
        'new_cars_count': CarListing.objects.filter(condition='New').count(),
        'used_cars_count': CarListing.objects.filter(condition='Used').count(),
        'car_condition_filter': car_condition_filter,
        'car_search': car_search,
        'active_tab': active_tab,
    }
    return render(request, "employee_dashboard.html", context)


def add_car(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        messages.error(request, "Permission denied. Employee access required.")
        return redirect('login')

    if request.method == "POST":
        condition = request.POST.get("condition", "New")
        car_name = request.POST.get("car_name")
        brand = request.POST.get("brand", "")
        fuel_type = request.POST.get("fuel_type", "Petrol")
        transmission = request.POST.get("transmission", "Manual")
        seats = request.POST.get("seats", 5)
        price = request.POST.get("price")
        price_range_location = request.POST.get("price_range_location", "")
        location = request.POST.get("location", "All Cities")
        distance_run = request.POST.get("distance_run")
        manufacture_year = request.POST.get("manufacture_year", 2024)
        color = request.POST.get("color", "")
        engine_capacity = request.POST.get("engine_capacity", "")
        description = request.POST.get("description", "")
        image_url = request.POST.get("image_url", "")
        image_file = request.FILES.get("image")

        try:
            distance_val = int(distance_run) if distance_run and condition == "Used" else None
            price_val = float(price) if price else 0.0
            seats_val = int(seats) if seats else 5
            year_val = int(manufacture_year) if manufacture_year else 2024

            car = CarListing.objects.create(
                condition=condition,
                car_name=car_name,
                brand=brand,
                fuel_type=fuel_type,
                transmission=transmission,
                seats=seats_val,
                price=price_val,
                price_range_location=price_range_location,
                location=location,
                distance_run=distance_val,
                manufacture_year=year_val,
                color=color,
                engine_capacity=engine_capacity,
                description=description,
                image_url=image_url,
                image=image_file,
                created_by=request.user,
            )
            messages.success(request, f"Car listing '{car.car_name}' added successfully!")
        except Exception as e:
            messages.error(request, f"Error adding car listing: {str(e)}")

    return redirect('/employee/dashboard/?tab=cars')


def edit_car(request, car_id):
    if not request.user.is_authenticated or not request.user.is_staff:
        messages.error(request, "Permission denied. Employee access required.")
        return redirect('login')

    car = get_object_or_404(CarListing, id=car_id)

    if request.method == "POST":
        car.condition = request.POST.get("condition", car.condition)
        car.car_name = request.POST.get("car_name", car.car_name)
        car.brand = request.POST.get("brand", car.brand)
        car.fuel_type = request.POST.get("fuel_type", car.fuel_type)
        car.transmission = request.POST.get("transmission", car.transmission)
        
        try:
            car.seats = int(request.POST.get("seats", car.seats))
            car.price = float(request.POST.get("price", car.price))
            car.manufacture_year = int(request.POST.get("manufacture_year", car.manufacture_year))
        except (ValueError, TypeError):
            pass

        car.price_range_location = request.POST.get("price_range_location", car.price_range_location)
        car.location = request.POST.get("location", car.location)
        
        dist = request.POST.get("distance_run")
        if dist and car.condition == "Used":
            try:
                car.distance_run = int(dist)
            except ValueError:
                pass
        else:
            car.distance_run = None

        car.color = request.POST.get("color", car.color)
        car.engine_capacity = request.POST.get("engine_capacity", car.engine_capacity)
        car.description = request.POST.get("description", car.description)
        car.image_url = request.POST.get("image_url", car.image_url)
        
        if request.FILES.get("image"):
            car.image = request.FILES.get("image")
            
        car.is_available = 'is_available' in request.POST

        car.save()
        messages.success(request, f"Car listing '{car.car_name}' updated successfully!")

    return redirect('/employee/dashboard/?tab=cars')



def delete_car(request, car_id):
    if not request.user.is_authenticated or not request.user.is_staff:
        messages.error(request, "Permission denied. Employee access required.")
        return redirect('login')

    if request.method == "POST":
        car = get_object_or_404(CarListing, id=car_id)
        name = car.car_name
        car.delete()
        messages.success(request, f"Car listing '{name}' deleted successfully.")

    return redirect('/employee/dashboard/?tab=cars')



def admin_dashboard(request):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.error(request, "Access restricted to site administrators only.")
        return redirect('home')

    users = User.objects.all().order_by('-date_joined')
    client_messages = ClientMessage.objects.all()

    context = {
        'users': users,
        'client_messages': client_messages,
        'total_users': users.count(),
        'staff_count': users.filter(is_staff=True).count(),
        'total_messages': client_messages.count(),
        'pending_messages': client_messages.filter(status='Pending').count(),
    }
    return render(request, "admin_dashboard.html", context)


def update_message_status(request, message_id):
    if not request.user.is_authenticated or not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, "Permission denied.")
        return redirect('home')

    if request.method == "POST":
        new_status = request.POST.get('status')
        if new_status in ['Pending', 'In Progress', 'Resolved']:
            try:
                msg = ClientMessage.objects.get(id=message_id)
                msg.status = new_status
                msg.save()
                messages.success(request, f"Status updated to '{new_status}' for {msg.name}.")
            except ClientMessage.DoesNotExist:
                messages.error(request, "Message not found.")

    next_url = request.META.get('HTTP_REFERER', 'employee_dashboard')
    return redirect(next_url)


def delete_message(request, message_id):
    if not request.user.is_authenticated or not (request.user.is_staff or request.user.is_superuser):
        messages.error(request, "Permission denied.")
        return redirect('home')

    if request.method == "POST":
        try:
            msg = ClientMessage.objects.get(id=message_id)
            msg.delete()
            messages.success(request, "Client message deleted successfully.")
        except ClientMessage.DoesNotExist:
            messages.error(request, "Message not found.")

    next_url = request.META.get('HTTP_REFERER', 'employee_dashboard')
    return redirect(next_url)


def toggle_staff_status(request, user_id):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.error(request, "Permission denied. Only admins can toggle staff status.")
        return redirect('home')

    if request.method == "POST":
        try:
            target_user = User.objects.get(id=user_id)
            if target_user == request.user:
                messages.error(request, "You cannot modify your own superuser/staff status.")
            else:
                target_user.is_staff = not target_user.is_staff
                target_user.save()
                status_str = "Employee/Staff" if target_user.is_staff else "Regular User"
                messages.success(request, f"User '{target_user.username}' is now set as {status_str}.")
        except User.DoesNotExist:
            messages.error(request, "User not found.")

    return redirect('admin_dashboard')


def create_employee(request):
    if not request.user.is_authenticated or not request.user.is_superuser:
        messages.error(request, "Permission denied. Only admins can create employee accounts.")
        return redirect('home')

    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        first_name = request.POST.get("first_name", "")
        last_name = request.POST.get("last_name", "")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Please choose another one.")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.first_name = first_name
            user.last_name = last_name
            user.is_staff = True
            user.save()
            messages.success(request, f"Employee account '{username}' created successfully!")

    return redirect('admin_dashboard')


