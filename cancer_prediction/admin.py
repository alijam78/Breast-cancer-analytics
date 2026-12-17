
from django.contrib import admin
from .models import PatientRecord, Project


@admin.register(PatientRecord)
class PatientRecordAdmin(admin.ModelAdmin):
    list_display = (
        'patient_name',
        'age',
        'gender',
        'result',
        'created_at'
    )
    list_filter = ('result', 'gender')
    search_fields = ('patient_name',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'status',
        'created_at'
    )
    list_filter = ('status',)
    search_fields = ('name', 'description')
