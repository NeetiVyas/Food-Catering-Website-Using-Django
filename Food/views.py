from django.http import HttpResponse
from django.shortcuts import render 
import requests
import os
import xml.etree.ElementTree
from ourservice.models import Service
from ourservice.models import Menu, Foodsection, Course
from ourservice.models import MainCourse
from contactform.models import Contactform
from caters.models import Wedding, WedPics
from django.core.mail import send_mail


def Home(request):
    serviceData = Service.objects.all()
    types = Foodsection.objects.get(id=1)
    dinner = Course.objects.get(id=1)
    drinks = Wedding.objects.get(id=1)
    dishes = types.foodie.all()
    dinner_menu = dinner.foodie2.all()
    cocktail = drinks.wedd.all()
    data = {
        'serviceData' : serviceData,
        'section' : types,
        'dishes' : dishes,
        'cocktail' : cocktail ,
        'menu': dinner_menu
    }
    return render(request, "index.html", data)


def MenuPage(request):
    return render(request, 'menu.html')

def EventPage(request):
    return render(request, 'event.html')

def ServicePage(request):
    return render(request, 'service.html')


def AboutPage(request):
    return render(request, "about.html")


def ContactPage(request):
    msg = ""
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        message = request.POST.get('message')
        if (fullname == "" or email == "" or message == ""):
            msg = "All fields are required"
        else:
            alldata = Contactform(fullname=fullname, email=email, message=message)
            alldata.save()
            msg = "data inserted"
            subject = 'Test SMTP And Mailing'
            message = 'this is a test mail'
            from_email = 'vyasneeti0115@gmail.com'
            recipient_list = [email]
            send_mail(subject, message, from_email, recipient_list)
            subject = 'Food Caters'
            message = 'Your registration is successfully done with us.'
            from_email = 'vyasneeti0115@gmail.com'
            recipient_list = [email]
            send_mail(subject, message, from_email, recipient_list)
    return render(request, "contact.html", {'msg': msg})


def countriesData(request):
    api_url = "https://api.first.org/data/v1/countries"
    response = requests.get(api_url)
    if response.status_code == 200:
        countries_data = response.json()
        countries = countries_data.get('data', {})
    else:
        countries = {}
    return render(request, 'extapi.html', {'countries': countries})


def read_xml(request) :
    xml_path = os.path.join("static", "xml", "countries.xml")
    tree = xml.etree.ElementTree.parse(xml_path)
    root = tree.getroot()
    countries = []
    for country in root.findall("Country"):
        name = country.find("Name").text if country.find("Name") is not None  else "Unknown"
        code = country.find("Code").text if country.find("Code") is not None else "N/A"
        countries.append({"name": name, "code": code})
    # Pass the data to the template
    return render(request, 'print_xml.html', {'countries': countries})


