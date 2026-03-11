from django.shortcuts import render

from django.shortcuts import render, redirect

from django.contrib import messages

from .models import Student, Candidate, VoteRecord

# Create your views here.
def index(req):
    return render(req,'index.html')




def register(request):
    if request.method == "POST":
        
        name = request.POST.get("name")
        email = request.POST.get("email")
        department = request.POST.get("department")
        scholer = request.POST.get("scholer")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # 1. Password match check
        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("register")

        # 2. Email already exists
        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already registered!")
            return redirect("register")

        # 3. scholer already exists
        if Student.objects.filter(scholer=scholer).exists():
            messages.error(request, "scholer already registered!")
            return redirect("register")

        # 4. Save data
        student = Student(
            name=name,
            email=email,
            department=department,
            scholer=scholer,
            password=password,   # NOTE: Simple save (Fresher level)
        )
        student.save()

        messages.success(request, "Registration Successful! Please Login.")
        return redirect("login")

    return render(request, "register.html")



def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        # Student find
        try:
            student = Student.objects.get(email=email)
        except Student.DoesNotExist:
            messages.error(request, "Email नहीं मिला।")
            return redirect("login")

        # Password Match Check
        if student.password == password:
            messages.success(request, "Login Successful 🎉")
            request.session["student_id"] = student.id   # session create
            return redirect("dashboard")  # अपने dashboard/home पर redirect कर देना
        else:
            messages.error(request, "गलत पासवर्ड ❌")
            return redirect("login")

    return render(request, "login.html")

# def dashboard(req):
#     candidates = Candidate.objects.all()   # database se data fetch
#     return render(req, 'dashboard.html', {"candidates": candidates})

def dashboard(req):

    # 🔥 Session se user_id fetch
    user_id = req.session.get("student_id")

    if not user_id:
        return redirect("login")  # user logged-in न हो तो login page

    # 🔥 User ka data session id se fetch
    user = Student.objects.get(id=user_id)

    # 🔥 Candidates data fetch (database se)
    candidates = Candidate.objects.all()

    return render(req, "dashboard.html", {
        "user": user,
        "candidates": candidates
    })

def Profile(req):

    # 🔥 Session se user_id fetch
    user_id = req.session.get("student_id")

    if not user_id:
        return redirect("login")  # user logged-in न हो तो login page

    # 🔥 User ka data session id se fetch
    student = Student.objects.get(id=user_id)

    # 🔥 Candidates data fetch (database se)
   

    return render(req, "Profile.html", {
        "student": student,
    
    })



def vote(request, id):
    student_id = request.session.get("student_id")
    if not student_id:
        messages.error(request, "पहले login करें।")
        return redirect("login")

    student = Student.objects.get(id=student_id)
    candidate = Candidate.objects.get(id=id)

    # 🔥 Check if student already voted
    if VoteRecord.objects.filter(student=student).exists():
        messages.error(request, "आप पहले ही वोट दे चुके है!")
        return redirect("dashboard")

    # ✔ Save vote
    VoteRecord.objects.create(student=student, candidate=candidate)
    candidate.votes += 1
    candidate.save()

    messages.success(request, f"आपने {candidate.name} को वोट दिया!")
    return redirect("dashboard")

# def vote(req ,id):
#     print(id,"hfejjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj")
#     return redirect(dashboard)

# def result(req):
#     candidates = Candidate.objects.all().order_by('-votes')  # votes descending order
#     return render(req, "result.html", {"candidates": candidates})
    
from django.shortcuts import render
from vote.models import Candidate

def results(request):
    # Candidates data fetch
    candidates = Candidate.objects.all()

    # Prepare data for chart (labels and votes)
    labels = [c.name for c in candidates]
    votes = [c.votes for c in candidates]

    return render(request, "results.html", {
        "candidates": candidates,
        "labels": labels,
        "votes": votes
    })

def logout(req):
    
    # Specific session delete
    if "student_id" in req.session:
        del req.session["student_id"]
    return redirect("index")

    # Ya puri session delete karne ke liye
    # request.session.flush()



    # return redirect("index")
