

# Register your models here.
from django.contrib import admin
from .models import DownloadStats

@admin.register(DownloadStats)
class DownloadStatsAdmin(admin.ModelAdmin):
    list_display = ('total_downloads', 'last_download')

    # منع إضافة سجلات جديدة (نريد سجلاً واحداً فقط نعدل عليه)
    def has_add_permission(self, request):
        return not DownloadStats.objects.exists()