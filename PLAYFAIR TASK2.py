import itertools
import time
from collections import Counter

def generate_matrix(keyword):
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    used = set()
    matrix = []

    for char in keyword.upper():
        char = 'I' if char == 'J' else char
        if char not in used and char in alphabet:
            matrix.append(char)
            used.add(char)

    for char in alphabet:
        if char not in used:
            matrix.append(char)
            used.add(char)

    return [matrix[i:i+5] for i in range(0, 25, 5)]


def find_pos(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c
    return -1, -1


def decrypt(ciphertext, matrix):
    plaintext = []

    for i in range(0, len(ciphertext), 2):
        if i + 1 >= len(ciphertext):
            break

        c1, c2 = ciphertext[i], ciphertext[i+1]
        r1, c1_pos = find_pos(matrix, c1)
        r2, c2_pos = find_pos(matrix, c2)

        if r1 == r2:
            plaintext.append(matrix[r1][(c1_pos - 1) % 5])
            plaintext.append(matrix[r2][(c2_pos - 1) % 5])

        elif c1_pos == c2_pos:
            plaintext.append(matrix[(r1 - 1) % 5][c1_pos])
            plaintext.append(matrix[(r2 - 1) % 5][c2_pos])

        else:
            plaintext.append(matrix[r1][c2_pos])
            plaintext.append(matrix[r2][c1_pos])

    return "".join(plaintext)


def frequency_analysis(text):
    return Counter(text)


ENGLISH_FREQ = "ETAOINSHRDLCUMWFGYPBVKJXQZ"


def score_text(text):
    score = 0
    if "THE" in text:
        score += 100
    if "AND" in text:
        score += 50
    for i, char in enumerate(ENGLISH_FREQ):
        score += text.count(char) * (26 - i)
    return score


def format_paragraphs(text, line_length=50, lines_per_paragraph=4):
    lines = [text[i:i+line_length] for i in range(0, len(text), line_length)]
    return "\n\n".join(
        "\n".join(lines[i:i+lines_per_paragraph])
        for i in range(0, len(lines), lines_per_paragraph)
    )


def main():
    start_time = time.time()

    ciphertext = ("AOKZADKNUDZOMHYLKCFKILPGLBANHOEWCHPVOZKZTBKOUFOHHKZTKBGKBLBKIPZMPMYDDIXBTPLCXNYQKETKKMLIITLHE"
                  "HWPYCKFITKRZPHOMWHPKZTYHPFHKHRZMTNPPHQWGPXBTPMTYFFDSUQKOICQOTSXBLBPGPZFDITPFBZIBLDHQYTEAKDRTM"
                  "ZFTHKOKEBLYPFKFDPHYUOZGNHOGOFQLYLBHFKGOSFGILSPMTPHQWOIKUTMZFEKTGOSGPYDZOKOSIHTAOKZYKKCFKQSKNT"
                  "ZHPFACFQFCHOFRCBLCETBKNTKPHCKHVGEUFHPPHOSFCOAFBQYIZGPHTZOBTSIPGHPGPZFDINKEKNQBLAEKZPYKUMKGRHK"
                  "ROKCFKRNHPQBHFFBTPIFQBKGTPPWIZWPFDRNHPQBHFOZPGPZSMQBZODOIPQKXPHOILWRCQOTSBKHKEKECBSIIDOFHKRZO"
                  "ZISIFHOILWRCQOTKHOBWGQPKEXPHOIRIFPHXBTHKOPKBMMZXNYQKECBSIIDOFHKQCKBSIIPHRGELBNVMAILSPIFAOEFOS"
                  "PHQWGPDVSIHKZODYZOKOHUBIBLHFPHUFQYMOGUGFCQWPHPDQUKYQHOUFSTOTOHONHPQBHFSIIDOFHKROYBPGPVHPQCQBO"
                  "KQPOTOSFBROZPVDQFZPIFOSOICQOTOHTSFPZEPGCPIFDVSIHKZODYZTTGOBKVEKXBPHUFQYMOGUGEFKBPPXDNGDSIIDOF"
                  "HKPTBITODIILQYKHOBWGQPOTOLGDZTDHXPKEZTQSTZIDSZSIHTTQIDEGOIDQQKOICQOTSXHPTHKOEGSIHTGEFKCETNOGS"
                  "ZPICPIFPHXBTHKOPKAGTMORIFZODOIPODZFPXPHBPFPDKOBHKWKDHQYOKQPOTLBQLEFKASICQTQIDEGEFTPIFTPYQZOMH"
                  "PHPVHKDIKXNYGPZTDHXPKECBSIHPGPUFQGMTKGXBQBHFXBPHOSZTSIIDOFHKPCWPHOIRIEXBPHXBTHKOKGXBQBHFRNYBD"
                  "HPHPVHKDIKXNYGPKEZTEKPIIZPGQKYBTHGLZPVDQFZPIFOSOICQOTOHTSFPZEPGCPIFPHQWGPPGTQKOBPZGSIKGXBQBHF"
                  "SIHTKGXBQBHFHOAODEHPSIIPGOHPQCKRGQKNSIFDZPIFOSOICQMTOKPISICQHOUFSTOTOSIFZOKGTPYLRUBQHOYTGKHKP"
                  "IACCMKHSIHTHTOKSOIDHPQBWGHOUFSTOTSHIDDVPHSIHKCQWPIKIQIFILWRCQLIKGXBQBHFTHXBPXBISICQOZHTOKPQNT"
                  "THANFGMTBLKTTKKHOSZTYTFDPIKGXBQBHFZGSIKZPOOKVMKEHFLISIFDSUQSKTTGCQHU")

    ciphertext = ciphertext.replace("J", "I")

    print("=" * 60)
    print("FREQUENCY ANALYSIS")
    print("=" * 60)

    freq = frequency_analysis(ciphertext)
    for letter, count in sorted(freq.items()):
        print(f"{letter}: {count}")

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    unique_matrices = {}

    for p in itertools.product(alphabet, repeat=3):
        key = "".join(p)
        mat = generate_matrix(key)
        flat = "".join(["".join(row) for row in mat])

        if flat not in unique_matrices:
            unique_matrices[flat] = key

    results = []

    for flat, key in unique_matrices.items():
        mat = [list(flat[i:i+5]) for i in range(0, 25, 5)]
        pt = decrypt(ciphertext, mat)
        score = score_text(pt)
        results.append((score, key, pt, mat))

    results.sort(reverse=True)
    best = results[0]

    print("\n" + "=" * 60)
    print("BEST RESULT FOUND")
    print("=" * 60)

    print(f"KEY: {best[1]} | SCORE: {best[0]}")

    print("\nPLAYFAIR MATRIX:")
    print("-" * 25)
    for row in best[3]:
        print("  ".join(row))
    print("-" * 25)

    print("\nPLAINTEXT:")
    print("=" * 60)
    print(format_paragraphs(best[2], 50, 4))

    print(f"\nTime: {time.time() - start_time:.2f} seconds")


if __name__ == "__main__":
    main()