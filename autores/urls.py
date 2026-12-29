from django.urls import path
from autores import views

urlpatterns = [
    # path('author_list/', views.AuthorListView.as_view(), name='author_list'),
    # path('author_list_filter/', views.author_list_filter, name='author_list_filter'),
    # path('author_list_filter2/', views.author_list_filter2, name='author_list_filter2'),
    # path('author_list_filter3/', views.author_list_filter3, name='author_list_filter3'),
    path('author_list_filter4/', views.AuthorListViewFilter.as_view(), name='author_list_filter4'),
    path('author_create/',          views.AuthorCreateView.as_view(), name='author_create'),
    path('author_update/<int:pk>/', views.AuthorUpdateView.as_view(), name='author_update'),
    path('author_delete/<int:pk>/', views.AuthorDeleteView.as_view(), name='author_delete'),
    path("load_cities/", views.load_cities, name="load_cities"),
    path('book_list/', views.BookListView.as_view(), name='book_list'),
    path('book_create/', views.BookCreateView.as_view(), name='book_create'),
    path('book_update/<int:pk>/', views.BookUpdateView.as_view(), name='book_update'),
    path('book_delete/<int:pk>/', views.BookDeleteView.as_view(), name='book_delete'),
]  