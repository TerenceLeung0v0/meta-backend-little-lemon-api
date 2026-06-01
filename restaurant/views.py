from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from .models import Menu

# Create your views here.
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def menu(request):
    menu_data = Menu.objects.all()
    main_data = {"menu": menu_data}
    return render(request, 'menu.html', {"menu": main_data})

def display_menu_item(request, pk=None): 
    if pk: 
        menu_item = Menu.objects.get(pk=pk) 
    else: 
        menu_item = "" 
    return render(request, 'menu_item.html', {"menu_item": menu_item})

@login_required(login_url='/login/')
def book(request):
    return render(request, 'book.html')

@login_required(login_url='/login/')
def bookings(request):
    is_manager = request.user.groups.filter(name='Manager').exists()
    if not (request.user.is_staff or is_manager):
        raise PermissionDenied
        
    return render(request, 'bookings.html')