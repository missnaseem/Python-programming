import subprocess

def get_wifi_passwords():
    # Get all wifi profiles saved on this PC
    profiles = subprocess.check_output(
        ["netsh", "wlan", "show", "profiles"], 
        encoding="utf-8", errors="ignore"
    ).split("\n")

    wifi_profiles = [line.split(":")[1].strip() for line in profiles if "All User Profile" in line]

    results = {}
    for profile in wifi_profiles:
        try:
            # Get wifi key for each profile
            wifi_info = subprocess.check_output(
                ["netsh", "wlan", "show", "profile", profile, "key=clear"],
                encoding="utf-8", errors="ignore"
            ).split("\n")

            password_line = [line for line in wifi_info if "Key Content" in line]
            if password_line:
                password = password_line[0].split(":")[1].strip()
            else:
                password = None
            results[profile] = password
        except subprocess.CalledProcessError:
            results[profile] = None

    return results

if __name__ == "__main__":
    wifi_passwords = get_wifi_passwords()
    for wifi, pwd in wifi_passwords.items():
        print(f"{wifi} : {pwd if pwd else 'No password found'}")
