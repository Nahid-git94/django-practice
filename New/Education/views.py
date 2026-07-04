from django.shortcuts import render
from datetime import datetime

# Create your views here.
def self_education(request):
    payment_method = "bkash"
    discount = "70%"
    d = datetime.now
    ssc_school = 'SM high school'
    diploma = "Pabna polytechnic institute"
    bachelor = "Uttara University"
    edu_info = { 'pm': payment_method, 'dis': discount, "sch": ssc_school, "dip": diploma, 'bsc': bachelor, 'dt': d}

    return render(request, "Education/education.html", edu_info)
