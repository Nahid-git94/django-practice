from django.shortcuts import render

# Create your views here.
def self_skills(request):
    return render(request, 'Skill/skill.html' )
