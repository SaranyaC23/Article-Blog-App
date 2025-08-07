from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('read/', views.read, name='read'),
    path('update/<int:sid>/', views.update, name='update'),
    path('delete/<int:sid>/', views.delete_data, name='delete'),

    path('category/create/', views.create_category, name='create_category'),
    path('category/list/', views.category_list, name='category_list'),
    path('history/', views.article_history, name='article_history'),
    path('restore/<int:sid>/', views.restore_article, name='restore_article'),
]
