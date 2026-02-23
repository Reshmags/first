from django.urls import path
from csk.views import *
app_name='csk'
urlpatterns=[
    path('captain/',captain, name='captain'),
    path('vice_captain/', vice_captain, name='vice_captain')
]