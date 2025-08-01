import passgen
import argparse

def get_user_options():
    print("Welcome in diceware generation program")
    number_of_words = int(input("How many words should the passphrase contain?\n"))
    wordlist = input("What wordlist do you want to use? Leave blank if you want to use the default one.")

    return number_of_words, wordlist


def main():
    parser = argparse.ArgumentParser(prog="diceware.py",
                                     usage="python3 %(prog)s [-h] [-w NUMBER OF WORDS] [--wordlist=wordlist.txt]",
                                     description="Passphrase generator based on diceware method")
    parser.add_argument("-w", "--words", type=int, help="Number of words in passphrase")
    parser.add_argument("--wordlist", type=str, default="wordlist.txt", help="Wordlist used to generate the passphrase")
    parser.add_argument("-n", "--count", type=int, default=1,
                        help="How many passphrases to generate")
    parser.add_argument("-o", "--output", type=str,
                        help="Write passphrases to this file (one per line)")

    args = parser.parse_args()

    # interactive fallback if words not provided
    if args.words is None:
        args.words, args.wordlist = get_user_options()

    # generate the list of phrases
    phrases = [
        passgen.passphrase_generation(args.words, args.wordlist)
        for _ in range(args.count)
    ]

    # output to file or stdout
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write("\n".join(phrases))
        print(f"✅ Wrote {args.count} passphrases to {args.output}")
    else:
        print("\n".join(phrases))


if __name__ == '__main__':
    main()
