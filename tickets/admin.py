from django.contrib import admin
from .models import Category, Ticket

admin.site.register(Category)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("title", "priority", "category", "reporter", "created_at")
    list_filter = ("priority", "category")
    search_fields = ("title", "reporter__username")


admin.site.site_header = "CampusFix Administration"
admin.site.site_title = "CampusFix Admin"
