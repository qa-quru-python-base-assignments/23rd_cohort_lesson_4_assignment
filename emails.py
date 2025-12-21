import re
from datetime import date
from math import ceil

# Тестовые данные:
# email1 = {
#     "subject": "Quarterly Report",
#     "from": "Alice.Cooper@Company. ",
#     "to": " bob_smith@Gmail.com ",
#     "body": "Hello Bob,\n\tHere is the quarterly report.\n\tPlease review and let me know your feedback.\n\nBest,\nAlice"
# }
#
# email2 = {
#     "subject": " Weekd plans ",
#     "from": "katya_yan@yandex. ",
#     "to": "frid@mail. ",
#     "body": "\tHey!\nLet's go hiking this weekd.\nBring snacks!\n"
# }
#
# email3 = {
#     "subject": "Reminder: Meeting",
#     "from": "ceo@corporation.com ",
#     "to": " team_lead@outlook.com ",
#     "body": " "
# }
#
# email4 = {
#     "subject": " ",
#     "from": " alex@business.net ",
#     "to": " hr@company. ",
#     "body": "Hi HR,\nPlease find attached my updated CV.\nThanks!"
# }
#
# email5 = {
#     "subject": "Project collaboration",
#     "from": " partner@organization.org ",
#     "to": "lead_dev@icloud.com ",
#     "body": "Hello,\nWe are interested in a partnership.\tPlease reply soon.\nRegards,\nTeam"
# }

# 1. Создайте словарь email, содержащий следующие поля:
# "subject" (тема письма), "from" (адрес отправителя), "to" (адрес получателя), "body" (текст письма).
email = {
    "subject": "Quarterly Report",
    "from": "Alice.Cooper@Company. ",
    "to": " bob_smith@Gmail.com ",
    "body": "Hello Bob,\n\tHere is the quarterly report.\n\tPlease review and let me know your feedback.\n\nBest,\nAlice"
}
print("1) Выбран email:")
print(email)

# 2. Добавьте дату отправки:
# создайте переменную send_date как текущую дату в формате YYYY-MM-DD и запишите её в email["date"].
send_date = date.today().strftime("%Y-%m-%d")
email["date"] = send_date
print("\n2) Дата отправки добавлена:", email["date"])

# 3. Нормализуйте e-mail адреса отправителя и получателя: приведите к нижнему регистру и уберите пробелы по краям.
# Запишите обратно в email["from"] и email["to"].
email["from"] = email["from"].lower().strip()
email["to"] = email["to"].lower().strip()
print("\n3) Нормализованные адреса:")
print("from:", email["from"])
print("to:", email["to"])

# 4. Извлеките логин и домен отправителя в две переменные login и domain.
login, domain = email["from"].split("@", 1)
print("\n4) Логин и домен отправителя:")
print("login:", login)
print("domain:", domain)

# 5. Создайте сокращённую версию текста: возьмите первые 10 символов email["body"] и добавьте многоточие "...".
# Сохраните в новый ключ словаря: email["short_body"].
email["short_body"] = email["body"][:10] + "..."
print("\n5) short_body:")
print(email["short_body"])

# 6. Списки доменов: создайте список личных доменов и список корпоративных доменов
# с учетом того что там должны быть только уникальные значение.
personal_domains = [
    "gmail.com", "list.ru", "yahoo.com", "outlook.com", "hotmail.com",
    "icloud.com", "yandex.ru", "mail.ru", "bk.ru", "inbox.ru"
]

corporate_domains = [
    "company.ru", "corporation.com", "university.edu", "organization.org", "business.net"
]

print("\n6) Личные домены:", personal_domains)
print("Корпоративные домены:", corporate_domains)

# 7. Проверьте что в списке личных и корпоративных доменов нет пересечений:
# ни один домен не должен входить в оба списка одновременно.
assert set(personal_domains) & set(corporate_domains) == set(), "Есть пересечения между личными и корпоративными доменами"
print("\n7) Пересечений между доменами нет")

# 8. Проверьте «корпоративность» отправителя: создайте булеву переменную is_corporate,
# равную результату проверки вхождения домена отправителя в список корпоративных доменов.
is_corporate = domain in corporate_domains
print("\n8) Корпоративный отправитель:", is_corporate)

# 9. Соберите «чистый» текст сообщения без табов и переводов строк:
# замените "\t" и "\n" на пробел.
# Сохраните в email["clean_body"].
email["clean_body"] = re.sub(r"[\n\t]+", " ", email["body"])
print("\n9) clean_body:")
print(email["clean_body"])

# 10. Сформируйте текст отправленного письма многострочной f-строкой
# и сохраните в email["sent_text"]:
# Кому: {получатель}, от {отправитель}
# Тема: {тема письма}, дата {дата}
# {чистый текст сообщения}
email["sent_text"] = (
    f"Кому: {email['to']}, от {email['from']}\n"
    f"Тема: {email['subject']}, дата {email['date']}\n"
    f"{email['clean_body']}"
)
print("\n10) sent_text:")
print(email["sent_text"])

# 11. Рассчитайте количество страниц печати для email["sent_text"],
# если на 1 страницу помещается 500 символов.
# Сохраните результат в переменную pages.
# Значение должно быть округленно в большую сторону.
pages = ceil(len(email["sent_text"]) / 500)
print("\n11) Количество страниц:", pages)

# 12. Проверьте пустоту темы и тела письма:
# создайте переменные is_subject_empty, is_body_empty
is_subject_empty = email["subject"].strip() == ""
is_body_empty = email["body"].strip() == ""
print("\n12) Пустая тема:", is_subject_empty)
print("Пустое тело письма:", is_body_empty)

# 13. Создайте «маску» e-mail отправителя:
# первые 2 символа логина + "***@" + домен.
# Запишите в email["masked_from"].
email["masked_from"] = f"{login[:2]}***@{domain}"
print("\n13) masked_from:", email["masked_from"])

# 14. Удалите из списка личных доменов значения "list.ru" и "bk.ru".
personal_domains.remove("list.ru")
personal_domains.remove("bk.ru")
print("\n14) Обновлённый список personal_domains:")
print(personal_domains)
