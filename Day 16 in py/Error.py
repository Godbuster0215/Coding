
def http_error(status):
    match status:
        case 400:
            return "Bad Request"
        case 404:
            return "Not Found"
        case 410:
            return "I'm a telepot"
        case _:
            return "Something's wrong with the internet"
        
print(http_error(200))
print(http_error(400))