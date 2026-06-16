from django.urls import path

from .views import (
    DramaListView,
    DramaDetailView,
    DramaCreateView,
    DramaUpdateView,
    DramaDeleteView
)

urlpatterns = [
    path('', DramaListView.as_view(), name='drama_list'),

    path(
        'drama/<int:pk>/',
        DramaDetailView.as_view(),
        name='drama_detail'
    ),

    path(
        'create/',
        DramaCreateView.as_view(),
        name='drama_create'
    ),

    path(
        'update/<int:pk>/',
        DramaUpdateView.as_view(),
        name='drama_update'
    ),

    path(
        'delete/<int:pk>/',
        DramaDeleteView.as_view(),
        name='drama_delete'
    ),
]