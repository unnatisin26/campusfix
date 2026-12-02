from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    ROLE_CHOICES = [
        ("Student", "Student"),
        ("Staff", "Staff"),
        ("Admin", "Admin"),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="Student"
    )

    def __str__(self):
        return f"{self.user.username} - {self.role}"



class Complaint(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="complaints",
        null=True,
        blank=True
    )


    PRIORITY_CHOICES = [
        ("Low", "Low"),
        ("Normal", "Normal"),
        ("High", "High"),
        ("Urgent", "Urgent"),
    ]

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Assigned", "Assigned"),
        ("In Progress", "In Progress"),
        ("Resolved", "Resolved"),
        ("Closed", "Closed"),
    ]

    STAFF_CHOICES = [
        ("Electrical Staff", "Electrical Staff"),
        ("IT Support", "IT Support"),
        ("Maintenance Staff", "Maintenance Staff"),
        ("Plumbing Staff", "Plumbing Staff"),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=200)

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES,
        default="Normal"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    assigned_staff = models.CharField(
        max_length=50,
        choices=STAFF_CHOICES,
        blank=True,
        default=""
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title


class ComplaintUpdate(models.Model):

    complaint = models.ForeignKey(
        Complaint,
        on_delete=models.CASCADE,
        related_name="updates"
    )

    status = models.CharField(
        max_length=20,
        choices=Complaint.STATUS_CHOICES
    )

    assigned_staff = models.CharField(
        max_length=50,
        choices=Complaint.STAFF_CHOICES,
        blank=True,
        default=""
    )

    note = models.TextField(
        blank=True
    )

    updated_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Update for Complaint #{self.complaint.id}"

