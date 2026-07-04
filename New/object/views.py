from django.shortcuts import render

# Create your views here.
def object_dt(request):
    return render (request, "object/object.html", {'obj': '"Highly motivated Computer Science graduate seeking an entry-level Software Developer position at [Company Name] to apply strong skills in Java, Python, and problem-solving. Eager to contribute to developing efficient applications while continuously expanding technical expertise."'})
