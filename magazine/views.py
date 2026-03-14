from django.shortcuts import render
from django.core.files.storage import FileSystemStorage

def cover_generator(request):
    context = {
        "main_title": "Main Title",
        "subtitle": "Subtitle goes here",
        "message": "Your message text",
        "bg_color": "#ffffff",
        "font_size": "48",
        "font_color": "#000000",
        "outline_color": "#ff0000",
        "font_family": "Georgia",
        "image_url": "",
        "page_size": "A4",
    }

    if request.method == "POST":
        context["main_title"] = request.POST.get("main_title") or context["main_title"]
        context["subtitle"] = request.POST.get("subtitle") or context["subtitle"]
        context["message"] = request.POST.get("message") or context["message"]
        context["bg_color"] = request.POST.get("bg_color") or context["bg_color"]
        context["font_size"] = request.POST.get("font_size") or context["font_size"]
        context["font_color"] = request.POST.get("font_color") or context["font_color"]
        context["outline_color"] = request.POST.get("outline_color") or context["outline_color"]
        context["font_family"] = request.POST.get("font_family") or context["font_family"]
        context["page_size"] = request.POST.get("page_size") or context["page_size"]

        if "image_file" in request.FILES:
            image_file = request.FILES["image_file"]
            fs = FileSystemStorage()
            filename = fs.save(image_file.name, image_file)
            context["image_url"] = fs.url(filename)

    return render(request, "magazine/editor.html", context)
