file_name = input("File Name: ")


if file_name.find(".gif") != -1:
    print("image/gif")
elif file_name.find(".jpg") != -1:
    print("image/jpg")
elif file_name.find(".jpeg") != -1:
    print("image/jpeg")
elif file_name.find(".png") != -1:
    print("image/png")
elif file_name.find(".pdf") != -1:
    print("application/pdf")
elif file_name.find(".txt") != -1:
    print("text/plain")
elif file_name.find(".zip") != -1:
    print("application/zip")
else:
    print("application/octet-stream")