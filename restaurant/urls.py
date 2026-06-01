from django.urls import path

from . import views, api_views

urlpatterns = [
    path('', views.home, name="home"),
    path('about/', views.about, name="about"),
    path('menu/', views.menu, name="menu"),
    path('menu_item/<int:pk>/', views.display_menu_item, name="menu_item"),
    path('reservations/', views.bookings, name="reservations"),
    path('book/', views.book, name="book"),
    
    path('api/menu_item/', api_views.MenuListAPI.as_view(), name='menu-list-api'),
    path('api/menu_item/<int:pk>/', api_views.MenuItemAPI.as_view(), name='menu-item-api'),
    path('api/bookings/', api_views.BookingAPI.as_view(), name='api-bookings'),
]
