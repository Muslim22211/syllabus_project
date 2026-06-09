from django.urls import path

from . import views

app_name = 'syllabus'

urlpatterns = [
    path('', views.SyllabusListView.as_view(), name='list'),
    path('syllabus/add/', views.SyllabusCreateView.as_view(), name='create'),
    path('syllabus/<int:pk>/', views.SyllabusDetailView.as_view(), name='detail'),
    path('syllabus/<int:pk>/edit/', views.SyllabusUpdateView.as_view(), name='update'),
    path('syllabus/<int:pk>/delete/', views.SyllabusDeleteView.as_view(), name='delete'),
    path('syllabus/<int:syllabus_id>/topics/add/', views.topic_create, name='topic_create'),
    path('topics/<int:pk>/edit/', views.topic_update, name='topic_update'),
    path('topics/<int:pk>/delete/', views.TopicDeleteView.as_view(), name='topic_delete'),
]
