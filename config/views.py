from django.shortcuts import render
from rest_framework import generics
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from. models import BlogPost
from. serializers import BlogPostSerializer

# class BlogPostListCreate(generics.ListCreateAPIView):
#     queryset = BlogPost.objects.all()
#     Serializer_class = BlogPostSerializer()


class BlogPostListCreate(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer  
      
    
    def delete(self, request, *args, **kwargs):
        BlogPost.objects.all().delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class BlogPostRetrieveUpdateDestory(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer
    lookup_field ="pk"

class BlogPostlist(APIView):
    def get(self,request, format=None):
        title = request.query_params.get("title","")

        if title:
            BlogPost = BlogPost.objects.filter(title__icontains=title)
        else:
            BlogPost = BlogPost.objects.all() 

        serializer = BlogPostSerializer(Blog_posts, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)  