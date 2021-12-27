from django.shortcuts import render
from django.http import HttpResponse
import datetime as dt
import locale
from .models import Schedule
from .models import Checkin
from ktrknadmin.common import authUser
from ktrknadmin.models import Facility


# Create your views here.

#メインメニュー
def mainMenu(request):
    #管理者認証 始まり
    authresult = authUser(request.COOKIES.get('auth_id'))
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    #管理者認証 終わり

    #cookieの期限を伸ばす。


    params = {
        'authresult': authresult[1],
    }
    response = render(request, 'ktrkn/mainmenu.html', params)
    max_age = 60 * 60 * 24 * 365
    response.set_cookie('auth_id', request.COOKIES.get('auth_id'), max_age = max_age)
    return response


# スケジュール登録 画面表示
def registSchedule(request, fac_id):
    #管理者認証 始まり
    authresult = authUser(request.COOKIES.get('auth_id'))
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    #管理者認証 終わり

    #今日明日明後日の日付を取得する。
    locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')
    today = dt.date.today()
    tomorrow = today + dt.timedelta(days=1)
    asatte = today + dt.timedelta(days=2)

    #認証時に取得した端末情報を画面に渡す。
    params = {
        "terminal_id": authresult[1].terminal_id,
        "user_name": authresult[1].terminal_user_name,
        "current_host": request._current_scheme_host,
        "today": today,
        "tomorrow": tomorrow,
        "asatte": asatte,
    }

    return render(request, 'ktrkn/registsched.html', params)

# スケジュール登録処理
def registSchedulePOST(request):
    terminal_id = request.POST.get('terminal_id')
    print(request.POST)
    #登録する。
    sc = Schedule()
    sc.scheduled_date = request.POST.get('schedule')
    sc.terminal_id = terminal_id
    sc.save()

    return render(request, 'ktrkn/registered.html')

# スケジュール　確認処理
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
    #管理者認証 始まり
    authresult = authUser(request.COOKIES.get('auth_id'))
    if authresult[0] == 0:
        return HttpResponse("あなたは登録ユーザではありません") # 未登録ユーザは弾く
    #管理者認証 終わり

    locale.setlocale(locale.LC_TIME, 'ja_JP.UTF-8')
    today = dt.date.today()
    #Checkinに追加する。
    fac = Facility.objects.get(id=fac_id)
    ci = Checkin()
    ci.checkin_date = today
    ci.facility = fac
    ci.terminal_id = authresult[1].terminal_id
    ci.save()
    
    params = {
        "facility": fac,
    }

    return render(request, 'ktrkn/checkined.html', params)
