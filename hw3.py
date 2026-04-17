def print_mirrored_triangle(height: int) -> None:
    for i in range(1, height + 1):
        spaces = height - i
        stars = i
        print(' ' * spaces + '* ' * stars)


def main() -> None:
    try:
        n = int(input('Enter the height of the mirrored right-angled triangle: '))
        if n <= 0:
            raise ValueError
    except ValueError:
        print('Please enter a positive integer.')
        return

    print_mirrored_triangle(n)


if __name__ == '__main__':
    main()
