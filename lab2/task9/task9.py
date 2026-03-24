from user import User
from admin import Admin

# a) Кілька користувачів
users = [
    User("Іван", "Петренко", "ivan@mail.com", "ivan_p"),
    User("Олена", "Коваль", "olena@mail.com", "lena_k", newsletter=True),
]
for u in users:
    u.describe_user()
    u.greeting_user()

# b) login_attempts
u = users[0]
for _ in range(4):
    u.increment_login_attempts()
print(f"\nСпроб входу: {u.login_attempts}")
u.reset_login_attempts()
print(f"Після скидання: {u.login_attempts}")

# c/d) Admin з Privileges
admin = Admin("Марія", "Адміненко", "admin@site.com", "superadmin")
admin.describe_user()
admin.priv.show_privileges()