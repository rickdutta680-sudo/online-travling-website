from django.contrib import admin
from.models import *

# Register your models here.
class TourAdmin(admin.ModelAdmin):
	list_display=('name','email','phone','tour_name','price','address')
	list_editable=('price','tour_name')
	search_fields=('phone','name')
	list_filter=('tour_name',)

class PackageAdmin(admin.ModelAdmin):
	list_display=('name','time','price')
	list_editable=('time','price')
	search_fields=('name',)
	list_filter=('name',)
admin.site.register(Tourbook,TourAdmin)
admin.site.register(Package,PackageAdmin)