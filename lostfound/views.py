from django.shortcuts import render, redirect
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import LostItem, FoundItem

def home(request):
    return render(request, 'lostfound/home.html')

class LostItemCreateView(CreateView):
    model = LostItem
    fields = ['title', 'description', 'category', 'location', 'image', 'contact_info', 'date_lost']
    template_name = 'lostfound/report_form.html'
    success_url = reverse_lazy('home')
    extra_context = {'type': 'Lost'}

class FoundItemCreateView(CreateView):
    model = FoundItem
    fields = ['title', 'description', 'category', 'location', 'image', 'contact_info', 'date_found']
    template_name = 'lostfound/report_form.html'
    success_url = reverse_lazy('home')
    extra_context = {'type': 'Found'}

class FoundItemListView(ListView):
    model = FoundItem
    template_name = 'lostfound/found_list.html'
    context_object_name = 'items'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return FoundItem.objects.filter(title__icontains=query)
        return FoundItem.objects.all()

class LostItemListView(ListView):
    model = LostItem
    template_name = 'lostfound/lost_list.html'
    context_object_name = 'items'

    def get_queryset(self):
        query = self.request.GET.get('q')
        if query:
            return LostItem.objects.filter(title__icontains=query)
        return LostItem.objects.all()
