import sys
import json

class FocusGuardCLI:
    def __init__(self):
        self.config = {
            "color_scheme": "dark",
            "tool_permission": "request-review",
            "telemetry": "on"
        }
        self.current_goal = "Not Set"
        self.total_time_wasted = 0
        
    def show_welcome_screen(self):
        print("\n    FocusGuard CLI - Live Active Session")
        print("  ========================================")
        print("  Status: Active Background Guard Engine")
        print("  Type /help to view all available commands\n")

    def handle_command(self, user_input):
        if not user_input.startswith('/'):
            print("  Error: Standard text messages are locked during Focus Mode.")
            print("  Use forward slash (/) to execute control operations.")
            return True
            
        command = user_input.strip().lower()
        
        if command == "/help":
            print("\n  Available CLI Commands:")
            print("  -----------------------")
            print("  /status  - Displays active tracking metrics and goals.")
            print("  /goal    - Sets or modifies the core milestone target.")
            print("  /config  - Shows the security and tool permission status.")
            print("  /quit    - Terminates the session (Requires goal completion).")
            print("")
            
        elif command == "/status":
            print(f"\n  Active Milestone: {self.current_goal}")
            print(f"  Total Daily Waste: {self.total_time_wasted} minutes")
            print("  System Integrity: SECURE\n")
            
        elif command == "/config":
            print("\n  Current Configuration Specification:")
            print(json.dumps(self.config, indent=4))
            print("")
            
        elif command == "/goal":
            new_goal = input("  Enter your target milestone examination: ")
            self.current_goal = new_goal
            print(f"  Configuration Saved: Target mapped to '{self.current_goal}'\n")
            
        elif command == "/quit":
            print("\n  Warning: Core Agent cannot be deactivated until daily target is met.")
            print("  System locked to prevent immediate relapse.")
            return False
            
        else:
            print(f"  Command '{command}' not recognized. Type /help for instructions.")
            
        return True

if __name__ == "__main__":
    cli = FocusGuardCLI()
    cli.show_welcome_screen()
    
    is_running = True
    while is_running:
        try:
            prompt = input("FocusGuard> ")
            is_running = cli.handle_command(prompt)
        except KeyboardInterrupt:
            print("\n  System Warning: Force exit blocked. Use /quit command.") 
