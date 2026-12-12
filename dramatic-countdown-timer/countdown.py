import time
import os
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
def dramatic_countdown():
    print("\n" +  "🌟" * 20)
    print("🎬 DRAMATIC COUNTDOWN TIMER 🎬")
    print("🌟" * 20)

    print("\n⏰ Every second brings us closer...")
    print("🚀 Are you ready? Let's begin!")

    try:
        seconds = int(input("\n⏳ Enter countdown time in seconds: "))
        if seconds <= 0:
            print("\n⚠️ Please enter a positive number!")
            return
        print("\n💥 Countdown Starting ...")
        time.sleep(1)

        for i in range(seconds, 0, -1):
            print(f"\n   ✨  {i}  ✨")
            time.sleep(1)
        print("\n" +  "🎉" * 10)
        print(" 🚨 TIME'S UP! 🚨")
        print(" 💥THE COUNTDOWN HAS ENDED!💥")
        print("\n" + " 🎉" * 10)
    except ValueError:
        print("\nInvalid input. Please enter numbers only.")


def main():
    while True:
        clear_screen()
        dramatic_countdown()
        choice = input("Do you want to run the countdown again? (yes/no): ").lower()
        if choice != 'yes':
            print("\n👋 Thanks for using our Dramatic Countdown Timer!")
            print("✨ Have a wonderful day! ✨")
            print("Byebye!👋🏼 🫶🏼")
            break
if __name__ == "__main__":
    main() 