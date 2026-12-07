size = float(input("Enter file size in bytes: "))

kb = size / 1024
mb = kb / 1024
gb = mb / 1024

print("Kilobytes:", round(kb, 2))
print("Megabytes:", round(mb, 2))
print("Gigabytes:", round(gb, 4))
