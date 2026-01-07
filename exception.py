try:
    a=10/4
except Exception as e:
    print(e)
else:
    print("the value is ",a)
finally:
    print("exception is clear")