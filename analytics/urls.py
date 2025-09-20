"""
Analytics app URLs.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()

urlpatterns = [
    path('', include(router.urls)),
    path('analytics/dashboard/', views.AnalyticsView.as_view(), name='analytics-dashboard'),
]