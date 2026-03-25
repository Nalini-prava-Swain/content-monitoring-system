from django.shortcuts import render

from rest_framework import generics
from .models import Keyword, Flag, ContentItem
from .serializers import KeywordSerializer, FlagSerializer

from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils.dateparse import parse_datetime



class KeywordCreateView(generics.CreateAPIView):
    queryset = Keyword.objects.all()
    serializer_class = KeywordSerializer


class FlagListView(generics.ListAPIView):
    queryset = Flag.objects.all()
    serializer_class = FlagSerializer



class FlagUpdateView(generics.UpdateAPIView):
    queryset = Flag.objects.all()
    serializer_class = FlagSerializer


@api_view(['POST'])
def scan_content(request):

    data = [
        {
            "title": "Learn Django Fast",
            "body": "Django is a Python framework",
            "source": "Blog A",
            "last_updated": "2026-03-20T10:00:00Z"
        },
        {
            "title": "Cooking Tips",
            "body": "Best recipes",
            "source": "Blog B",
            "last_updated": "2026-03-20T10:00:00Z"
        }
    ]

    keywords = Keyword.objects.all()

    for item in data:
        content, created = ContentItem.objects.get_or_create(
            title=item['title'],
            defaults={
                'body': item['body'],
                'source': item['source'],
                'last_updated': parse_datetime(item['last_updated'])
            }
        )

        for keyword in keywords:
            score = 0

            if keyword.name.lower() in item['title'].lower():
                score = 100
            elif keyword.name.lower() in item['body'].lower():
                score = 40

            if score > 0:
                existing_flag = Flag.objects.filter(
                    keyword=keyword,
                    content_item=content
                ).first()

                if existing_flag and existing_flag.status == 'irrelevant':
                    continue

                Flag.objects.get_or_create(
                    keyword=keyword,
                    content_item=content,
                    defaults={'score': score}
                )

    return Response({"message": "Scan complete"})