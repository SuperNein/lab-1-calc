from src.calculator import calc

def main() -> None:
    """
    Main entry point for the application.
    :return: None
    """
    while True:
        expression = input('Enter expression: ')
        if expression == 'exit':
            exit()

        try:
            print('>>', calc(expression))
        except Exception as e:
            print(f'Error: {e}')


if __name__ == "__main__":
    main()
