respones = input("Do you want to shut down the system? ")
def shutdown():
    if respones == "yes":
        print("SHUTTING DOWN")
    else:
        print("ABORTING SHUTDOWN")
shutdown()