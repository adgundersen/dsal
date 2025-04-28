import yaml

def load_file(path, options="r"):

    with open(path, options) as file:

        return file.read()


def load_yaml(path):

    return yaml.safe_load(load_file(path))