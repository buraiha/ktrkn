from .models import Terminal

# ユーザ認証
# 戻り値 登録ユーザ分類, terminals内容
# 0: 未登録
# 1: 通常ユーザ
# 2: 管理者
def authUser(terminal_id):
    #端末IDを検索して情報を取得する。
    terminals = Terminal.objects.filter(terminal_id=terminal_id)
    if terminals.count() == 0:
        return 0, None
    else:
        term = terminals.first()
        if term.admin_flg == True:
            return 2, term
        else:
            return 1, term

