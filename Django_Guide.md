# pip install django


# django-admin startproject CRUD_API
 
# django-admin startapp api

 As we have added rest_framework in App's settings.py let's install restframework by command
# pip install djangorestframework
 
 Now as we have created models in api. let's migrate them by using command:

 # python manage.py makemigrations    # this will create migrations

 # python manage.py migrate           #This will apply migrations



 # python manage.py createsuperuser         #This will create Django basic user account 

 # python manage.py runserver               #this will runserver


 # in views.py   add line: from rest_framework import generics


# #################################################################################################################
# *****************************************************************************************************************

Firstly create app, and api

add api and rest_framework in the installed apps in settings.py of app


go to models of api
    develop models

registor models in the admin of api

then makemigrations

then check if the server is getting those models successfully.


# then
create urls.py and serializers.py in api

then go into the urls.py of app and include the urls of api by code line
            path('api', include('api/urls'))

then add any urls in api/urls.py as many you want!

but before that develop serializers

# then
create one searializer per model
    1. ItemSerializer()
    2. LocationSerializer()
 
# then develop urls in api/urls.py


# then let's create views in api/views.py         (generics: that contains all api views)

