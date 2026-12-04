# Cylinder surface area calculator

A small Django project for calculating the total surface area of a right cylinder:

`2 * 3.14 * radius * height + 2 * 3.14 * radius²`

## Run locally

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py runserver
```

Open <http://127.0.0.1:8000/>. The `/areaofsurface/` route displays the same calculator.

Run the tests with:

```powershell
python manage.py test
```
