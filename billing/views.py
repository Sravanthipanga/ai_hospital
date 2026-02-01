from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Invoice
from .forms import InvoiceForm
from django.contrib.auth.decorators import login_required

@login_required
def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-issued_date')
    return render(request, 'invoice_list.html', {'invoices': invoices})

@login_required
def create_invoice(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            invoice = form.save(commit=False)
            invoice.save()  # Save first to get an ID
            form.save_m2m() # Save the Many-to-Many data (services)

            # Auto-calculate total amount
            total = sum(service.cost for service in invoice.services.all())
            invoice.total_amount = total
            invoice.save()

            messages.success(request, "Invoice generated successfully!")
            return redirect('invoice_list')
    else:
        form = InvoiceForm()
    
    return render(request, 'create_invoice.html', {'form': form})

@login_required
def invoice_detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'invoice_detail.html', {'invoice': invoice})