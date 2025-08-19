from datetime import date
from django.core.exceptions import ValidationError
from .models import LeaveRequest

def validate_leave_request(employee, start_date, end_date):
    if start_date < employee.joining_date:
        raise ValidationError("Cannot apply leave before joining date.")
    if end_date < start_date:
        raise ValidationError("End date cannot be before start date.")

    days_requested = (end_date - start_date).days + 1
    if days_requested > employee.leave_balance:
        raise ValidationError("Not enough leave balance.")

    overlapping = LeaveRequest.objects.filter(
        employee=employee,
        start_date__lte=end_date,
        end_date__gte=start_date,
        status__in=["PENDING", "APPROVED"]
    )
    if overlapping.exists():
        raise ValidationError("Overlapping leave request found.")

    return True
