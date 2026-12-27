# plotly — plotly.express graph_objects figure html interactive chart

- Category: IDE_Data_Science_ML
- Library ID: /plotly/plotly.py
- Source: Context7 MCP

### Save a figure to an HTML file with write_html

Source: https://github.com/plotly/plotly.py/blob/main/doc/python/interactive-html-export.md

Use fig.write_html() to save any Plotly figure as a self-contained interactive HTML file that can be opened in any web browser. The file includes an inlined copy of Plotly.js, making it large (5Mb+). The include_plotlyjs argument controls whether the Plotly.js library is included.

```python
import plotly.express as px

fig = px.scatter(x=range(10), y=range(10))
fig.write_html("path/to/file.html")
```

--------------------------------

### Interactive HTML Export > Saving to an HTML file

Source: https://github.com/plotly/plotly.py/blob/main/doc/python/interactive-html-export.md

### Saving to an HTML file

Any figure can be saved as an HTML file using the `write_html` method. These HTML files can be opened in any web browser to access the fully interactive figure.

--------------------------------

### Render Plotly Figure into Jinja2 Template

Source: https://github.com/plotly/plotly.py/blob/main/doc/python/interactive-html-export.md

Python script that uses Jinja2 to replace {{ fig }} in a template with the HTML for a Plotly figure. Uses fig.to_html(full_html=False) to output only the necessary code. Writes the result to an output HTML file.

```python
import plotly.express as px
from jinja2 import Template

data_canada = px.data.gapminder().query("country == 'Canada'")
fig = px.bar(data_canada, x='year', y='pop')

output_html_path=r"/path/to/output.html"
input_template_path = r"/path/to/template.html"

plotly_jinja_data = {"fig":fig.to_html(full_html=False)}
#consider also defining the include_plotlyjs parameter to point to an external Plotly.js as described above

with open(output_html_path, "w", encoding="utf-8") as output_file:
    with open(input_template_path) as template_file:
        j2_template = Template(template_file.read())
        output_file.write(j2_template.render(plotly_jinja_data))
```

--------------------------------

### Responsive Plotly Figure in Jinja2 Template

Source: https://github.com/plotly/plotly.py/blob/main/doc/python/interactive-html-export.md

Python script that makes the figure responsive by setting autosize=True, height=None, and config responsive=True. Uses default_height='80vh' for the figure height. Writes the result to an output HTML file.

```python
import plotly.express as px
from jinja2 import Template

data_canada = px.data.gapminder().query("country == 'Canada'")
fig = px.bar(data_canada, x='year', y='pop')

output_html_path=r"/path/to/output.html"
input_template_path = r"/path/to/template.html"

fig.update_layout(autosize=True, height=None)
fig_html = fig.to_html(
    config={"responsive": True},
    default_height="80vh",
    full_html=False,
)
plotly_jinja_data = {"fig": fig_html}
#consider also defining the include_plotlyjs parameter to point to an external Plotly.js as described above

with open(output_html_path, "w", encoding="utf-8") as output_file:
    with open(input_template_path) as template_file:
        j2_template = Template(template_file.read())
        output_file.write(j2_template.render(plotly_jinja_data))
```

--------------------------------

### Interactive HTML Export > Controlling the size of the HTML file

Source: https://github.com/plotly/plotly.py/blob/main/doc/python/interactive-html-export.md

### Controlling the size of the HTML file

By default, the resulting HTML file is a fully self-contained HTML file which can be uploaded to a web server or shared via email or other file-sharing mechanisms. The downside to this approach is that the file is very large (5Mb+) because it contains an inlined copy of the Plotly.js library required to make the figure interactive. This can be controlled via the `include_plotlyjs` argument (see below).
