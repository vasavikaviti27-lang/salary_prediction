from django.contrib import admin
from .models import *

admin.site.register(UserProfile)
admin.site.register(ContactMessage)
admin.site.register(Dataset)
admin.site.register(SalaryPrediction)
admin.site.register(ModelPerformance)
admin.site.register(PredictionReport)
admin.site.register(ActivityLog)