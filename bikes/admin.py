from django.contrib import admin
from .models import *
from django.utils.html import format_html
# Register your models here.

#about page
admin.site.register(Homecontent1)
admin.site.register(Homecontent2)
admin.site.register(Homecontent3)
admin.site.register(Homecontent4)
admin.site.register(Homecontent5)
admin.site.register(Homecontent7)


#login page
admin.site.register(Aboutcontent1)
admin.site.register(Logincontent1)

#sellcontent
admin.site.register(Sellcontent1)
admin.site.register(Sellcontent2)
admin.site.register(Sellcontent3)

#aboutcontent
admin.site.register(Aboutcontent)
admin.site.register(Aboutcontent2)
admin.site.register(Aboutcontent3)

#contactcontent
admin.site.register(contactcontent1)


@admin.register(Bike)
class BikeAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'brand', 'model_name', 'year', 'price', 'location', 'is_booked')
    list_filter = ('brand', 'fuel_type', 'ownership', 'location', 'is_booked')
    search_fields = ('brand', 'model_name', 'location')

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="width: 100px; height: auto;" />', obj.image.url)
        return "-"
    image_preview.short_description = 'Image'


@admin.register(BikeDetails)
class BikeDetailAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model_name', 'year', 'kilometers', 'fuel_type', 'ownership', 'location', 'price')
    search_fields = ('brand', 'model_name', 'location')
    list_filter = ('fuel_type', 'ownership', 'location')


admin.site.register(Buydetail)