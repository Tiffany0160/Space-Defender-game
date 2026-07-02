import random
import time

print("=== SPACE DEFENDER ===")
print("Defend Earth from alien attacks!\n")

# Player stats
health = 100
score = 0
shield = 0
wave = 1

# Game loop
while health > 0:

    print(f"\n--- WAVE {wave} ---")
    time.sleep(1)

    enemies = random.randint(1, 5)

    print(f"Aliens incoming: {enemies}")

    action = input("Choose action (fight / defend / run): ").lower()

    if action == "fight":
        success = random.randint(1, 100)

        if success > 40:
            gained = enemies * 10
            score += gained
            print(f"You defeated the aliens! +{gained} score")
        else:
            damage = enemies * 15
            if shield > 0:
                print("Shield absorbed some damage!")
                shield -= 10
                damage -= 10
            health -= damage
            print(f"You got hit! -{damage} health")

    elif action == "defend":
        shield_gain = random.randint(10, 30)
        shield += shield_gain
        print(f"Shield increased by {shield_gain}")

    elif action == "run":
        escape = random.randint(1, 100)
        if escape > 60:
            print("You escaped safely!")
        else:
            damage = 20
            health -= damage
            print(f"Escape failed! -{damage} health")

    else:
        print("Invalid action! You lost your turn.")

    # Random reward
    if random.randint(1, 100) > 70:
        bonus = random.randint(5, 20)
        shield += bonus
        print(f"⭐ Found shield boost +{bonus}")

    print(f"Health: {health} | Shield: {shield} | Score: {score}")

    wave += 1
    time.sleep(1)

print("\n💀 GAME OVER 💀")
print(f"Final Score: {score}")