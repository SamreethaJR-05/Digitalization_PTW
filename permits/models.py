from django.db import models
from django.contrib.auth.models import User

# Choices for work types
class WorkType(models.TextChoices):
    WELDING = "Welding", "Welding"
    CONFINED_SPACE = "Confined Space", "Confined Space"
    ELECTRICAL = "Electrical", "Electrical"
    MECHANICAL = "Mechanical", "Mechanical"

# Choices for permit status
class PermitStatus(models.TextChoices):
    PENDING = "Pending", "Pending"
    APPROVED = "Approved", "Approved"
    REJECTED = "Rejected", "Rejected"
    EXPIRED = "Expired", "Expired"

# Contractor model
class Contractor(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.name

# Permit model
class Permit(models.Model):
    title = models.CharField(max_length=200)
    work_type = models.CharField(max_length=50, choices=WorkType.choices)
    contractor = models.ForeignKey(Contractor, on_delete=models.CASCADE)
    requested_by = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=PermitStatus.choices, default=PermitStatus.PENDING)
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.work_type}) - {self.status}"
