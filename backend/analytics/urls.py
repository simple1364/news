from django.urls import path
from .views import sales_statistics, user_preference_analysis, dashboard_summary

urlpatterns = [
    path('sales/', sales_statistics, name='sales_statistics'),
    path('preferences/', user_preference_analysis, name='user_preferences'),
    path('dashboard/', dashboard_summary, name='dashboard_summary'),
]






