
def check_policy(expected_policy, gateway_policies):

    results = {}

    for gateway, actual_policy in gateway_policies.items():

        if actual_policy == expected_policy:
            results[gateway] = "CONSISTENT"
        else:
            results[gateway] = "INCONSISTENT"

    return results


expected_policy = {
    "source_ip": "192.168.1.10",
    "port": 80,
    "action": "BLOCK"
}

gateway_policies = {
    "GW1": {"source_ip": "192.168.1.10", "port": 80, "action": "BLOCK"},
    "GW2": {"source_ip": "192.168.1.10", "port": 80, "action": "BLOCK"},
    "GW3": {"source_ip": "192.168.1.10", "port": 80, "action": "ALLOW"},
    "GW4": {"source_ip": "192.168.1.10", "port": 80, "action": "BLOCK"}
}

results = check_policy(expected_policy, gateway_policies)

for gateway, status in results.items():
    print(gateway, ":", status)

    if status == "INCONSISTENT":
        print("ALERT:", gateway, "has a security policy mismatch!")