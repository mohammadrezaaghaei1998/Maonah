from django.shortcuts import render

# Create your views here.


def index(request):    
    return render(request, 'index.html')



def about(request):    
    return render(request, 'about.html')



def contact(request):    
    return render(request, 'contact.html')


def projects(request):    
    return render(request, 'projects.html')




def team(request):    
    return render(request, 'team.html')


def services(request):    
    return render(request, 'ourservices.html')

def test(request):    
    return render(request, 'test.html')


def news(request):    
    return render(request, 'news.html')


def careers(request):    
    return render(request, 'careers.html')



