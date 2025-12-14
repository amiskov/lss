from django.contrib import admin
from django.urls import path, include
from django.contrib.staticfiles.urls import staticfiles_urlpatterns


urlpatterns = [
    path('admin/', admin.site.urls),
    path('activities/', include('activities.urls'), name="activities"),
    path('expenses/', include('expenses.urls'), name="expenses"),
    path('incomes/', include('incomes.urls'), name="incomes"),
    path('accounts/', include('accounts.urls'), name="accounts"),
    path('__debug__/', include('debug_toolbar.urls'), name="__debug__"),
] + staticfiles_urlpatterns()
