from django.urls import path

from django.contrib.auth.decorators import login_required

from . import views

urlpatterns = [
                  # Activities
                  path('', login_required(views.ActivitiesListView.as_view()), name='activities_list'),
                  path('<int:pk>', login_required(views.ActivityDetailView.as_view()), name='activity_detail'),
                  path('<int:pk>/edit/', login_required(views.ActivityUpdateView.as_view()), name='activity_update'),

                  path('activities/form/', views.add_activity_form, name='add_activity'),
                  path('activities/add_button/', views.add_activity_button, name='add_activity_button'),
                  path('activities/add/', views.add_acted_activity, name='add_acted_activity'),

                  # Acted Activities
                  path('', views.index, name='index'),
                  path('<pk>/edit/',
                       views.ActedUpdateView.as_view(),
                       name='edit_acted_activity'),
                  path('<int:actedactivity_id>/remove/',
                       views.remove_acted_activity,
                       name='remove_acted_activity'),

                  # Acted Activity Time
                  path('<pk>/show_time',
                       views.show_time,
                       name='show_time'),
                  path('<pk>/change_time',
                       views.change_time,
                       name='change_time_form'),
              ]
