from django.urls import path
from .views import Step1View, Step2View, Step3View

urlpatterns = [
    path('step1/', Step1View.as_view(), name="step1"),
    path('step2/', Step2View.as_view(), name="step2"),
    path('step3/', Step3View.as_view(), name="step3"),
]
