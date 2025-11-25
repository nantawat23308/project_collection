from django.contrib import admin
from .models import Check
# Register your models here.
class check_cols(admin.ModelAdmin):
    list_display = ('serial', 'part_number', 'start_date', 'last_operation', 'status_last')
    
admin.site.register(Check, check_cols)
