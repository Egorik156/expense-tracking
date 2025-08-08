from django.urls import path, include, re_path
from hello import views

urlpatterns= [
    path("", views.menu),
    path('reg', views.reg),
    path("login", views.login),
    path("change", views.change),
    path("view", views.view),
    re_path(r".", views.error)
]

