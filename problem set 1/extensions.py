resultado = input("File name: ").strip().lower().rsplit('.',1)

final = resultado[-1]

if final == "jpg" or final == "jpeg":
    print("image/jpeg")

elif final == "gif":
    print("image/gif")

elif final == "png":
    print("image/png")

elif final == "pdf":
    print("application/pdf")

elif final == "zip":
    print("application/zip")

elif final == "txt":
    print("text/plain")

else:
    print("application/octet-stream")