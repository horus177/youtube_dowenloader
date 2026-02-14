

# Create your models here.
from django.db import models

class DownloadStats(models.Model):
    total_downloads = models.PositiveIntegerField(default=0, verbose_name="إجمالي التحميلات")
    last_download = models.DateTimeField(auto_now=True, verbose_name="آخر عملية تحميل")

    def __str__(self):
        return f"عدد التحميلات الحالي: {self.total_downloads}"

    class Meta:
        verbose_name = "إحصائيات التحميل"
        verbose_name_plural = "إحصائيات التحميل"