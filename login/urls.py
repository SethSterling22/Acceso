from django.urls import path
from login.views import *

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', login_or_signup, name='login'),
    path('main/', main_view, name='main'),
    # path('', include('django.contrib.auth.urls')),
    # path('', include('login.urls')),
    
]