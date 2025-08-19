from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    department = models.CharField(max_length=100)
    joining_date = models.DateField()
    leave_balance = models.IntegerField(default=20)  # default 20 days leave

    def __str__(self):
        return f"{self.name} ({self.department})"


class LeaveRequest(models.Model):
    STATUS_CHOICES = [
        ("PENDING", "Pending"),
        ("APPROVED", "Approved"),
        ("REJECTED", "Rejected"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="leaves")
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="PENDING")
    reason = models.TextField()

    def __str__(self):
        return f"Leave({self.employee.name}, {self.start_date} → {self.end_date})"


# Create your models here.
