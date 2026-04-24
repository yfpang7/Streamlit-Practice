import yaml
from yaml.loader import SafeLoader
import streamlit_authenticator as stauth

# Load config
with open('config.yaml') as file:
    config = yaml.load(file, Loader=SafeLoader)

# Hash the plain-text passwords in the credentials dict (in-place)
config['credentials'] = stauth.Hasher.hash_passwords(config['credentials'])

# Save the updated config back to config.yaml
with open('config.yaml', 'w') as file:
    yaml.dump(config, file, default_flow_style=False)

print('Passwords hashed and saved to config.yaml')
