from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Intern
from .serializers import InternSerializer

@api_view(['GET'])
def intern_details(request):
    intern = Intern.objects.first()
    serializer =  InternSerializer(intern)
    return Response(serializer.data)

@api_view(['GET'])
def leaderboard(request):
    interns = Intern.objects.all().order_by('-total_donations')
    serializer = InternSerializer(interns,many=True)
    return  Response(serializer.data)

def login_page(request):
    return render(request, 'login.html')

def intern_page(request):
    intern = Intern.objects.first()
    return render(request, 'intern.html', {'intern': intern})

def leaderboard_page(request):
    interns = Intern.objects.all().order_by('-total_donations')
    return render(request, 'leaderboard.html', {'interns': interns})