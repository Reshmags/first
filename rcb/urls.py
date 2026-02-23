from django.urls import path
from rcb.views import *
app_name='rcb'
urlpatterns=[
    path('captain/',captain, name='captain'),
    path('vice_captain/', vice_captain, name='vice_captain')
]