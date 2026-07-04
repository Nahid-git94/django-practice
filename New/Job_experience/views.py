from django.shortcuts import render

# Create your views here.
def job_exp(request):
    return render(request, 'Job_Exp/job_exp.html')
