from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from .forms import RegisterForm,ContactForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate, login as auth_login


# Create your views here.

def home(request):
    content1=Homecontent1.objects.all()
    content2=Homecontent2.objects.all()
    content3=Homecontent3.objects.all()
    content4=Homecontent4.objects.all()
    content5=Homecontent5.objects.all()
    content7=Homecontent7.objects.all()
    return render(request, 'home.html',
                  {
        'content1':content1,
        'content2':content2,
        'content3':content3,
        'content4':content4,
        'content5':content5,
        'content7':content7,
                      
        })

#aboutpage
def about(request):
    content1=Aboutcontent.objects.all()
    content2=Aboutcontent2.objects.all()
    content3=Aboutcontent3.objects.all()
    return render(request, 'about.html',{
                'content1':content1,
                'content2':content2,
                'content3':content3,
            })


#sellpage
def sellbike(request):
    content1=Sellcontent1.objects.all()
    content2=Sellcontent2.objects.all()
    content3=Sellcontent3.objects.all()
    return render(request, 'sellbike.html',{
        'content1':content1,
        'content2':content2,
        'content3':content3,
    })




def login(request):
    content1 = Logincontent1.objects.all()
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                auth_login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()

    return render(request, 'registration/login.html', {
        'form': form,
        'content1': content1,
    })

def register(request):
    content1 = Aboutcontent1.objects.all()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)  # Automatically log in the user after registration
            return redirect('home') # Redirect to a home page or dashboard
    else:
        form = RegisterForm()
    
    return render(request, 'registration/register.html', {
        'form': form,
        'content1': content1,
    })



def buybike(request):
    bikes = Bike.objects.all()
    search = request.GET.get('search')
    brand = request.GET.get('brand')
    fuel_type = request.GET.get('fuel_type')

    if search:
        bikes = bikes.filter(model_name__icontains=search)
    if brand and brand != 'All':
        bikes = bikes.filter(brand=brand)
    if fuel_type and fuel_type != 'All':
        bikes = bikes.filter(fuel_type=fuel_type)

    context = {
        'bikes': bikes,
        'brands': Bike.objects.values_list('brand', flat=True).distinct(),
        'fuel_types': Bike.objects.values_list('fuel_type', flat=True).distinct(),
    }
    return render(request, 'buybike.html', context)




#contactpage
def contact(request):
    content1=contactcontent1.objects.all()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  
            return redirect('home')  
    else:
        form = ContactForm()
    return render(request, 'contact.html',{
        'content1':content1,
        'form': form
    })


def bike_detail(request, pk):
    buy=Buydetail.objects.all()
    bike = get_object_or_404(BikeDetails, pk=pk)
    return render(request, 'bike_detail.html',
                   {'bike': bike,'buy':buy})