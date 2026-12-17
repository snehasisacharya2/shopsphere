# ShopSphere

ShopSphere is a Django storefront demo. Browse and search the catalog, filter products by category, trending status, or offers, and sign in to manage a shopping cart. Django admin provides a way to manage products and their images.

Built with Python, Django, SQLite, Pillow, Django templates, and CSS.

## Storefront preview

![ShopSphere storefront showing a grid of product cards with images, descriptions, and prices](docs/storefront.png)

## Run locally

With Python 3.14 installed, open PowerShell in the repository directory and run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py loaddata demo_products
.\.venv\Scripts\python.exe manage.py runserver
```

Open `http://127.0.0.1:8000/`. Try searching for **Python**, then create an account, add a product to your cart, change its quantity, and check the total. Use `manage.py createsuperuser` to explore the product admin at `/admin/`.

The demo covers catalog browsing and cart management. It ends at the cart.

## Password recovery

Password recovery uses Django's one-time, email-token flow. Locally, reset messages are printed to the development console. The response is the same whether an account email exists or not. To send email outside local development, configure `DJANGO_EMAIL_BACKEND` and `DJANGO_DEFAULT_FROM_EMAIL` for your mail provider.

## Deployment settings

`DJANGO_DEBUG` defaults to `False`. Set `DJANGO_ALLOWED_HOSTS` to a comma-separated list of the host names for your deployment. Set `DJANGO_SECRET_KEY` to a private, persistent secret; when it is omitted, Django generates a temporary development key.
