from django.shortcuts import render
#from django.http import HttpResponse
# Create your views here.
# from django.views import View


def simple_view(request):
    data={'content':'Example-1 for templates'}
    return render(request,'hello.html',data)

def users_view(request):
    data={'user':'Dilip Reddy'}
    return render(request,'users.html',data)

def check_age(request):
    age=None
    if request.method =='POST':
        age=int(request.POST.get('age',0))
    return render(request,'check_age.html',{'age':age})

def loop(request):
    data="Example-1 for loop"
    list_numbers=[1,2,3,4,5,6,7,8,9]
    context={
        'data':data,
        'list':list_numbers
    }
    return render(request,'loop.html',context)

def leap_year(request):
    year="Leap Years"
    list_years=[2000,2001,2002,2003,2004,2005,2006,2007,2008]
    context={
        'year':year,
        'list':list_years
    }
    return render(request,'leap.html', context)

def example_view(request):
    data={
        'firstName':'Dilip',
        'LastName':'Muthukuru',
    }
    return render(request,'hello.html',data)

def example1_view(request):
    context={
        'points':[(1,2),(3,4),(5,6),(7,8)]
    }
    return render(request,'hello.html',context)






def add_numbers(request):
    result = None  # default value

    if request.method == "POST":
        try:
            num1 = int(request.POST.get('num1', 0))
            num2 = int(request.POST.get('num2', 0))
            result = num1 + num2
        except (TypeError, ValueError):
            result = "Invalid input"

    # Always return an HttpResponse — for both GET and POST
    return render(request, 'add.html', {'result': result})

#Filters
def values(request):
    value={
        'numbers':{1,2,3,4,5}
    }
    return render(request,'hello.html',value)
def values1(request):
    value1={
        'numbers':30
    }
    return render(request,'hello.html',value1)
# def captial(request):
#     context={
#         'message':'hello this is dilip'
#         }
#     return render(request,'hello.html',context)

def student_details(request):
    student=[
        {'Name':'Dilip' ,'Branch':'IT','Age':26},
        {'Name':'Dinesh','Branch':'Civil','Age':27},
        {'Name':'Harish','Branch':'CSE','Age': 26}
    ]
    return render(request,'hello.html',{'student':student})





