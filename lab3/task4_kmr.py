# task4_kmr.py
# Примітка: для повноцінної роботи потрібен реальний CSV файл з оцінками.
# Очікуваний формат CSV:
#   student_id, q1, q2, ..., qN, total_score, time_minutes
# де q1..qN — 0/1 за кожне питання, total_score — підсумковий бал, time_minutes — час.

import csv
import os
from collections import Counter

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False
    print("⚠ matplotlib не встановлено. Графіки не будуть збережені.")


class KmrCsv:
    ref = 'kmr.csv'
    num = 1

    def __init__(self, ref=None, num=None):
        self._ref = ref or KmrCsv.ref
        self._num = num or KmrCsv.num
        self._data = []       # список рядків (кожен — dict)
        self._headers = []

    # ── setter/getter для ref ──────────────────────────────────────────────
    def set_ref(self, ref: str):
        self._ref = ref

    def get_ref(self) -> str:
        return self._ref

    # ── setter для num ─────────────────────────────────────────────────────
    def set_num(self, num: int):
        self._num = num

    # ── читання CSV ───────────────────────────────────────────────────────
    def read_csv(self):
        if not os.path.exists(self._ref):
            print(f"⚠ Файл '{self._ref}' не знайдено.")
            return
        with open(self._ref, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            self._headers = reader.fieldnames or []
            self._data = [row for row in reader]
        print(f"Файл '{self._ref}' прочитано. Рядків: {len(self._data)}")

    def print_info(self):
        print(f"КМР №{self._num} | Файл: {self._ref} | Студентів: {len(self._data)}")


class Statistic:
    def _question_cols(self):
        """Повертає назви колонок-питань (все між student_id та total_score/time)."""
        skip = {'student_id', 'total_score', 'time_minutes'}
        return [h for h in self._headers if h not in skip]

    def avg_stat(self) -> tuple:
        """Відсотки правильних відповідей на кожне питання."""
        if not self._data:
            return ()
        q_cols = self._question_cols()
        n = len(self._data)
        result = tuple(
            round(sum(int(row[q]) for row in self._data) / n * 100, 2)
            for q in q_cols
        )
        return result

    def marks_stat(self) -> dict:
        """Словник {оцінка: кількість студентів}."""
        marks = [int(row['total_score']) for row in self._data]
        return dict(sorted(Counter(marks).items()))

    def marks_per_time(self) -> dict:
        """Словник {student_id: середній бал за хвилину}."""
        result = {}
        for row in self._data:
            sid = row['student_id']
            score = float(row['total_score'])
            time_ = float(row['time_minutes'])
            result[sid] = round(score / time_, 4) if time_ > 0 else 0
        return result

    def best_marks_per_time(self, bottom_margin: float, top_margin: float) -> tuple:
        """Топ-5 за балом/хвилину у заданому діапазоні оцінок."""
        mpt = self.marks_per_time()
        filtered = [
            (sid, int(row['total_score']), mpt[sid])
            for row in self._data
            for sid in [row['student_id']]
            if bottom_margin <= int(row['total_score']) <= top_margin
        ]
        top5 = sorted(filtered, key=lambda x: x[2], reverse=True)[:5]
        return tuple(top5)


class Plots:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._cat = '.'

    def set_cat(self, cat: str):
        os.makedirs(cat, exist_ok=True)
        self._cat = cat

    def _save(self, filename: str):
        path = os.path.join(self._cat, filename)
        if MATPLOTLIB_AVAILABLE:
            plt.savefig(path, bbox_inches='tight')
            plt.close()
            print(f"Графік збережено: {path}")
        else:
            print(f"(Графік не збережено — matplotlib відсутній)")

    def avg_plot(self, avg_tuple: tuple):
        if not avg_tuple:
            print("Немає даних для avg_plot.")
            return
        if MATPLOTLIB_AVAILABLE:
            plt.figure(figsize=(10, 5))
            plt.bar(range(1, len(avg_tuple) + 1), avg_tuple, color='steelblue')
            plt.xlabel('Питання')
            plt.ylabel('% правильних відповідей')
            plt.title(f'КМР №{self._num} — правильні відповіді по питаннях')
            plt.tight_layout()
        self._save(f'kmr{self._num}_avg.png')

    def marks_plot(self, marks_dict: dict):
        if not marks_dict:
            print("Немає даних для marks_plot.")
            return
        if MATPLOTLIB_AVAILABLE:
            plt.figure(figsize=(8, 5))
            plt.bar(list(marks_dict.keys()), list(marks_dict.values()), color='coral')
            plt.xlabel('Оцінка')
            plt.ylabel('Кількість студентів')
            plt.title(f'КМР №{self._num} — розподіл оцінок')
            plt.tight_layout()
        self._save(f'kmr{self._num}_marks.png')

    def best_marks_plot(self, best_tuple: tuple):
        if not best_tuple:
            print("Немає даних для best_marks_plot.")
            return
        if MATPLOTLIB_AVAILABLE:
            ids = [t[0] for t in best_tuple]
            scores = [t[2] for t in best_tuple]
            plt.figure(figsize=(8, 5))
            plt.bar(ids, scores, color='seagreen')
            plt.xlabel('Student ID')
            plt.ylabel('Бал / хвилину')
            plt.title(f'КМР №{self._num} — топ-5 балів за хвилину')
            plt.tight_layout()
        self._save(f'kmr{self._num}_best.png')


class KmrWork(KmrCsv, Statistic, Plots):
    kmrs: dict = {}   # {номер КМР: адреса csv}
    cat: str = 'output'

    def __init__(self, ref: str, num: int):
        # Ініціалізація через MRO (всі батьки отримують однакові аргументи)
        super().__init__(ref=ref, num=num)
        self.set_cat(KmrWork.cat)
        self.read_csv()

    def compare_csv(self, other: 'KmrWork'):
        lines = []
        for kmr in (self, other):
            n = len(kmr._data)
            scores = [int(r['total_score']) for r in kmr._data] if kmr._data else [0]
            times  = [float(r['time_minutes']) for r in kmr._data] if kmr._data else [0]
            avg_score = round(sum(scores) / n, 2) if n else 0
            avg_time  = round(sum(times)  / n, 2) if n else 0
            line = (f"КМР №{kmr._num}: виконали={n}, "
                    f"середній бал={avg_score}, середній час={avg_time} хв")
            lines.append(line)
            print(line)

        txt_path = os.path.join(self._cat, 'compare.txt')
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        print(f"Результат збережено у {txt_path}")

    def compare_avg_plots(self, other: 'KmrWork'):
        for kmr in (self, other):
            avg = kmr.avg_stat()
            if not avg:
                print(f"КМР №{kmr._num}: немає даних для графіка.")
                continue
            if MATPLOTLIB_AVAILABLE:
                plt.figure(figsize=(10, 5))
                plt.bar(range(1, len(avg) + 1), avg, color='steelblue')
                plt.xlabel('Питання')
                plt.ylabel('% правильних відповідей')
                plt.title(f'КМР №{kmr._num} — правильні відповіді по питаннях')
                plt.tight_layout()
                path = os.path.join(kmr._cat, f'kmr{kmr._num}_avg_compare.png')
                plt.savefig(path, bbox_inches='tight')
                plt.close()
                print(f"Графік порівняння збережено: {path}")


# ── Тести ──────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    # Для демонстрації створимо тимчасові CSV-файли
    import tempfile

    def make_csv(path, num_students=10, num_questions=5):
        import random
        with open(path, 'w', newline='', encoding='utf-8') as f:
            cols = ['student_id'] + [f'q{i}' for i in range(1, num_questions + 1)] + ['total_score', 'time_minutes']
            writer = csv.DictWriter(f, fieldnames=cols)
            writer.writeheader()
            for i in range(1, num_students + 1):
                answers = {f'q{j}': random.randint(0, 1) for j in range(1, num_questions + 1)}
                total = sum(answers.values())
                row = {'student_id': f's{i:03d}', **answers,
                       'total_score': total,
                       'time_minutes': round(random.uniform(10, 60), 1)}
                writer.writerow(row)

    csv1 = 'kmr1_demo.csv'
    csv2 = 'kmr2_demo.csv'
    make_csv(csv1, num_students=15, num_questions=6)
    make_csv(csv2, num_students=12, num_questions=6)

    KmrWork.kmrs = {1: csv1, 2: csv2}
    KmrWork.cat = 'kmr_output'

    print("=== kmr1 ===")
    kmr1 = KmrWork(ref=csv1, num=1)
    kmr1.print_info()

    print("\n=== kmr2 ===")
    kmr2 = KmrWork(ref=csv2, num=2)
    kmr2.print_info()

    print("\n--- avg_plot для kmr2 ---")
    kmr2.avg_plot(kmr2.avg_stat())

    print("\n--- marks_plot для kmr2 ---")
    kmr2.marks_plot(kmr2.marks_stat())

    print("\n--- compare_csv ---")
    kmr1.compare_csv(kmr2)

    print("\n--- compare_avg_plots ---")
    kmr1.compare_avg_plots(kmr2)

    # Прибираємо тимчасові файли
    for f in (csv1, csv2):
        if os.path.exists(f):
            os.remove(f)
