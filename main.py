from console_view import ConsoleView
from controller import Controller

def main():
    view = ConsoleView()
    ctrl = Controller(view)

    while True:
        view.print_menu()
        cmd = view.prompt("Select: ")

        match cmd:
            case "1": ctrl.cmd_input_seq()
            case "2": ctrl.cmd_validate()
            case "3": ctrl.cmd_transcribe()
            case "4": ctrl.cmd_rev_transcribe()
            case "5": ctrl.cmd_rev_comp()
            case "6": ctrl.cmd_gc_len()
            case "7": ctrl.cmd_translate()
            case "8": ctrl.cmd_orfs()
            case "9": ctrl.cmd_mutate()
            case "0": break
            case _: view.show("Unknown command!")

if __name__ == "__main__":
    main()
