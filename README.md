# Ex.03: Design a Website to Calculate the Surface Area of a Right Cylinder

## Date

05-12-2026

## Name: Deeban B
## Reg.Number: 26010493

## AIM

To design a website that calculates the total surface area of a right cylinder.

## FORMULA

`A = 2 * pi * r * h + 2 * pi * r^2`

- `A` = total surface area
- `r` = radius
- `h` = height
- `pi` is approximated as `3.14`

## DESIGN STEPS

### Step 1

Clone this repository from GitHub.

### Step 2

Create and activate a Python virtual environment, then install Django.

### Step 3

Create the `mathproject` Django project and the `mathapp` application.

### Step 4

Add the view and URL routes that accept the dimensions and calculate the area.

### Step 5

Create the HTML form for entering the radius and height and displaying the result.

### Step 6

Run the development server and open the calculator at <http://127.0.0.1:8000/>.

## PROGRAM

### `templates/mathapp/math.html`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Area of Surface</title>
    <style>
        body {
            background-color: #00ff11;
            font-family: Arial, sans-serif;
        }

        .edge {
            width: 100%;
            padding-top: 100px;
            text-align: center;
        }

        .box {
            display: inline-block;
            box-sizing: border-box;
            border: thick dashed #ffffff;
            width: min(500px, 95%);
            min-height: 300px;
            padding: 12px;
            font-size: 20px;
            background-color: rgb(23, 53, 222);
        }

        .formelt {
            color: #090a0b;
            text-align: center;
            margin: 7px 0 6px;
        }

        h1 {
            color: rgb(227, 176, 11);
            padding-top: 20px;
        }

        .error {
            color: #ffffff;
        }
    </style>
</head>
<body>
    <main class="edge">
        <section class="box">
            <h1>Surface area of a Right Cylinder</h1>
            <form method="post">
                {% csrf_token %}
                <div class="formelt">
                    <label for="radius">Radius:</label>
                    <input id="radius" type="number" step="any" min="0" name="radius" value="{{ r }}"> m
                </div>
                <div class="formelt">
                    <label for="height">Height:</label>
                    <input id="height" type="number" step="any" min="0" name="height" value="{{ h }}"> m
                </div>
                <div class="formelt">
                    <button type="submit">Calculate</button>
                </div>
                {% if error %}
                    <p class="error" role="alert">{{ error }}</p>
                {% endif %}
                <div class="formelt">
                    <label for="area">Area:</label>
                    <input id="area" type="text" name="area" value="{{ area }}" readonly> m<sup>2</sup>
                </div>
            </form>
        </section>
    </main>
</body>
</html>
```

### `mathapp/views.py`

```python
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
```

### `mathproject/urls.py`

```python
from django.contrib import admin
from django.urls import path

from mathapp import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("areaofsurface/", views.surfacearea, name="areaofsurface"),
    path("", views.surfacearea, name="areaofsurfaceroot"),
]
```

## RESULT

The cylinder surface-area calculator runs successfully. With a radius of 2 m
and a height of 5 m, it returns an area of 87.92 m^2.

![Working cylinder surface-area calculator](screenshots/cylinder-calculator.png)
