from django.db import models
from ktrknadmin.models import Facility
from ktrknadmin.models import Terminal

# Create your models here.
#いくかも予定データ
class Schedule(models.Model):
    scheduled_date = models.DateTimeField(verbose_name = "予定日", null = True)
    terminal = models.ForeignKey(Facility, on_delete=models.PROTECT, verbose_name = "端末", null = False)
    #ステータス 0 or none = 行かない, 1 = 行くかも
    status = models.IntegerField(verbose_name = "ステータス", default = 0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

#チェックインデータ

class Checkin(models.Model):
    checkin_date = models.DateTimeField(verbose_name = "チェックイン日", null = True)
    terminal = models.ForeignKey(Facility, on_delete=models.PROTECT, verbose_name = "端末", null = False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
