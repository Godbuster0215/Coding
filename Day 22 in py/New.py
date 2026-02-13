# functions


def my_function(**kid):
    print(kid)

my_function(fname = "Tobias")

def my_function(title, *args, **kwargs):
    print("Title:", title)
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Ohio")