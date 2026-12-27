# django — models queryset views urls migrations settings

- Category: FastAPI_Backend
- Library ID: /django/django
- Source: Context7 MCP

### Create a basic ListView with models, URL routing, and template

Source: https://github.com/django/django/blob/main/docs/topics/class-based-views/generic-display.md

Sets up models, defines a generic ListView referencing the model, hooks the view into URL patterns with as_view(), and renders the object_list variable in a template. In the absence of an explicit template_name, Django infers the template path as <app_label>/<model_name>_list.html.

```python
# models.py
from django.db import models


class Publisher(models.Model):
    name = models.CharField(max_length=30)
    address = models.CharField(max_length=50)
    city = models.CharField(max_length=60)
    state_province = models.CharField(max_length=30)
    country = models.CharField(max_length=50)
    website = models.URLField()

    class Meta:
        ordering = ["-name"]

    def __str__(self):
        return self.name


class Author(models.Model):
    salutation = models.CharField(max_length=10)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    headshot = models.ImageField(upload_to="author_headshots")

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=100)
    authors = models.ManyToManyField("Author")
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    publication_date = models.DateField()
```

```python
# views.py
from django.views.generic import ListView
from books.models import Publisher


class PublisherListView(ListView):
    model = Publisher
```

```python
# urls.py
from django.urls import path
from books.views import PublisherListView

urlpatterns = [
    path("publishers/", PublisherListView.as_view()),
]
```

```django-html
{% extends "base.html" %}

{% block content %}
    <h2>Publishers</h2>
    <ul>
        {% for publisher in object_list %}
            <li>{{ publisher.name }}</li>
        {% endfor %}
    </ul>
{% endblock %}
```

--------------------------------

### Configure MIGRATION_MODULES for per-app migration packages

Source: https://github.com/django/django/blob/main/docs/ref/settings.md

Set MIGRATION_MODULES to a dictionary mapping app labels to custom migration package paths. Use this to store migrations for an app in a package other than the default 'migrations'.

```python
{"blog": "blog.db_migrations"}
```

--------------------------------

### Migrations > The Commands

Source: https://github.com/django/django/blob/main/docs/topics/migrations.txt

There are several commands which you will use to interact with migrations
and Django's handling of database schema:

* :cli:`migrate`, which is responsible for applying and unapplying
  migrations.

* :cli:`makemigrations`, which is responsible for creating new migrations
  based on the changes you have made to your models.

* :cli:`sqlmigrate`, which displays the SQL statements for a migration.

* :cli:`showmigrations`, which lists a project's migrations and their
  status.

You should think of migrations as a version control system for your database
schema. ``makemigrations`` is responsible for packaging up your model changes
into individual migration files - analogous to commits - and ``migrate`` is
responsible for applying those to your database.

The migration files for each app live in a "migrations" directory inside
of that app, and are designed to be committed to, and distributed as part
of, its codebase. You should be making them once on your development machine
and then running the same migrations on your colleagues' machines, your
staging machines, and eventually your production machines.

.. note::
    It is possible to override the name of the package which contains the
    migrations on a per-app basis by modifying the :setting:`MIGRATION_MODULES`
    setting.

Migrations will run the same way on the same dataset and produce consistent
results, meaning that what you see in development and staging is, under the
same circumstances, exactly what will happen in production.

Django will make migrations for any change to your models or fields - even
options that don't affect the database - as the only way it can reconstruct
a field correctly is to have all the changes in the history, and you might
need those options in some data migrations later on (for example, if you've
set custom validators).

--------------------------------

### Add app to INSTALLED_APPS

Source: https://github.com/django/django/blob/main/docs/topics/db/models.txt

Adds the application module to the INSTALLED_APPS setting so Django recognizes the models. After adding, run manage.py migrate.

```python
INSTALLED_APPS = [
    # ...
    "myapp",
    # ...
]
```

--------------------------------

### Single object mixins > SingleObjectMixin > get_queryset()

Source: https://github.com/django/django/blob/main/docs/ref/class-based-views/mixins-single-object.md

Returns the queryset that will be used to retrieve the object that
this view will display. By default, [`get_queryset()`](#django.views.generic.detail.SingleObjectMixin.get_queryset) returns the
value of the [`queryset`](#django.views.generic.detail.SingleObjectMixin.queryset) attribute if it is set, otherwise
it constructs a [`QuerySet`](../models/querysets.md#django.db.models.query.QuerySet) by calling
the `all()` method on the [`model`](#django.views.generic.detail.SingleObjectMixin.model) attribute’s default manager.
