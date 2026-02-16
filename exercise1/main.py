from src.commander import Commander


def main() -> None:

    
    cmd = Commander()

    
    warrior = cmd.create_warrior()
    wizard = cmd.create_wizard()

   
    group = cmd.create_group()

    
    group.add(warrior)
    group.add(wizard)

   
    group.move(10, 2)
    print("\n--- DISPLAY GROUP ---")
    group.display()

    print("\n--- ATTACK TEST ---")
    warrior.attack(wizard)

    print("\n--- WIZARD AFTER DAMAGE ---")
    wizard.display()

    print("\n--- REST TEST ---")
    wizard.rest(20)
    wizard.display()



if __name__ == "__main__":
    main()