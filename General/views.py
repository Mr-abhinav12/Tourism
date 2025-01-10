from django.http import HttpResponse
from django.shortcuts import render
from .models import ContactModel,LoginModel,ReviewModel,VisaModel

# Create your views here.
def index(request):
    return render(request, "index.html")

def contact(request):
    return render(request, "contact us.html")

def visa(request):
    return render(request, "visapolicy.html")

def road(request):
    return render(request, "road.html")

def train(request):
    return render(request, "train.html")

def flight(request):
    return render(request, "flight.html")

def regions(request):
    return render(request,"regions.html")

def foreign(request):
    return render(request,"Forign.html")

def besttime(request):
    return render(request,"best time.html")

def login(request):
    return render(request,"login.html")

def review(request):
    return render(request,"Feedback.html")

def SaveContact(request):
    if request.method=="POST":
        name=request.POST.get("name")
        mob=request.POST.get("mob")
        email=request.POST.get("email")
        query=request.POST.get("query")
        data=ContactModel(name=name,mob=mob,email=email,query=query)
        data.save()
        return HttpResponse("<script>alert('Thanks for Contact Us!');window.location.href='/contact'</script>")

    else:
        return HttpResponse("<script>alert('Sorry Your Contact is not Saved!');window.location.href='/contact'</script>")

def logindata(request):
  try:
    if request.method=="POST":
        aid=request.POST.get("aid")
        passwd=request.POST.get("passwd")
        lg=LoginModel.objects.get(aid=aid)
        if lg.passwd==passwd and lg.aid==aid:
            request.session["aid"]=aid
            return HttpResponse("<script>alert('Login Successfully');window.location.href='/dashboard'</script>")
        else:
            return HttpResponse("<script>alert('Invalid User ID or Password');window.location.href='/login'</script>")

  except LoginModel.DoesNotExist:
      return HttpResponse("<script>alert('Invalid Userid or Password');window.location.href='/login'</script>")


def reviewCode(request):
    if request.method=="POST":
        name=request.POST.get("name")
        profile=request.FILES.get("pic")
        star = request.POST.get("star")
        comment = request.POST.get("comment")
        data=ReviewModel(name=name,profile=profile,star=star,comments=comment)
        data.save()
        return HttpResponse("<script>alert('Thanks for Reviews');window.location.href='/feedback'</script>")
    else:
        return HttpResponse("<script>alert('Something went Wrong');window.location.href='/feedback'</script>")

def VisaDetails(request):
    if request.method=="POST":
        select=request.POST.get('select')
        peoplenumber=request.POST.get("peoplenumber")
        arrivals=request.POST.get("arrivals")
        adhar=request.POST.get("adhar")
        details = request.POST.get("details")
        type = request.POST.get("type")
        data=VisaModel(select=select,peoplenumber=peoplenumber,arrivals=arrivals,adhar=adhar,details=details,type=type)
        data.save()
        return HttpResponse("<script>alert('Thanks for Applying Visa!');window.location.href='/visapolicy'</script>")

    else:
        return HttpResponse("<script>alert('Sorry Your Visa Details is not Saved!');window.location.href='/visapolicy'</script>")
