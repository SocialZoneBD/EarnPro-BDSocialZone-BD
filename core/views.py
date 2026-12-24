from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.utils import timezone
from .models import Job, JobSubmission, ServiceListing, WalletTransaction, WithdrawalRequest
from .forms import JobSubmissionForm, WithdrawalForm

def home(request):
    return render(request, "home.html", {"jobs": Job.objects.filter(is_active=True)[:6]})

@login_required
def dashboard(request):
    credits = WalletTransaction.objects.filter(user=request.user, transaction_type="credit").aggregate(v=Sum("amount"))["v"] or 0
    debits = WalletTransaction.objects.filter(user=request.user, transaction_type="debit").aggregate(v=Sum("amount"))["v"] or 0
    submissions = JobSubmission.objects.filter(user=request.user).order_by("-submitted_at")[:8]
    return render(request, "dashboard.html", {"balance": credits-debits, "submissions": submissions})

def jobs(request):
    selected = request.GET.get("type")
    qs = Job.objects.filter(is_active=True)
    if selected:
        qs = qs.filter(job_type=selected)
    return render(request, "jobs.html", {"jobs": qs, "types": Job.TYPES, "selected": selected})

@login_required
def submit_job(request, job_id):
    job = get_object_or_404(Job, id=job_id, is_active=True)
    if JobSubmission.objects.filter(user=request.user, job=job, status__in=["pending", "approved"]).exists():
        messages.info(request, "You already submitted this job.")
        return redirect("dashboard")
    form = JobSubmissionForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        submission = form.save(commit=False)
        submission.user, submission.job = request.user, job
        submission.save()
        messages.success(request, "Submission received. Admin review is pending.")
        return redirect("dashboard")
    return render(request, "submit_job.html", {"job": job, "form": form})

def services(request):
    return render(request, "services.html", {"services": ServiceListing.objects.filter(is_active=True)})

@login_required
def leaderboard(request):
    rows = []
    users = WalletTransaction.objects.filter(transaction_type="credit").values("user__username").annotate(total=Sum("amount")).order_by("-total")[:20]
    return render(request, "leaderboard.html", {"rows": users})

@login_required
def withdraw(request):
    form = WithdrawalForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        credits = WalletTransaction.objects.filter(user=request.user, transaction_type="credit").aggregate(v=Sum("amount"))["v"] or 0
        debits = WalletTransaction.objects.filter(user=request.user, transaction_type="debit").aggregate(v=Sum("amount"))["v"] or 0
        amount = form.cleaned_data["amount"]
        if amount <= 0 or amount > credits - debits:
            form.add_error("amount", "Insufficient balance or invalid amount.")
        else:
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, "Withdrawal request sent for admin review.")
            return redirect("dashboard")
    return render(request, "form.html", {"form": form, "heading": "Request withdrawal"})

def register(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("dashboard")
    return render(request, "form.html", {"form": form, "heading": "Create account"})

def login_view(request):
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect("dashboard")
    return render(request, "form.html", {"form": form, "heading": "Login"})

def logout_view(request):
    logout(request)
    return redirect("home")
