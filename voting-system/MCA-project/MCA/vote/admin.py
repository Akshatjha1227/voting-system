from django.contrib import admin
from vote.models import Student

class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "department", "scholer")
    search_fields = ("name", "email", "scholer")
    list_filter = ("department",)

admin.site.register(Student, StudentAdmin)



from .models import Candidate

class CandidateAdmin(admin.ModelAdmin):
    list_display = ("name", "department", "votes")
    search_fields = ("name", "department")
    list_filter = ("department",)

admin.site.register(Candidate, CandidateAdmin)
