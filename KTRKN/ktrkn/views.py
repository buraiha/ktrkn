from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
# スケジュール登録 画面表示
def registSchedule(request, fac_id):

    params = {}

    return render(request, 'ktrkn/registsched.html', params)

# スケジュール登録処理
def registSchedulePOST(request):
    return HttpResponse("登録する。")
