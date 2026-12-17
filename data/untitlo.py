import re

from cslavonic.convert import expand_titlo


def untitlo(word):
    expansion = expand_titlo(word)
    return word if re.search(r'\d', expansion) else expansion  # numerals stay as written: tocivic drops them


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser(description='Expands titlo')
    parser.add_argument('-i', '--input', default='cu-words-errata.txt')
    parser.add_argument('-o', '--output', default='cu-words-untitlo.txt')

    args = parser.parse_args()

    with open(args.input, encoding='utf-8') as f:
        dataset = [l.strip().split() for l in f]

    print(f'Loaded {len(dataset)} words')

    with open(args.output, 'w', encoding='utf-8') as f:
        for word, count in dataset:
            f.write(f'{word}\t{untitlo(word)}\t{count}\n')
