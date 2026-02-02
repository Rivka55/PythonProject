from django.http import HttpResponse


def home():
    return HttpResponse("Home Page")