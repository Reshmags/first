from django.urls import path
from mi.views import *
app_name='mi'
urlpatterns=[
    path('captain/',captain, name='captain'),
    path('vice_captain/', vice_captain, name='vice_captain')
]