from django.http import HttpResponse


def index(_request):
    return HttpResponse("OK: Django template app is running")

# Create your views here.
