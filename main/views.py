# FILE: main/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin
from .models import ActivityLog, SkillAssessment, SkillCategory, Opportunity, Profile
from .forms import AssessmentForm, SignUpForm, ProfileForm, SkillCategoryForm, OpportunityForm



def home(request):
    """
    Home page: show latest opportunities and categories.
    """
    categories = SkillCategory.objects.all()[:6]
    opportunities = Opportunity.objects.all()[:6]
    return render(request, 'main/home.html', {'categories': categories, 'opportunities': opportunities})

def log_action(user, action):
    ActivityLog.objects.create(user=user, action=action)



def signup(request):
    """
    Signup view that also creates an empty profile.
    """
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        profile_form = ProfileForm(request.POST)
        if form.is_valid() and profile_form.is_valid():
            user = form.save()
            Profile.objects.create(user=user,
                                   bio=profile_form.cleaned_data.get('bio', ''),
                                   location=profile_form.cleaned_data.get('location', ''))
            login(request, user)
            return redirect('main:home')
    else:
        form = SignUpForm()
        profile_form = ProfileForm()
    return render(request, 'main/signup.html', {'form': form, 'profile_form': profile_form})

@login_required
def profile_view(request):
   
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()  
            return redirect("main:profile")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "main/profile.html", {
        "profile": profile,
        "form": form
    }) 

# --- SkillCategory CLAD ---
class StaffRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

class CategoryListView(ListView):
    model = SkillCategory
    template_name = 'main/category_list.html'
    context_object_name = 'categories'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        categories = context["categories"]

     
        for c in categories:
            title = c.title.lower()

            if "coding" in title:
                c.image_name = "coding.jpg.jpeg"
            elif "cyber" in title:
                c.image_name = "cyber.jpg.jpeg"
            elif "data entry" in title:
                c.image_name = "data.jpg.png"
            elif "design" in title:
                c.image_name = "design.jpg.jpeg"
            elif "digital" in title:
                c.image_name = "digital.jpg.jpg"
            elif "virtual" in title:
                c.image_name = "virtual.jpg.jpeg"
            else:
                c.image_name = "coding.jpg.jpeg" 

        return context
    


    

class CategoryDetailView(DetailView):
    model = SkillCategory
    template_name = 'main/category_detail.html'
    context_object_name = 'category'


    

class CategoryCreateView(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    model = SkillCategory
    form_class = SkillCategoryForm
    template_name = 'main/category_form.html'
    success_url = reverse_lazy('main:category_list')

    

class CategoryUpdateView(LoginRequiredMixin, StaffRequiredMixin, UpdateView):
    model = SkillCategory
    form_class = SkillCategoryForm
    template_name = 'main/category_form.html'
    success_url = reverse_lazy('main:category_list')

   
class CategoryDeleteView(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    model = SkillCategory
    template_name = 'main/category_confirm_delete.html'
    success_url = reverse_lazy('main:category_list')

   
# --- Opportunity CLAD ---
class OpportunityListView(ListView):
    model = Opportunity
    template_name = 'main/opportunity_list.html'
    context_object_name = 'opportunities'

class OpportunityDetailView(DetailView):
    model = Opportunity
    template_name = 'main/opportunity_detail.html'
    context_object_name = 'opportunity'

class OpportunityCreateView(LoginRequiredMixin, StaffRequiredMixin, CreateView):
    model = Opportunity
    form_class = OpportunityForm
    template_name = 'main/opportunity_form.html'
    success_url = reverse_lazy('main:opportunity_list')

    def form_valid(self, form):
        form.instance.posted_by = self.request.user
        return super().form_valid(form)

class OpportunityUpdateView(LoginRequiredMixin, StaffRequiredMixin, UpdateView):
    model = Opportunity
    form_class = OpportunityForm
    template_name = 'main/opportunity_form.html'
    success_url = reverse_lazy('main:opportunity_list')

class OpportunityDeleteView(LoginRequiredMixin, StaffRequiredMixin, DeleteView):
    model = Opportunity
    template_name = 'main/opportunity_confirm_delete.html'
    success_url = reverse_lazy('main:opportunity_list')



def generate_skill_path(level, goal, time):
    path = []

    if level == "Beginner":
        path.append("Start with Basic Coding")
        path.append("Try Data Entry Skills")
        path.append("Watch beginner tutorials")

    elif level == "Intermediate":
        path.append("Choose a specialization: Web Dev, Cybersecurity, or Marketing")
        path.append("Build 2–4 portfolio projects")

    else:  # Advanced
        path.append("Pick an advanced track")
        path.append("Work on real-world projects")
        path.append("Apply for higher opportunities")

    if goal == "Freelancing":
        path.append("Create a Fiverr/Upwork profile")
        path.append("Build samples to show clients")

    elif goal == "Job Ready":
        path.append("Prepare for job interviews")
        path.append("Apply for internships / junior roles")

    if time == "Low":
        path.append("Study 1 hour a day")
    elif time == "Medium":
        path.append("Study 1–2 hours daily")
    else:
        path.append("Follow an intensive accelerated track")

    return "\n→ ".join(path)





@login_required
def skill_assessment(request):
    try:
        assessment = SkillAssessment.objects.get(user=request.user)
    except SkillAssessment.DoesNotExist:
        assessment = None

    if request.method == "POST":
        form = AssessmentForm(request.POST, instance=assessment)
        if form.is_valid():
            skill_data = form.save(commit=False)
            skill_data.user = request.user

          
            skill_data.recommended_path = generate_skill_path(
                skill_data.experience_level,
                skill_data.goal,
                skill_data.time_commitment
            )

            skill_data.save()
            return redirect("main:assessment_result")

    else:
        form = AssessmentForm(instance=assessment)

    return render(request, "main/assessment_form.html", {"form": form})


@login_required
def assessment_result(request):
    try:
        assessment = SkillAssessment.objects.get(user=request.user)
    except SkillAssessment.DoesNotExist:
        return redirect("main:skill_assessment") 

    return render(request, "main/assessment_result.html", {"assessment": assessment})




from django.contrib.auth.models import User

@login_required
def dashboard(request):
    # Common data for all users
    categories = SkillCategory.objects.all()
    opportunities = Opportunity.objects.all()

    # Admin-only stats
    stats = {}
    if request.user.is_staff:
        stats = {
            "total_users": User.objects.count(),
            "total_categories": SkillCategory.objects.count(),
            "total_opportunities": Opportunity.objects.count(),
            "latest_categories": SkillCategory.objects.order_by("-id")[:5],
            "latest_opportunities": Opportunity.objects.order_by("-id")[:5],
        }

from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def dashboard(request):
    # Basic statistics
    category_count = SkillCategory.objects.count()
    opportunity_count = Opportunity.objects.count()
    user_count = Profile.objects.count()

    # Recent activity logs (simple feature)
    logs = ActivityLog.objects.order_by('-timestamp')[:10]

    return render(request, "main/dashboard.html", {
        "category_count": category_count,
        "opportunity_count": opportunity_count,
        "user_count": user_count,
        "logs": logs,
    })



@staff_member_required
def user_management(request):
    users = User.objects.all()
    return render(request, "main/user_management.html", {"users": users})





