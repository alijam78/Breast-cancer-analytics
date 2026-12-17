
import os
import joblib

from django.shortcuts import render, redirect, get_object_or_404

from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required

from .models import PatientRecord, Project
from .forms import ProjectForm


# Get project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# Load machine learning model
MODEL_PATH = os.path.join(
    BASE_DIR,
    'machine_learning',
    'breast_cancer_model.pkl'
)

model = joblib.load(MODEL_PATH)


# Homepage with live analytics
# Homepage with live analytics
def home(request):

    total = PatientRecord.objects.count()
    benign = PatientRecord.objects.filter(result='Benign').count()
    malignant = PatientRecord.objects.filter(result='Malignant').count()

    benign_percentage = (benign / total * 100) if total else 0
    malignant_percentage = (malignant / total * 100) if total else 0

    context = {
        'total': total,
        'benign': benign,
        'malignant': malignant,
        'benign_percentage': round(benign_percentage, 1),
        'malignant_percentage': round(malignant_percentage, 1),
    }

    print("HOMEPAGE ANALYTICS:", context)

    return render(request, 'home.html', context)


# Prediction History
def history(request):

    records = PatientRecord.objects.all()

    total = records.count()
    benign = records.filter(result='Benign').count()
    malignant = records.filter(result='Malignant').count()

    benign_percentage = (benign / total * 100) if total else 0
    malignant_percentage = (malignant / total * 100) if total else 0

    return render(request, 'history.html', {
        'history': records,
        'total': total,
        'benign': benign,
        'malignant': malignant,
        'benign_percentage': round(benign_percentage, 1),
        'malignant_percentage': round(malignant_percentage, 1),
    })


# Prediction page
def predict(request):

    if request.method == 'POST':
        try:
            # Patient information
            patient_name = request.POST['patient_name'].strip()
            age = int(request.POST['age'])
            gender = request.POST['gender']

            if not patient_name:
                raise ValueError

            if not 1 <= age <= 120:
                raise ValueError

            if gender not in ['Male', 'Female', 'Other']:
                raise ValueError

            # Tumour measurements
            features = [
                float(request.POST['radius']),
                float(request.POST['texture']),
                float(request.POST['perimeter']),
                float(request.POST['area']),
                float(request.POST['smoothness']),
                float(request.POST['compactness']),
                float(request.POST['concavity']),
                float(request.POST['concave_points']),
                float(request.POST['symmetry']),
                float(request.POST['fractal_dimension'])
            ]

            limits = [
                (6, 29),
                (9, 40),
                (43, 190),
                (140, 2510),
                (0.05, 0.17),
                (0.01, 0.35),
                (0, 0.43),
                (0, 0.20),
                (0.10, 0.30),
                (0.04, 0.10)
            ]

            # Validate measurements
            for value, (minimum, maximum) in zip(features, limits):
                if not minimum <= value <= maximum:
                    return render(request, 'prediction.html', {
                        'error': 'One or more measurements are outside the allowed ranges.'
                    })

            # Generate prediction
            prediction = model.predict([features])[0]

            if prediction == 0:
                result = 'Malignant'
            else:
                result = 'Benign'

            # Save complete patient record
            PatientRecord.objects.create(
                patient_name=patient_name,
                age=age,
                gender=gender,

                radius=features[0],
                texture=features[1],
                perimeter=features[2],
                area=features[3],
                smoothness=features[4],
                compactness=features[5],
                concavity=features[6],
                concave_points=features[7],
                symmetry=features[8],
                fractal_dimension=features[9],

                result=result
            )

            return render(request, 'prediction.html', {
                'result': result
            })

        except (ValueError, KeyError, TypeError):
            return render(request, 'prediction.html', {
                'error': 'Please enter valid patient information and numerical measurements.'
            })

    return render(request, 'prediction.html')


# Clear Prediction History
def clear_history(request):

    if request.method == 'POST':
        PatientRecord.objects.all().delete()

    return redirect('history')
# Projects Management

# Projects Display
def projects(request):

    all_projects = Project.objects.all()

    return render(request, 'projects.html', {
        'projects': all_projects
    })
# Admin Signup - Only Superusers Can Register New Admins
@user_passes_test(lambda user: user.is_superuser)
def admin_signup(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            new_admin = form.save()
            new_admin.is_staff = True
            new_admin.save()

            messages.success(
                request,
                'New administrator registered successfully.'
            )

            return redirect('/admin/')
    else:
        form = UserCreationForm()

    return render(request, 'admin_signup.html', {
        'form': form
    })
# Custom Admin Dashboard
@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='admin_login'
)
def admin_dashboard(request):

    total_patients = PatientRecord.objects.count()

    benign = PatientRecord.objects.filter(
        result='Benign'
    ).count()

    malignant = PatientRecord.objects.filter(
        result='Malignant'
    ).count()

    total_projects = Project.objects.count()

    context = {
        'total_patients': total_patients,
        'benign': benign,
        'malignant': malignant,
        'total_projects': total_projects,
    }

    return render(
        request,
        'admin_dashboard.html',
        context
    )
# Custom Admin Login
def admin_login(request):

    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin_dashboard')

    error = ''

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin_dashboard')

        error = 'Invalid username or password, or you do not have admin access.'

    return render(request, 'admin_login.html', {
        'error': error
    })
# Project Management - Staff Administrators Only

@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='admin_login'
)
def manage_projects(request):

    all_projects = Project.objects.all()

    return render(request, 'manage_projects.html', {
        'projects': all_projects
    })


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='admin_login'
)
def add_project(request):

    if request.method == 'POST':
        form = ProjectForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Project added successfully.')
            return redirect('manage_projects')

    else:
        form = ProjectForm()

    return render(request, 'project_form.html', {
        'form': form,
        'page_title': 'Add New Project'
    })


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='admin_login'
)
def edit_project(request, project_id):

    project = get_object_or_404(Project, id=project_id)

    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)

        if form.is_valid():
            form.save()
            messages.success(request, 'Project updated successfully.')
            return redirect('manage_projects')

    else:
        form = ProjectForm(instance=project)

    return render(request, 'project_form.html', {
        'form': form,
        'page_title': 'Edit Project'
    })


@user_passes_test(
    lambda user: user.is_authenticated and user.is_staff,
    login_url='admin_login'
)
def delete_project(request, project_id):

    project = get_object_or_404(Project, id=project_id)

    if request.method == 'POST':
        project.delete()
        messages.success(request, 'Project deleted successfully.')
        return redirect('manage_projects')

    return render(request, 'delete_project.html', {
        'project': project
    })
# Custom Admin Logout
def admin_logout(request):
    logout(request)
    return redirect('admin_login')