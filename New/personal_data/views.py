from django.shortcuts import render

# Create your views here.
def personal_data(request):
    return render(request, 'Personal_data/personal_data.html')