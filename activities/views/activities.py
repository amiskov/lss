from django.contrib.auth.mixins import LoginRequiredMixin

from django.shortcuts import render
from django.urls import reverse

from ..forms import ActivityForm
from ..models import Activity
from django.views import generic


class ActivitiesListView(generic.ListView, LoginRequiredMixin):
    model = Activity
    template_name = "activities/activities_list.html"
    # template_name = "activities/_partials/activities_list.html"
    context_object_name = "activities"

    # def get_queryset(self):
    #     return Activity.objects.order_by('activity_type')


class ActivityDetailView(generic.DetailView):
    model = Activity
    context_object_name = 'activity'
    template_name = "activities/activity_detail.html"


class ActivityUpdateView(generic.UpdateView):
    model = Activity
    prefix = 'activity'
    fields = ["name", "activity_type"]
    context_object_name = 'activity'

    # template_name = "activities/activity_update.html"

    def get_success_url(self):
        return reverse('activities_index')


def add_activity_button(request):
    """Отрисует кнопку с + для добавления активности."""
    return render(request, 'activities/_partials/add_activity_button.html')


def add_activity_form(request):
    form = None
    if request.method == "GET":
        if request.GET.get('form') == '1':
            form = ActivityForm

    elif request.method == 'POST':
        form = ActivityForm(request.POST or None)
        from pprint import pprint
        pprint(form.__dict__)

        if form.is_valid():
            _ = form.save()
            form = None

    return render(request,
                  'activities/_partials/activities_list.html',
                  {
                      'activities': Activity.objects.order_by('activity_type'),
                      'form': form,
                  },
                  status=200)
