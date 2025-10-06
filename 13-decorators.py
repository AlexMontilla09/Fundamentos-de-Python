
def require_auth(func):
    def wrapper(user):
        if user == "admin":
            return func(user)
        else:
            return "Acceso denegado"
        
    return wrapper

@require_auth
def admin_dashboard(user):
    return f"Bienvenido al panel, {user}"


print(admin_dashboard("admin"))
print(admin_dashboard("guest"))