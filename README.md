# Ex.03: Design a Website to Calculate the Surface Area of a Right Cylinder

## Date

05-12-2026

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

The Django view in `mathapp/views.py` calculates the area. The calculator page is
`templates/mathapp/math.html`, and its URL routes are defined in
`mathproject/urls.py`.

To run the program locally:

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py runserver
```

## RESULT

The cylinder surface-area calculator runs successfully. With a radius of 2 m
and a height of 5 m, it returns an area of 87.92 m^2.

![Working cylinder surface-area calculator](screenshots/cylinder-calculator.png)
