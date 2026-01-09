from django.urls import path
from . import views

urlpatterns = [
    path("", views.expense_list, name="expense_list"),
    path("create/", views.expense_create, name="expense_create"),
    path("edit/<int:pk>/", views.expense_update, name="expense_update"),
    path("delete/<int:pk>/", views.expense_delete, name="expense_delete"),
    path("summary/", views.category_summary, name="category_summary"),
    path("export-excel/", views.export_excel, name="export_excel"),
]
