from django.http import HttpResponse
from django.shortcuts import render
from General.models import ContactModel,ReviewModel,VisaModel,LoginModel

# Create your views here.
def dashboard(request):
    if request.session.has_key("aid"):
        return render(request, "dashboard.html")
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")


def mgmt(request):
    if request.session.has_key("aid"):
      data=ContactModel.objects.all()
      return render(request,"mgmt.html",{'data':data})
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")

def member_details(request):
    if request.session.has_key("aid"):
      data = VisaModel.objects.all()
      return render(request,"member details.html",{'data':data})
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")


def response_management(request):
    if request.session.has_key("aid"):
      return render(request,"response management.html")
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")


def send_sms(request):
    if request.session.has_key("aid"):
      return render(request,"send sms.html")
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")


def suggestion_mgmt(request):
    if request.session.has_key("aid"):
        data = ReviewModel.objects.all()
        return render(request, "suggestion mgmt.html", {'data': data})
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")

def enquiry_mgmt(request):
    if request.session.has_key("aid"):
       data=ContactModel.objects.all()
       return render(request,"enquiry management.html", {'data':data})
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")


def change_pass(request):
    if request.session.has_key("aid"):
      return render(request,"change pass.html")
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")



def log(request):
    if request.session.has_key("aid"):
      del request.session["aid"]
      return HttpResponse("<script>alert('Logout');window.location.href='/login'</script>")
    else:
        return HttpResponse("<script>alert('First Login');window.location.href='/login'</script>")

def changePassCode(request):
    if request.method=="POST":
        npass=request.POST.get("npass")
        cpass=request.POST.get("cpass")
        if(npass==cpass):
            ad=request.session["aid"]
            lg=LoginModel.objects.get(aid=ad)
            lg.passwd=npass
            lg.save()
            return HttpResponse("<script>alert('Password Changed Successfully');window.location.href='/login'</script>")
    else:
        return HttpResponse("<script>alert('Password not Changed Plz Confirm Password ');window.location.href='/login'</script>")


