from django.contrib import admin
from .models import LoginModel,ContactModel,ReviewModel,VisaModel

# Register your models here.
admin.site.register(LoginModel)
admin.site.register(ContactModel)
admin.site.register(ReviewModel)
admin.site.register(VisaModel)
