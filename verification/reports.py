
from policy_checker import check_policy, expected_policy, gateway_policies


def generate_report(results):

    print("\n===== TRUSTPATH VERIFICATION REPORT =====")

    total = len(results)
    consistent = 0
    inconsistent = 0

    for gateway, status in results.items():
        print(gateway, ":", status)

        if status == "CONSISTENT":
            consistent += 1
        else:
            inconsistent += 1

    print("----------------------------------------")
    print("Total Gateways:", total)
    print("Consistent Gateways:", consistent)
    print("Inconsistent Gateways:", inconsistent)

    if inconsistent == 0:
        print("Overall Status: ALL GATEWAYS SECURE")
    else:
        print("Overall Status: SECURITY ISSUES DETECTED")

from policy_checker import check_policy, expected_policy, gateway_policies

results = check_policy(expected_policy, gateway_policies)
generate_report(results)
