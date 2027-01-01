# Temporary in-memory policy storage
policies = []

# Gateway information
gateways = [
    {"id": "GW1", "status": "READY", "policies": []},
    {"id": "GW2", "status": "READY", "policies": []},
    {"id": "GW3", "status": "READY", "policies": []},
    {"id": "GW4", "status": "READY", "policies": []}
]


def get_gateway_status():
    return gateways


def add_policy(source_ip, port, action):
    policy = {
        "id": len(policies) + 1,
        "source_ip": source_ip,
        "port": port,
        "action": action
    }

    policies.append(policy)
    return policy


def get_all_policies():
    return policies


def deploy_policy(policy_id):
    policy = next(
        (p for p in policies if p["id"] == policy_id),
        None
    )

    if policy is None:
        return {"error": "Policy not found"}

    results = []

    for gateway in gateways:
        gateway["policies"].append(policy.copy())

        results.append({
            "gateway_id": gateway["id"],
            "status": "DEPLOYED"
        })

    return {
        "message": "Policy deployed successfully",
        "results": results
    }