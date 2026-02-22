class Foo:
    def __init__(self, name):
        self.name = name

    def foo(self, param1=None, param2=None):
        print(f"Hello, {self.name}!")
        return f"Hello, {self.name}!"


if __name__ == "__main__":
    foo_instance = Foo("World")
    result = foo_instance.foo(
        param1="This is a test parameter.",
        param2="This is another test parameter.",
    )
    print(result)

    foo2 = sa.UniqueConstraint("hello")
