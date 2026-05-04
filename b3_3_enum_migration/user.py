def get_user_status(user_id):
    return 'active'

def filter_active_users(users):
    return [u for u in users if u['status'] == 'active']
