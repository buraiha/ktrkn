from django.shortcuts import render
from django.http import HttpResponse
from ktrknadmin.models import Terminal

# Create your views here.
# スケジュール登録 画面表示
def registSchedule(request, fac_id):
    auth_id = request.COOKIES.get('auth_id')

    #端末IDを検索して情報を取得する。
    terminals = Terminal.objects.filter(terminal_id=auth_id).first()
    params = {
        "terminal_id": terminals.terminal_id,
        "user_name": terminals.terminal_user_name,
        "current_host": request._current_scheme_host,
    }

    return render(request, 'ktrkn/registsched.html', params)

# スケジュール登録処理
def registSchedulePOST(request):
    return HttpResponse("登録する。")
