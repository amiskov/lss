from __future__ import annotations
from datetime import date, timedelta

from humanize import precisedelta

from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils import timezone
from django.urls import reverse


class Activity(models.Model):
    name = models.CharField(max_length=512)

    class Meta:
        verbose_name_plural = _("Activities")

    class Type(models.TextChoices):
        GOOD = "good", _('Good')
        BAD = "bad", _('Bad')
        NECESSARY = "necessary", _('Necessary')

    activity_type = models.CharField(
        max_length=56,
        choices=Type.choices,
        default=Type.NECESSARY,
    )

    def get_css_class(self):
        return f'activity-type_{self.activity_type}'

    def get_absolute_url(self):
        return reverse("activity_detail", args=[str(self.id)])

    def __str__(self):
        return self.name


class Tag(models.Model):
    name = models.CharField(max_length=512)

    class Meta:
        verbose_name_plural = _("Tags")

    def __str__(self):
        return self.name


class ActedActivity(models.Model):
    started = models.DateTimeField('action started')
    finished = models.DateTimeField('action finished')
    activity = models.ForeignKey(Activity, on_delete=models.RESTRICT)
    note = models.CharField(max_length=1024, null=True, blank=True)
    tag = models.ManyToManyField(Tag, null=True, blank=True)

    def get_absolute_url(self):
        return reverse("edit_acted_activity", kwargs={"pk": self.pk})

    @property
    def activity_type(self) -> str:
        return self.activity.activity_type

    @property
    def activity_name(self) -> str:
        return self.activity.name

    @property
    def duration(self) -> timedelta:
        return self.finished - self.started

    @property
    def duration_for_humans(self) -> str:
        return precisedelta(
            self.duration,
            minimum_unit="minutes", format="%0.0f"
        )

    @staticmethod
    def add(activity_id: str) -> ActedActivity:
        activity = Activity.objects.get(id=activity_id)
        prev_acted = ActedActivity.objects.last()

        started = timezone.now()
        if prev_acted and \
                (timezone.now() - prev_acted.finished < timedelta(days=1)):
            started = prev_acted.finished

        acted_activity = ActedActivity(
            started=started,
            finished=timezone.now(),
            activity=activity)
        acted_activity.save()
        return acted_activity

    @staticmethod
    def get_acted_for_day(day: date):
        acted = ActedActivity.objects.filter(
            finished__year=day.year,
            finished__month=day.month,
            finished__day=day.day,
            # only today after 5 AM:
            # finished__hour__gte=5,
        ).order_by('-finished').prefetch_related('tag')
        return (day, acted)

    class Meta:
        verbose_name_plural = _("Acted Activities")

    def __str__(self) -> str:
        return self.activity.name + ", " + \
            self.started.strftime("%y-%m-%d %H:%M") + "-" + \
            self.finished.strftime("%y-%m-%d %H:%M")
