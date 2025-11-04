import subprocess

def get_saved_wifi_passwords():
    # Get all saved Wi-Fi profiles
    profiles_data = subprocess.check_output(['netsh', 'wlan', 'show', 'profiles'], encoding='utf-8')
    profiles = [line.split(":")[1].strip() for line in profiles_data.split('\n') if "All User Profile" in line]

    wifi_passwords = {}

    for profile in profiles:
        try:
            # Get the password for each profile
            result = subprocess.check_output(['netsh', 'wlan', 'show', 'profile', profile, 'key=clear'], encoding='utf-8')
            for line in result.split('\n'):
                if "Key Content" in line:
                    password = line.split(":")[1].strip()
                    wifi_passwords[profile] = password
                    break
            else:
                wifi_passwords[profile] = "(No password found)"
        except subprocess.CalledProcessError:
            wifi_passwords[profile] = "(Error retrieving password)"

    return wifi_passwords

# Example usage
passwords = get_saved_wifi_passwords()
for wifi, pwd in passwords.items():
    print(f"{wifi}: {pwd}")