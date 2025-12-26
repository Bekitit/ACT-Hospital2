from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,get_object_or_404
from .models import Department,Doctor,Service

def home(request):
    return render(request, 'home.html')

def doctor(request):
    doctors = Doctor.objects.all()
    return render(request,'doctors.html',{'doctors':doctors})

def department(request):
    departments = Department.objects.all()
    return render(request, 'departments.html',{'departments':departments})

def service(request):
    services = Service.objects.all()
    return render(request,'services.html', {'services':services})

def doc_detail(request,id):
    single = get_object_or_404(Doctor,id=id)
    return render(request,'doc_detail.html', {'single':single})
def about(request):
    return render(request,'about.html')

def contact(request):
    return render(request,'contact.html')

# Create your views here.
