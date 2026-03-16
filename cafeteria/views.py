from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def landing(request):
    return render(request, 'cafeteria/landing.html')


@login_required
def secret_menu(request):
    menu_items = [
        'Roasted Gorax Ribs',
        'Endorian Sunberries',
        'Moonroot Stew with Crunchgrubs',
        'Kestrelwing Nectar Fizz',
    ]
    return render(request, 'cafeteria/secret_menu.html', {'menu_items': menu_items})
