- 用途: 
- on MS-Azure
- サーバ名: sv003.yorozu-sys.net
- すでにpython3 3.6.9入ってる。

# ソースリポジトリ
``` bash
ssh://gitrepos@git.yorozu-sy.net/home/gitrepos/products/ktrkn
```

# ともだちきてるかなシステム
## サーバ名 DNS CNAME設定
```
ktrkn.yorozu-sys.net
```

# let's encrypt証明書を取得
```bash
sudo certbot certonly --standalone -d ktrkn.yorozu-sys.net -m tf@yorozu-sys.net --agree-tos -n
```


# ともだちいるかなシステムdjango環境整備
/home/ubuntuの下に
[本番環境]
KTRKN

[テスト環境]
KTRKN_TEST

を作成。

#djangoのベストプラクティスっぽいディレクトリ構成にする。

``` bash
mkdir KTRKN
cd KTRKN
django-admin startproject config .
#普通にdjango-admin startproject [pjname] してしまうと、pjnameというディレクトリができてしまうので、configを大元のモジュールとしてカレントディレクトリに作成する
python manage.py runserver 0.0.0.0:8080
#これで普通に動く
#uwsgiで動かす場合
cd KTRKN
uwsgi --http :8010 --module config.wsgi --chdir . > /dev/null &
#これで普通に動く。シェルスクリプトにしておこう。

# OGIMSを真似して、systemdの設定行っとけ。
django config の　ALLOWED_HOSTS = ["*"]
しておかないと他サーバからアクセスできないよ。
```

