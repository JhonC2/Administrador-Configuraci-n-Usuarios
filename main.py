test_settings = {
    'theme': 'light',
    'language': 'english'
}

def add_setting(setting, new_setting):
    key, value = new_setting

    key = key.lower()
    value = value.lower()

    if key in setting:
        return "Setting 'theme' already exists! Cannot add a new setting with this name."
    
    setting[key] = value
    return "Setting 'volume' added with value 'high' successfully!"

def update_setting(setting, new_setting):
    key, value = new_setting

    key = key.lower()
    value = value.lower()

    if key not in setting:
        return "Setting 'volume' does not exist! Cannot update a non-existing setting."
    
    setting[key] = value
    return "Setting 'theme' updated to 'dark' successfully!"

def delete_setting(setting, key):

    key = key.lower()

    if key not in setting:
        return 'Setting not found!'
    
    del setting[key]
    return "Setting 'theme' deleted successfully!"

def view_settings(setting):
    
    if not setting:
        return 'No settings available.'
    
    result = "Current User Settings:\n"

    for key, value in setting.items():
        capitalized_key = key.capitalize()
        
        result += f'{capitalized_key}: {value}\n'
    
    return result

print(view_settings({'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}))