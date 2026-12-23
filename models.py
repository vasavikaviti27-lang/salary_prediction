from django.db import models
from django.contrib.auth.models import User


# ==========================================
# USER PROFILE
# ==========================================

class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )

    profile_pic = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.user.username


# ==========================================
# CONTACT MESSAGES
# ==========================================

class ContactMessage(models.Model):

    name = models.CharField(
        max_length=100
    )

    email = models.EmailField()

    subject = models.CharField(
        max_length=200
    )

    message = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


# ==========================================
# DATASET UPLOAD
# ==========================================

class Dataset(models.Model):

    dataset_name = models.CharField(
        max_length=200
    )

    description = models.TextField()

    dataset_file = models.FileField(
        upload_to='datasets/'
    )

    total_records = models.IntegerField(
        default=0
    )

    total_features = models.IntegerField(
        default=0
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.dataset_name


# ==========================================
# SALARY PREDICTION HISTORY
# ==========================================

class SalaryPrediction(models.Model):

    MODEL_CHOICES = (

        ('Random Forest', 'Random Forest'),

        ('XGBoost', 'XGBoost'),

        ('Linear Regression', 'Linear Regression'),

    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    age = models.IntegerField()

    experience = models.FloatField()

    education = models.CharField(
        max_length=100
    )

    gender = models.CharField(
        max_length=20
    )

    job_role = models.CharField(
        max_length=200
    )

    company_size = models.CharField(
        max_length=100
    )

    skills = models.TextField()

    location = models.CharField(
        max_length=200
    )

    working_hours = models.IntegerField()

    selected_model = models.CharField(
        max_length=50,
        choices=MODEL_CHOICES
    )

    predicted_salary = models.FloatField()

    confidence_score = models.FloatField(
        default=0
    )

    prediction_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - ₹{self.predicted_salary}"


# ==========================================
# MACHINE LEARNING MODEL PERFORMANCE
# ==========================================

class ModelPerformance(models.Model):

    model_name = models.CharField(
        max_length=100
    )

    accuracy = models.FloatField()

    precision = models.FloatField()

    recall = models.FloatField()

    f1_score = models.FloatField()

    trained_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.model_name


# ==========================================
# GENERATED REPORTS
# ==========================================

class PredictionReport(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    prediction = models.ForeignKey(
        SalaryPrediction,
        on_delete=models.CASCADE
    )

    report_file = models.FileField(
        upload_to='reports/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Report {self.id}"


# ==========================================
# USER ACTIVITY LOG
# ==========================================

class ActivityLog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    activity = models.CharField(
        max_length=300
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.activity