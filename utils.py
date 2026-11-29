def get_visible_targets(targets):
    visible_targets = []
    for target in targets:
        if target.is_alive():
            visible_targets.append(target)
    return visible_targets

def convert_to_list(data):
    converted_list = []
    for element in data:
        converted_list.append(element)
    print('\nConverted list:', converted_list)
    return converted_list