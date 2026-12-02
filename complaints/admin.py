from django.contrib import admin
from .models import Profile, Complaint, ComplaintUpdate


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "role",
    )

    list_filter = (
        "role",
    )

    search_fields = (
        "user__username",
    )


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "location",
        "priority",
        "status",
        "assigned_staff",
        "created_at",
    )

    list_filter = (
        "priority",
        "status",
        "assigned_staff",
        "created_at",
    )

    search_fields = (
        "title",
        "description",
        "location",
        "assigned_staff",
    )

    ordering = ("-created_at",)


@admin.register(ComplaintUpdate)
class ComplaintUpdateAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "complaint",
        "status",
        "assigned_staff",
        "updated_at",
    )

    list_filter = (
        "status",
        "assigned_staff",
    )

    search_fields = (
        "complaint__title",
        "note",
        "assigned_staff",
    )

    ordering = ("-updated_at",)