from django.http import HttpResponse
from django.urls import path
from fixture_shared import greeting

urlpatterns = [path("", lambda request: HttpResponse(greeting()))]
