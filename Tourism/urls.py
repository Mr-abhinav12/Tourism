"""
URL configuration for Tourism project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from General import views
from Adminzone import views as ad

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('contact/', views.contact),
    path('visapolicy/', views.visa),
    path('road/', views.road),
    path('train/', views.train),
    path('flight/', views.flight),
    path('regoins/', views.regions),
    path('foreign/', views.foreign),
    path('besttime/', views.besttime),
    path('login/', views.login),


    path('dashboard/', ad.dashboard),
    path('mgmt/', ad.mgmt),
    path('member details/', ad.member_details),
    path('response management/', ad.response_management),
    path('suggestion mgmt/', ad.suggestion_mgmt),
    path('enquiry mgmt/', ad.enquiry_mgmt),
    path('change pass/', ad.change_pass),
    path('SaveContact/', views.SaveContact),
    path('feedback/', views.review),
    path('loginData/', views.logindata),
    path('reviewCode/', views.reviewCode),
    path('log/', ad.log),
    path('VisaDetails/',views.VisaDetails),
    path('changePassCode/',ad.changePassCode),

]
