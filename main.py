import pandas as pd
from collections import Counter
import sys


def main() -> None:
    if len(sys.argv) > 1:
        caminho_arquivo = sys.argv[1]
    else:
        raise Exception("Caminho do arquvivo nao expecificado!")

    df = pd.read_excel(caminho_arquivo, header=None)
    data = df.iloc[7:, 2:8]
    result = data.dropna(how="all").values.tolist()

    flat = [x for sub in result for x in sub]
    counts = Counter(flat)
    sorted_numbers = [num for num, _ in counts.most_common()]

    result_final = []
    used = set()
    for _ in range(3):
        array = []
        for num in sorted_numbers:
            if num not in used:
                array.append(num)
            if len(array) == 6:
                break
        used.update(array)
        result_final.append(array)
    print(result_final)

if __name__ == "__main__":
    main()
