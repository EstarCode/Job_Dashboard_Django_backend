from django.urls import path
from job_board.views import Index, JobDetail

urlpatterns = [
    path('', Index, name='home'),
    path('detail/<int:pk>/', JobDetail, name='job_detail'),
]
