from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .models import Complaint, ComplaintUpdate, Profile


def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(
        request,
        "registration/login.html"
    )


def logout_view(request):

    logout(request)

    return redirect("home")


def signup_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]

        if password != confirm_password:

            messages.error(
                request,
                "Passwords do not match."
            )

            return render(
                request,
                "registration/signup.html"
            )

        if User.objects.filter(username=username).exists():

            messages.error(
                request,
                "Username already exists."
            )

            return render(
                request,
                "registration/signup.html"
            )

        if User.objects.filter(email=email).exists():

            messages.error(
                request,
                "An account with this email already exists."
            )

            return render(
                request,
                "registration/signup.html"
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Profile.objects.create(
            user=user,
            role="Student"
        )

        messages.success(
            request,
            "Account created successfully! Please login."
        )

        return redirect("login")

    return render(
        request,
        "registration/signup.html"
    )


def home(request):

    return render(
        request,
        "complaints/home.html"
    )

@login_required
def create_complaint(request):

    if request.method == "POST":

        complaint = Complaint.objects.create(
            student=request.user,
            title=request.POST["title"],
            description=request.POST["description"],
            location=request.POST["location"],
            priority=request.POST["priority"],
        )

        ComplaintUpdate.objects.create(
            complaint=complaint,
            status=complaint.status,
            assigned_staff=complaint.assigned_staff,
            note="Complaint created",
        )

        complaint_id = f"CF-{complaint.id:05d}"

        messages.success(
            request,
            f"Complaint submitted successfully! Your Complaint ID is {complaint_id}."
        )

        return redirect("home")

    return render(
        request,
        "complaints/create_complaint.html"
    )


def complaint_list(request):

    complaints = Complaint.objects.all().order_by("-created_at")

    search = request.GET.get("search", "").strip()

    if search:

        if search.upper().startswith("CF-"):

            search_id = search.upper().replace("CF-", "").strip()

            if search_id.isdigit():

                complaints = complaints.filter(
                    id=int(search_id)
                )

            else:

                complaints = Complaint.objects.none()

        elif search.isdigit():

            complaints = complaints.filter(
                id=int(search)
            )

        else:

            complaints = complaints.filter(
                title__icontains=search
            ) | complaints.filter(
                location__icontains=search
            )

    return render(
        request,
        "complaints/complaint_list.html",
        {
            "complaints": complaints,
            "search": search,
        }
    )


def dashboard(request):

    role = get_user_role(request)

    if role == "Student":
        return redirect("complaint_list")

    selected_status = request.GET.get("status", "")
    selected_priority = request.GET.get("priority", "")

    all_complaints = Complaint.objects.all().order_by("-created_at")

    if selected_status:

        all_complaints = all_complaints.filter(
            status=selected_status
        )

    if selected_priority:

        all_complaints = all_complaints.filter(
            priority=selected_priority
        )

    total_complaints = Complaint.objects.count()

    pending_complaints = Complaint.objects.filter(
        status="Pending"
    ).count()

    in_progress_complaints = Complaint.objects.filter(
        status="In Progress"
    ).count()

    resolved_complaints = Complaint.objects.filter(
        status="Resolved"
    ).count()

    low_priority = Complaint.objects.filter(
        priority="Low"
    ).count()

    normal_priority = Complaint.objects.filter(
        priority="Normal"
    ).count()

    high_priority = Complaint.objects.filter(
        priority="High"
    ).count()

    urgent_priority = Complaint.objects.filter(
        priority="Urgent"
    ).count()

    recent_complaints = all_complaints[:5]

    return render(
        request,
        "complaints/dashboard.html",
        {
            "total_complaints": total_complaints,
            "pending_complaints": pending_complaints,
            "in_progress_complaints": in_progress_complaints,
            "resolved_complaints": resolved_complaints,
            "low_priority": low_priority,
            "normal_priority": normal_priority,
            "high_priority": high_priority,
            "urgent_priority": urgent_priority,
            "recent_complaints": recent_complaints,
            "selected_status": selected_status,
            "selected_priority": selected_priority,
        }
    )


def complaint_detail(request, complaint_id):

    complaint = Complaint.objects.get(
        id=complaint_id
    )

    updates = complaint.updates.all().order_by(
        "-updated_at"
    )

    return render(
        request,
        "complaints/complaint_detail.html",
        {
            "complaint": complaint,
            "updates": updates,
        }
    )


def edit_complaint(request, complaint_id):

    role = get_user_role(request)

    if role not in ["Staff", "Admin"]:
        return redirect("complaint_list")

    complaint = Complaint.objects.get(
        id=complaint_id
    )

    if request.method == "POST":

        old_status = complaint.status
        old_staff = complaint.assigned_staff

        complaint.priority = request.POST["priority"]
        complaint.status = request.POST["status"]
        complaint.assigned_staff = request.POST["assigned_staff"]

        complaint.save()

        if (
            old_status != complaint.status
            or old_staff != complaint.assigned_staff
        ):

            ComplaintUpdate.objects.create(
                complaint=complaint,
                status=complaint.status,
                assigned_staff=complaint.assigned_staff,
                note="Complaint updated",
            )

        return redirect(
            "complaint_detail",
            complaint_id=complaint.id
        )

    return render(
        request,
        "complaints/edit_complaint.html",
        {
            "complaint": complaint,
        }
    )


def get_user_role(request):

    if not request.user.is_authenticated:
        return None

    profile = Profile.objects.get(
        user=request.user
    )

    return profile.role