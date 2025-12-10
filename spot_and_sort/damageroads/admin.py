from django.contrib import admin


# Register your models here.
from .models import registration, login, home, reporting, Report
admin.site.register(registration)
admin.site.register(login)
admin.site.register(home)
admin.site.register(reporting)
admin.site.register(Report)

