from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('report/lost/', views.LostItemCreateView.as_view(), name='report_lost'),
    path('report/found/', views.FoundItemCreateView.as_view(), name='report_found'),
    path('found/', views.FoundItemListView.as_view(), name='found_list'),
    path('lost/', views.LostItemListView.as_view(), name='lost_list'),
]
