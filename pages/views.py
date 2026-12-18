from django.shortcuts import render


def home(request):
    features = [
        "Турларды аймақ бойынша іздеу",
        "Ұзақтығы бойынша сүзу",
        "Турға жазылу",
        "Гидтер профилі",
        "Тур бағдарламасы (күн бойынша)"
    ]

    context = {
        "project_name": "TourKZ",
        "description": "Қазақстан бойынша туристік турларды іздеу және саяхатқа жазылу платформасы.",
        "features": features
    }

    return render(request, "pages/home.html", context)


def tours(request):
    return render(request, "pages/tours.html")


def guides(request):
    return render(request, "pages/guides.html")


def contacts(request):
    return render(request, "pages/contacts.html")