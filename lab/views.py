from django.shortcuts import render, redirect
from django.contrib import messages
from .models import LabTest
from .forms import LabTestForm
from django.contrib.auth.decorators import login_required

@login_required
def lab_test_list(request):
    tests = LabTest.objects.all().order_by('-date')
    return render(request, 'lab_test_list.html', {'tests': tests})

@login_required
def add_lab_test(request):
    if request.method == 'POST':
        form = LabTestForm(request.POST)
        if form.is_valid():
            test = form.save(commit=False)
            test.conducted_by = request.user  # Auto-assign the logged-in user
            test.save()
            messages.success(request, "Lab test result recorded successfully!")
            return redirect('lab_test_list')
    else:
        form = LabTestForm()
    
    return render(request, 'add_lab_test.html', {'form': form})