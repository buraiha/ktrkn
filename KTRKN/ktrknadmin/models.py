from django.db import models

# Create your models here.
#場所データ
class Facility(models.Model):
    facility_name = models.CharField(verbose_name = "施設名", unique = True, max_length = 100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

#端末データ = ユーザ扱い
class Terminal(models.Model):
    terminal_id = models.CharField(verbose_name = "端末ID", unique = True, max_length = 36)
    terminal_user_name = models.CharField(verbose_name = "ユーザ名", max_length = 100)
    admin_flg = models.BooleanField(verbose_name = "管理者フラグ", default = False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
