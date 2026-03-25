import json


def load_template(template_name):

    path = f'templates/{template_name}/config.json'

    with open(path) as f:
        json.load(f)
