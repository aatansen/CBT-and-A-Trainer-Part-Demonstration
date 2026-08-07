from django.shortcuts import render
from datetime import datetime

def student_list(request):
  context = {
    "students": [
      {
          "id": 1,
          "name": "md. shakil",
          "department": "Computer Science & Engineering",
          "cgpa": 3.956,
          "admission_date": datetime(2026, 2, 15),
      },
      {
          "id": 2,
          "name": "jessica chakrabarty",
          "department": "Electrical & Electronic Engineering",
          "cgpa": 3.754,
          "admission_date": datetime(2026, 3, 10),
      },
    ]
  }
  return render(request, "student_list.html", context)
