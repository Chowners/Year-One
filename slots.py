import random
symbols = ["🍒", "🍋", "🔔", "💎", "7", "🍀"]
print("🎰 Welcome to the Slot Machine! 🎰")
while True:
    spin = random.choices(symbols, k=3)
    print("\nSpinning...")
    print(f"\n| {spin[0]} | {spin[1]} | {spin[2]} |")
    if spin[0] == spin[1] == spin[2]:
        print("\n🎉 JACKPOT! All three match!")
    elif spin[0] == spin[1] or spin[0] == spin[2] or spin[1] == spin[2]:
        print("\n✨ Two symbols match! Not bad!")
    else:
        print("\n🙁 No match. Try again!")
    choice = input("\nPlay again? (y/n): ").strip().lower()
    if choice != 'y':
        print("\nThanks for playing! 🎲")
        break