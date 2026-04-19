from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('book/', views.book_room, name='book_room'),

    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.admin_dashboard, name='dashboard'),
    path('add-room/', views.add_room, name='add_room'),
path('delete-room/<int:room_id>/', views.delete_room, name='delete_room'),

path('add-booking/', views.add_booking, name='add_booking'),
path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
]