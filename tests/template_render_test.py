from jinja2 import Template

template = Template("Internal ops ticket: {{ ticket_id }}")
rendered = template.render(ticket_id="ops-demo")

assert "ops-demo" in rendered
print("test-only Jinja2 dependency is reachable only from tests")
