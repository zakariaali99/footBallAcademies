from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from academy_project.decorators import accountant_required
from .models import Payment, Expense
from .forms import PaymentForm, ExpenseForm
from django.contrib import messages
from django.db.models import Sum
from datetime import date

@login_required
@accountant_required
def finance_overview(request):
    """نظرة عامة على المالية"""
    today = date.today()
    
    total_payments = Payment.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    total_expenses = Expense.objects.aggregate(Sum('amount'))['amount__sum'] or 0
    net_profit = total_payments - total_expenses
    
    # دفعات الشهر الحالي
    monthly_payments = Payment.objects.filter(
        date__year=today.year,
        date__month=today.month,
    ).aggregate(Sum('amount'))['amount__sum'] or 0
    
    recent_payments = Payment.objects.select_related('player').order_by('-date', '-created_at')[:10]
    recent_expenses = Expense.objects.order_by('-date', '-created_at')[:10]
    
    context = {
        'total_payments': total_payments,
        'total_expenses': total_expenses,
        'net_profit': net_profit,
        'monthly_payments': monthly_payments,
        'recent_payments': recent_payments,
        'recent_expenses': recent_expenses,
    }
    return render(request, 'finance/overview.html', context)

@login_required
@accountant_required
def add_payment(request):
    """إضافة دفعة (اشتراك)"""
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.received_by = request.user
            payment.save()
            messages.success(request, 'تم تسجيل الدفعة بنجاح')
            return redirect('finance:overview')
    else:
        form = PaymentForm(initial={'date': date.today()})
        
    return render(request, 'finance/add_payment.html', {'form': form})

@login_required
@accountant_required
def add_expense(request):
    """إضافة مصروف"""
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تسجيل المصروف بنجاح')
            return redirect('finance:overview')
    else:
        form = ExpenseForm(initial={'date': date.today()})
        
    return render(request, 'finance/add_expense.html', {'form': form})
