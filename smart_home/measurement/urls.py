from django.urls import path

from measurement.views import SensorView, SensorUpdate

from measurement.views import MeasurementView

urlpatterns = [
    path('sensors/', SensorView.as_view()),
    path('sensors/<int:pk>/', SensorUpdate.as_view()),
    path('measurements/', MeasurementView.as_view()),
]
