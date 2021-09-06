from django.shortcuts import render
from django.http import HttpResponse
from ktrknadmin.models import Terminal
import datetime as dt
import locale
from .models import Schedule
from .models import Checkin
from ktrknadmin.common import authUser


# Create your views here.

#メインメニュー
def mainMenu(request):
    #端末チェック
    auth_id = request.COOKIES.get('auth_id')
    print(auth_id)
    result = authUser(auth_id)
    if result[0] != 0:
        return HttpResponse("あなたは登録ユーザではありません。")
    #端末チェック終わり

    params = {
        'username': result[1].first().terminal_user_name,
    }
    return render(request, 'ktrkn/mainmenu.html', params)

# スケジュール登録 画面表示
def registSchedule(request, fac_id):
    auth_id = request.COOKIES.get('auth_id')

    #今日明日明後日の日付を取得する。
    locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')
    today = dt.date.today()
    tomorrow = today + dt.timedelta(days=1)
    asatte = today + dt.timedelta(days=2)

    #端末IDを検索して情報を取得する。
    terminals = Terminal.objects.filter(terminal_id=auth_id).first()
    params = {
        "terminal_id": terminals.terminal_id,
        "user_name": terminals.terminal_user_name,
        "current_host": request._current_scheme_host,
        "today": today,
        "tomorrow": tomorrow,
        "asatte": asatte,

    }

    return render(request, 'ktrkn/registsched.html', params)

# スケジュール登録処理
def registSchedulePOST(request):
    terminal_id = request.POST.get('terminal_id')

    #登録する。
    sc = Schedule()
    sc.scheduled_date = request.POST.get('scheduledday')
    sc.terminal_id = terminal_id
    sc.save()

    return render(request, 'ktrkn/registered.html')

# スケジュール　かくにん処理
def show(request):
    locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')
    today = dt.date.today()
    tomorrow = today + dt.timedelta(days=1)
    asatte = today + dt.timedelta(days=2)

    cnt_checkin = 0
    cnt_today = 0
    cnt_tomorrow = 0
    cnt_asatte = 0

    #今、いる人確認
    cnt_checkin = Checkin.objects.filter(checkin_date=today).count()
    #今日、行こうかな?の人
    cnt_today = Schedule.objects.filter(scheduled_date=today).count()
    #明日来る人確認
    cnt_tomorrow = Schedule.objects.filter(scheduled_date=tomorrow).count()
    #明後日くる人データ
    cnt_asatte = Schedule.objects.filter(scheduled_date=asatte).count()



    params = {
        "now_cnt": cnt_checkin,
        "today_cnt": cnt_today,
        "tomorrow_cnt": cnt_tomorrow,
        "asatte_cnt":cnt_asatte,
        "today": today,
        "tomorrow": tomorrow,
        "asatte": asatte,
        
    }

    return render(request, 'ktrkn/show.html', params)

def checkin(request, fac_id):
    auth_id = request.COOKIES.get('auth_id')

    locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')
    today = dt.date.today()

    #Checkinに追加する。
    ci = Checkin()
    ci.checkin_date = today
    ci.terminal_id = auth_id
    ci.save()


    return render(request, 'ktrkn/checkined.html')
