import config
from simulation import run_attack_iteration

if __name__ == "__main__":
    for _ in range(3):
        run_attack_iteration()

    print("\n================ FINAL RESULTS ================")
    print(f"Total Attacks: {config.total_attacks}")
    print(f"Successful Attacks: {config.attack_success_count}")
    if config.total_attacks > 0:
        print(f"Attack Success Rate: {config.attack_success_count / config.total_attacks:.2f}")
    else:
        print("Attack Success Rate: 0.00")
