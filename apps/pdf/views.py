from django.shortcuts import render
from .models import Profile
import pdfkit
from django.http import HttpResponse
from django.template import loader

def accept(request):
    if request.method == 'POST':
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        summary = request.POST.get("summary", "")
        previous_work = request.POST.get("previous_work")
        school = request.POST.get("school")
        university = request.POST.get("university")
        skills = request.POST.get("skills")

        profile = Profile(
            name=name,
            phone=phone,
            email=email,
            summary=summary,
            previous_work=previous_work,
            school=school,
            university=university,
            skills=skills
        )
        profile.save()

    return render(request, 'pdf/accept.html')


def cv(request, id):
    user_profile = Profile.objects.get(pk=id)
    template = loader.get_template('pdf/pdf.html')
    html = template.render({'user_profile': user_profile})

    options = {
        'page-size': 'Letter',
        'encoding': 'UTF-8',
        'enable-local-file-access': ''
    }

    path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
    config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

    pdf = pdfkit.from_string(html, False, options=options, configuration=config)

    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="cv.pdf"'

    return response

def get_all_cvs(request):
    profiles = Profile.objects.all()
    return render(request , 'pdf/all_cvs.html',{'profiles':profiles})
