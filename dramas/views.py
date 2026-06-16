
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .forms import DramaForm
from .models import Drama


class DramaListView(ListView):
    model = Drama
    template_name = 'dramas/drama_list.html'
    context_object_name = 'dramas'

    def get_queryset(self):

        queryset = Drama.objects.all()

        search = self.request.GET.get('q')

        if search:
            queryset = queryset.filter(
                title__icontains=search
            )

        status = self.request.GET.get('status')

        if status:
            queryset = queryset.filter(
                status=status
            )

        sort = self.request.GET.get('sort')

        if sort == 'rating':
            queryset = queryset.order_by('-rating')

        elif sort == 'title':
            queryset = queryset.order_by('title')

        elif sort == 'date':
            queryset = queryset.order_by('-created_at')

        return queryset


class DramaDetailView(DetailView):
    model = Drama
    template_name = 'dramas/drama_detail.html'


class DramaCreateView(CreateView):
    model = Drama
    form_class = DramaForm
    template_name = 'dramas/drama_form.html'
    success_url = reverse_lazy('drama_list')


class DramaUpdateView(UpdateView):
    model = Drama
    form_class = DramaForm
    template_name = 'dramas/drama_form.html'
    success_url = reverse_lazy('drama_list')


class DramaDeleteView(DeleteView):
    model = Drama
    template_name = 'dramas/drama_confirm_delete.html'
    success_url = reverse_lazy('drama_list')