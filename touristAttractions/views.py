from django.shortcuts import render

# Views for tourist attractions app
def home(request):
    attractions = [
        {'attraction_name': 'Statue of Liberty', 'state': 'New York'},
        {'attraction_name': 'Golden Gate Bridge', 'state': 'California'},
        {'attraction_name': 'Mount Rushmore', 'state': 'South Dakota'},
        {'attraction_name': 'Grand Canyon', 'state': 'Arizona'},
        {'attraction_name': 'Disney World', 'state': 'Florida'},
    ]
    return render(request, 'tourist_attractions/home.html', {'attractions': attractions})

def details(request, statename):
    attractions = [
        {'attraction_name': 'Statue of Liberty', 'state': 'New York'},
        {'attraction_name': 'Golden Gate Bridge', 'state': 'California'},
        {'attraction_name': 'Mount Rushmore', 'state': 'South Dakota'},
        {'attraction_name': 'Grand Canyon', 'state': 'Arizona'},
        {'attraction_name': 'Disney World', 'state': 'Florida'},
    ]
    return render(request, 'tourist_attractions/details.html', {'attractions': attractions, 'statename': statename})