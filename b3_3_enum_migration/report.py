def generate_status_report(users):
    active = [u for u in users if u['status'] == 'active']
    return len(active)
