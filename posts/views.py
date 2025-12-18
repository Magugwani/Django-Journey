from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
posts = [{
        "id":1,
        "title":"Let's Explore About Python",
        "Content":"Python is programming Language with high community support and maintanability due to its simple Syntax"
    },
    {
        "id":2,
        "title":"Let's Explore About Javascript",
        "Content":"JavaScript is programming Language with high community support and maintanability due to its simple Syntax"
    },
    {
        "id":3,
        "title":"Let's Explore About Python",
        "Content":"Python is programming Language with high community support and maintanability due to its simple Syntax"
    },
    {
        "id":4,
        "title":"Let's Explore About Python Framework include Django",
        "Content":"Django is among of the most Good Python framework in Development business"
    }

    ],
def helloworld(request):
    html = ""
    for post in posts:
        html += f'''
            <div>
        
                <h1>{post['id']} - {post['title']}</h1>
                <p>{post['Content']}</p>
        </div>
        '''
    return HttpResponse(html)