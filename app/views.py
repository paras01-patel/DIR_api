from django.shortcuts import render
# Serializers

from .models import Data
from .serializers import DataSerializer
from django.http import HttpResponse
from rest_framework.renderers import JSONRenderer


# Dserializers
import io
from rest_framework.parsers import JSONParser

# Create your views here.




# Serializers = database se data nikalte hai to hamesha safe hota  hai or isme sirf get all or get id bas chalta hai 
# get all bydefault rehta hai likhne ki jarurt nahi hoti hai 

# def datalist(req):                 # jab bhi data base se data nikalte ho to only get all nikal sakte hai or bydefault get.all hota hai 
#         x=Data.objects.all()
#         serializer= DataSerializer(x,many=True)  # yaha pe sare object a jate hai // agr many ka use knahi karte to single object aayega 
#         j_data=JSONRenderer().render(serializer.data)
#         print(j_data)
        
        
#         return HttpResponse(j_data,content_type='application/json')


# def datadetails(req,pk):
#         x=Data.objects.get(id=pk)          # get (id nikal sakte hai )
#         serializer= DataSerializer(x)  
#         j_data=JSONRenderer().render(serializer.data)
#         print(j_data)
        




# Dserializers=isme 4 method kam karti hai 
# 1.post 2.put 3.patch 4.delete 


def datalist(req):
    pass


def datadetails(req):
    if req.method=="POST":
        data=req.body()            # sabse pehle data nikala body se
        stream = io.BytesIO(data)   # memory banai hai apne data base me 
        p_data = JSONParser().parse(stream)    # json ka data python me convert ho gya 
        ser= DataSerializer(p_data=p_data)
        ser.is_valid()
        

    
    
    # if req.method=="PUT":
    
    
    
    
    # if req.method=="PATCH":
    
    
    
    # if req.method=="DELETE":
    