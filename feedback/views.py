from django.http import HttpResponse

def feedback_home(request):
    return HttpResponse("Feedback system ready!")
