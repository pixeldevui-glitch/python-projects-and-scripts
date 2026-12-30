"""Reverse a 25-Word Programming Sentence into a Symmetrical Diamond Shape."""

SENTENCE = (
    'Clean code turns simple ideas into fast apps while bugs hide '
    'until late nights when tired devs test every line and finally ship pure joy'
)


def reverse_diamond(sentence=SENTENCE):
    words = sentence.split()
    assert len(words) == 25, f'Expected 25 words, got {len(words)}'
    rev = words[::-1]
    widths = [1, 3, 5, 7, 5, 3, 1]  # 1 + 3 + 5 + 7 + 5 + 3 + 1 = 25 words!
    lines = []
    i = 0
    for w in widths:
        row = ' '.join(rev[i:i + w])
        lines.append(row.center(56))
        i += w
    return lines


if __name__ == '__main__':
    print('INPUT (25 words):')
    print(SENTENCE)
    print('\nREVERSED DIAMOND OUTPUT ([::-1] + [1, 3, 5, 7, 5, 3, 1]):\n')
    for line in reverse_diamond():
        print(line)
