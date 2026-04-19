from django.shortcuts import render, redirect
from .models import Room, Booking
from datetime import datetime
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.db.models import Sum
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User

def home(request):
    rooms = Room.objects.all()
    return render(request, "home.html", {"rooms": rooms})


def book_room(request):
    rooms = Room.objects.all()

    if not request.user.is_authenticated:
        return render(request, "booking.html", {
            "rooms": rooms,
            "error": "Please login first!"
        })

    if request.method == "GET":
        room_id = request.GET.get("room_id")
        check_in = request.GET.get("check_in")
        check_out = request.GET.get("check_out")

        if room_id and check_in and check_out:

            room = Room.objects.get(id=room_id)

            check_in_date = datetime.strptime(check_in, "%Y-%m-%d").date()
            check_out_date = datetime.strptime(check_out, "%Y-%m-%d").date()

            if check_out_date <= check_in_date:
                return render(request, "booking.html", {
                    "rooms": rooms,
                    "error": "Check-out must be after check-in"
                })

            overlapping = Booking.objects.filter(
                room=room,
                check_in__lt=check_out_date,
                check_out__gt=check_in_date
            )

            if overlapping.exists():
                return render(request, "booking.html", {
                    "rooms": rooms,
                    "error": "Room already booked for selected dates!"
                })

            days = (check_out_date - check_in_date).days
            total_price = days * room.price

            booking = Booking.objects.create(
                user=request.user,
                room=room,
                check_in=check_in_date,
                check_out=check_out_date,
                total_price=total_price
            )

            return render(request, "success.html", {"booking": booking})

    return render(request, "booking.html", {"rooms": rooms})


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "signup.html", {
                "error": "Username already exists"
            })

        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect("home")

    return render(request, "signup.html")



def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔥 Admin redirect
            if user.is_staff:
                return redirect("dashboard")
            else:
                return redirect("home")

        else:
            return render(request, "login.html", {
                "error": "Invalid credentials"
            })

    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("home")

@staff_member_required
def admin_dashboard(request):
    rooms = Room.objects.all()
    bookings = Booking.objects.all().order_by('-id')

    return render(request, "admin_dashboard.html", {
        "rooms": rooms,
        "bookings": bookings
    })



@staff_member_required
def add_room(request):
    if request.method == "POST":
        room_number = request.POST.get("room_number")
        room_type = request.POST.get("room_type")
        price = request.POST.get("price")

        Room.objects.create(
            room_number=room_number,
            room_type=room_type,
            price=price
        )

        return redirect("dashboard")

    return render(request, "add_room.html")


@staff_member_required
def delete_room(request, room_id):
    room = Room.objects.get(id=room_id)
    room.delete()
    return redirect("dashboard")



@staff_member_required
def add_booking(request):
    rooms = Room.objects.all()
    users = User.objects.all()

    if request.method == "POST":
        user_id = request.POST.get("user")
        room_id = request.POST.get("room")
        check_in = request.POST.get("check_in")
        check_out = request.POST.get("check_out")

        user = User.objects.get(id=user_id)
        room = Room.objects.get(id=room_id)

        Booking.objects.create(
            user=user,
            room=room,
            check_in=check_in,
            check_out=check_out,
            total_price=room.price
        )

        return redirect("dashboard")

    return render(request, "add_booking.html", {
        "rooms": rooms,
        "users": users
    })



@staff_member_required
def cancel_booking(request, booking_id):
    booking = Booking.objects.get(id=booking_id)
    booking.delete()
    return redirect("dashboard")