from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.http import HttpResponse
from openpyxl import Workbook
from .models import Expense
from django.core.paginator import Paginator

def expense_list(request):
    """
    Display all expenses.
    """
    expenses = Expense.objects.all()
    return render(request, "expenses/expense_list.html", {"expenses": expenses})

 
def expense_create(request):
    """
    Create a new expense using HTML form data.
    """
    if request.method == "POST":
        Expense.objects.create(
            date=request.POST.get("date"),
            category=request.POST.get("category"),
            amount=request.POST.get("amount"),
            description=request.POST.get("description"),
            payment_mode=request.POST.get("payment_mode"),
            merchant_name=request.POST.get("merchant_name"),
            location=request.POST.get("location"),
            notes=request.POST.get("notes"),
            created_by=request.POST.get("created_by"),
        )
        return redirect("expense_list")

    return render(request, "expenses/expense_form.html")


def expense_update(request, pk):
    """
    Update an existing expense.
    """
    expense = get_object_or_404(Expense, pk=pk)

    if request.method == "POST":
        expense.date = request.POST.get("date")
        expense.category = request.POST.get("category")
        expense.amount = request.POST.get("amount")
        expense.description = request.POST.get("description")
        expense.payment_mode = request.POST.get("payment_mode")
        expense.merchant_name = request.POST.get("merchant_name")
        expense.location = request.POST.get("location")
        expense.notes = request.POST.get("notes")
        expense.created_by = request.POST.get("created_by")
        expense.save()

        return redirect("expense_list")

    return render(request, "expenses/expense_form.html", {"expense": expense})


def expense_delete(request, pk):
    """
    Delete an expense record.
    """
    expense = get_object_or_404(Expense, pk=pk)
    expense.delete()
    return redirect("expense_list")


def category_summary(request):
    """
    Generate category-wise total expense summary.
    """
    summary = Expense.objects.values("category").annotate(total=Sum("amount"))
    return render(request, "expenses/category_summary.html", {"summary": summary})


def export_excel(request):
    """
    Export all expenses as an Excel file.
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "Expenses"

    # Excel header row
    ws.append([
        "Date", "Category", "Amount", "Description",
        "Payment Mode", "Merchant", "Location", "Notes", "Created By"
    ])

    # Populate Excel rows
    for e in Expense.objects.all():
        ws.append([
            e.date,
            e.category,
            e.amount,
            e.description,
            e.payment_mode,
            e.merchant_name,
            e.location,
            e.notes,
            e.created_by
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    response["Content-Disposition"] = 'attachment; filename="expenses.xlsx"'
    wb.save(response)

    return response
