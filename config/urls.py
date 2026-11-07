from django.contrib import admin
from django.urls import path, include
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.shortcuts import redirect
from django.views.generic.base import RedirectView
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.decorators import login_not_required
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('activities/', include('activities.urls'), name="activities"),
    path('expenses/', include('expenses.urls'), name="expenses"),
    path('incomes/', include('incomes.urls'), name="incomes"),
    path('accounts/', include('accounts.urls'), name="accounts"),
    # path('__debug__/', include('debug_toolbar.urls'), name="__debug__"),
    path('', RedirectView.as_view(pattern_name="activities_index", permanent=True)),
]
urlpatterns += staticfiles_urlpatterns()

# if settings.DEBUG:
#     urlpatterns += static(
#         settings.STATIC_URL,
#         document_root=settings.STATIC_ROOT,
#         view=login_not_required(serve),  # Exempt static files
#     )
#     urlpatterns += static(
#         settings.MEDIA_URL,
#         document_root=settings.MEDIA_ROOT,
#         view=login_not_required(serve),  # Exempt media files
#     )
