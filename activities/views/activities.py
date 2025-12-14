from django.shortcuts import render

from ..forms import ActivityForm
from ..models import Activity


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
