from django.shortcuts import render
from django.http import HttpResponse,  HttpResponseRedirect
from .models import name_pas, Business
import pickle
Text = "Вы ошиблись данными"

def menu(request):
    return render(request, "menu.html")


def reg(request):

    if request.method == "POST":
        import datetime
        try:
            test = HttpResponseRedirect("/")
            name = request.POST.get("name")
            pas = request.POST.get("password")
            name_pas.objects.create(name=name, password=pas)
            test.set_cookie("Name", name)
            test.set_cookie("Password", pas)
            
            g = datetime.datetime.now()
            Business.objects.create(name=name, name_bus="Null", summa=0, change=0, data=g,)
            return test
        except:
                return  render(request, "reg.html", {"text": Text})
    else:
        return render(request, "reg.html")


def login(request):
    if request.method == "POST":
        try:
            test = HttpResponseRedirect("/")
            name = request.POST.get("name")
            pas = request.POST.get("password")
            c =name_pas.objects.get(name=name, password=pas)
            if name in c.name and pas in c.password:
                test.set_cookie("Name", name)
                test.set_cookie("Password", pas)
                return test
        except:
            return  render(request, "log.html", {"text": Text})
    else:
        return render(request, "log.html")



def change(request):
    try:
        v = request.COOKIES["Name"]
        import datetime
        doz = 0
        g = datetime.datetime.now()
        if request.method == "POST":
                v = request.COOKIES["Name"]
                a = Business.objects.filter(name=v)
                last = a.last()
                end = HttpResponseRedirect("/")
                abc = request.POST.get("abc")
                name = request.POST.get("name")
                suma = request.POST.get("change")
                suma = float(suma)
                if abc == "Трата":
                    doz = last.summa - suma 
                    suma = suma *-1
                    Business.objects.create(name=v, name_bus=name, summa=doz, change=suma, data=g,)
                    
                elif abc == "Добавление":
                    name = "NULL"
                    doz = last.summa + suma
                    suma = suma
                    Business.objects.create(name=v,  summa=doz, change=suma, data=g,)
                
                return end
        else:
            tra = ["Продукты", "Техника", "Косметика", "Подарок", "Прочее"]


            return render(request, "change.html", {"tra": tra})
    except KeyError:
        return HttpResponseRedirect("/login")



def view(request):
    try:
        v = request.COOKIES["Name"]
        data = Business.objects.filter(name=v)
        last = data.last()
        

        return render(request, "view.html", {"data": data, "last": last})
    except KeyError:
        return HttpResponseRedirect("/login")
    

def error(request):
    return HttpResponse("ERROR")