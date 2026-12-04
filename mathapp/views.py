from math import isfinite

from django.shortcuts import render


def surfacearea(request):
    context = {"area": "0", "r": "0", "h": "0"}

    if request.method == "POST":
        radius = request.POST.get("radius", "0").strip()
        height = request.POST.get("height", "0").strip()
        context.update({"r": radius, "h": height})

        try:
            radius_value = float(radius)
            height_value = float(height)
            if (
                not isfinite(radius_value)
                or not isfinite(height_value)
                or radius_value < 0
                or height_value < 0
            ):
                raise ValueError
        except ValueError:
            context["error"] = "Enter valid, non-negative numbers for radius and height."
        else:
            context["area"] = (
                2 * 3.14 * radius_value * height_value
                + 2 * 3.14 * radius_value**2
            )

    return render(request, "mathapp/math.html", context)
