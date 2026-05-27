devices = ["switch1", "switch2", "switch3"]
vlan = input("Enter the VLAN number: ")
def connect(device):
    print(f"creating VLAN {vlan} on {device}")
for device in devices:
    connect(device)