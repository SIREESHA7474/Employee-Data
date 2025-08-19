from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Employee, LeaveRequest
from .serializers import EmployeeSerializer, LeaveRequestSerializer
from .services import validate_leave_request

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class LeaveRequestViewSet(viewsets.ModelViewSet):
    queryset = LeaveRequest.objects.all()
    serializer_class = LeaveRequestSerializer

    def create(self, request, *args, **kwargs):
        employee_id = request.data.get("employee")
        start_date = request.data.get("start_date")
        end_date = request.data.get("end_date")

        try:
            employee = Employee.objects.get(id=employee_id)
            validate_leave_request(employee, start_date, end_date)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return super().create(request, *args, **kwargs)
from django.shortcuts import render
from .models import Employee

def employee_list_view(request):
    employees = Employee.objects.all()
    return render(request, "employees.html", {"employees": employees})
