import os
import re
import math
import itertools
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

# ==============================================================================
# 1. TARJIMALAR LUG'ATI (UZ / EN / RU)
# ==============================================================================

TRANS = {
    'uz': {
        'empty_set': "∅ (Bo'sh to'plam)",
        'not_a_set': "Ifoda natijasi to'plam emas",
        'expr_err': "Ifodada xato",
        'step1': "1-qadam: Jami {n} ta to'plam kiritildi: {names}.",
        'step2': "2-qadam: Umumiy Universum U = {u} (jami {cnt} ta element).",
        'step3': "3-qadam: Maxsus ifoda '{expr}' hisoblandi → {res}",
        'custom_op': "✨ Kiritilgan amal: {expr}",
        'union': "Birlashma ({a} ∪ {b})",
        'all_union': "Barcha {n} ta to'plam birlashmasi ({all})",
        'inter': "Kesishma ({a} ∩ {b})",
        'all_inter': "Barcha {n} ta to'plam kesishmasi ({all})",
        'diff': "Ayirma ({a} \\ {b})",
        'symdiff': "Simmetrik ayirma ({a} △ {b})",
        'all_symdiff': "Umumiy simmetrik ayirma ({all})",
        'comp': "To'ldiruvchi ({nm}̄ = U \\ {nm})",
        'cart': "Dekart ko'paytma ({a} × {b}) [|A×B|={sz}]",
        'power': "Bulian P({a}) [|P({a})|={sz}]",
        'power_big': "Bulian P({a}) quvvati",
        'power_big_val': "2^{n} = {sz} ta qism to'plam",
        'dm1': "Umumiy De Morgan 1: ¬({all})",
        'dm2': "Umumiy De Morgan 2: ¬({all})",
        'partition': "Sinflarga bo'lish (Partition)",
        'part_yes': "Ha, U ni sinflarga bo'ladi ✔",
        'part_no': "Yo'q (kesishma bor yoki U to'liq qoplanmagan)",
        'kmap_big': "Karno jadvali 2–4 o'zgaruvchi uchun chiziladi (SDNF/SKNF to'liq hisoblandi)",
        'logic_err': "Formula sintaksisida xato: {err}. Namuna: (A ∧ B) ∨ (¬A → C)",
        'tautology': "Tavtologiya (Aynan chin — barcha satrlarda 1)",
        'contradiction': "Ziddiyat (Aynan yolg'on — barcha satrlarda 0)",
        'satisfiable': "Bajariluvchi formula ({t} ta chin, {f} ta yolg'on)",
        'post_t0': "T0 (0 ni saqlovchi)",
        'post_t1': "T1 (1 ni saqlovchi)",
        'post_s': "S (O'z-o'ziga ikkilangan)",
        'post_m': "M (Monoton)",
        'post_l': "L (Chiziqli)",
        'not_eq_rel': "Ekvivalentlik munosabati emas",
        'rel_ref': "Refleksivlik",
        'rel_ref_y': "Barcha (x,x) mavjud.",
        'rel_ref_n': "Yo'q: {miss}",
        'rel_antiref': "Antirefleksivlik",
        'rel_antiref_y': "Hech bir (x,x) yo'q.",
        'rel_antiref_n': "Bor: {pres}",
        'rel_sym': "Simmetriklik",
        'rel_sym_y': "Har (a,b) uchun (b,a) bor.",
        'rel_sym_n': "Teskari yo'q: {miss}",
        'rel_antisym': "Antisimmetriklik",
        'rel_antisym_y': "Qarama-qarshi juftlik yo'q.",
        'rel_antisym_n': "Buzilgan: {viol}",
        'rel_trans': "Tranzitivlik",
        'rel_trans_y': "O'tishlar yopiq.",
        'rel_trans_n': "Yetishmaydi: {miss}",
        'rel_eq': "Ekvivalentlik",
        'rel_eq_r': "Refleksiv + Simmetrik + Tranzitiv",
        'rel_poset': "Qisman tartib",
        'rel_poset_r': "Refleksiv + Antisimmetrik + Tranzitiv",
        'rel_func': "Akslantirish / Biyeksiya",
        'rel_func_r': "Funksiya:{f} | Inyeksiya:{i} | Syuryeksiya:{s} | Biyeksiya:{b}",
        'no_data': "Ma'lumot yo'q",
        'euler_cyc': "Eyler sikli mavjud (barcha darajalar juft).",
        'euler_path': "Eyler yo'li mavjud (toq tugunlar: {odd}).",
        'euler_no': "Eyler yo'li/sikli yo'q ({cnt} ta toq tugun).",
        'deuler_yes': "Yo'naltirilgan Eyler sikli mavjud.",
        'deuler_no': "Yo'naltirilgan Eyler sikli yo'q.",
        'perm_n': "O'rin almashtirish P({n}) = {n}!",
        'arr_nk': "O'rinlashtirish A({n}, {k}) = {n}!/({n}-{k})!",
        'comb_nk': "Guruhlash C({n}, {k}) = {n}!/({k}!·({n}-{k})!)",
        'arr_rep': "Takroriy o'rinlashtirish Ā({n}, {k}) = {n}^{k}",
        'comb_rep': "Takroriy guruhlash C̄({n}, {k}) = C({nk1}, {k})",
        'derang': "Tartibsizliklar (Subfaktorial !{n})",
        'catalan': "Katalan soni Cat({n})",
        'binom_big': "Jami {cnt} ta hadli yoyilma"
    },
    'en': {
        'empty_set': "∅ (Empty set)",
        'not_a_set': "Expression result is not a set",
        'expr_err': "Expression error",
        'step1': "Step 1: Total {n} sets entered: {names}.",
        'step2': "Step 2: Universal set U = {u} ({cnt} elements total).",
        'step3': "Step 3: Custom expression '{expr}' evaluated → {res}",
        'custom_op': "✨ Custom operation: {expr}",
        'union': "Union ({a} ∪ {b})",
        'all_union': "Union of all {n} sets ({all})",
        'inter': "Intersection ({a} ∩ {b})",
        'all_inter': "Intersection of all {n} sets ({all})",
        'diff': "Difference ({a} \\ {b})",
        'symdiff': "Symmetric difference ({a} △ {b})",
        'all_symdiff': "Total symmetric difference ({all})",
        'comp': "Complement ({nm}̄ = U \\ {nm})",
        'cart': "Cartesian product ({a} × {b}) [|A×B|={sz}]",
        'power': "Power set P({a}) [|P({a})|={sz}]",
        'power_big': "Power set P({a}) cardinality",
        'power_big_val': "2^{n} = {sz} subsets",
        'dm1': "General De Morgan 1: ¬({all})",
        'dm2': "General De Morgan 2: ¬({all})",
        'partition': "Set Partition",
        'part_yes': "Yes, forms a partition of U ✔",
        'part_no': "No (sets overlap or do not cover U)",
        'kmap_big': "Karnaugh map is drawn for 2–4 variables (SDNF/SCNF fully computed)",
        'logic_err': "Formula syntax error: {err}. Example: (A ∧ B) ∨ (¬A → C)",
        'tautology': "Tautology (Always true — 1 in all rows)",
        'contradiction': "Contradiction (Always false — 0 in all rows)",
        'satisfiable': "Satisfiable formula ({t} true, {f} false)",
        'post_t0': "T0 (Preserves 0)",
        'post_t1': "T1 (Preserves 1)",
        'post_s': "S (Self-dual)",
        'post_m': "M (Monotone)",
        'post_l': "L (Linear)",
        'not_eq_rel': "Not an equivalence relation",
        'rel_ref': "Reflexive",
        'rel_ref_y': "All (x,x) are present.",
        'rel_ref_n': "Missing: {miss}",
        'rel_antiref': "Irreflexive",
        'rel_antiref_y': "No (x,x) present.",
        'rel_antiref_n': "Present: {pres}",
        'rel_sym': "Symmetric",
        'rel_sym_y': "For every (a,b), (b,a) exists.",
        'rel_sym_n': "Missing reverse: {miss}",
        'rel_antisym': "Antisymmetric",
        'rel_antisym_y': "No opposing pairs.",
        'rel_antisym_n': "Violated by: {viol}",
        'rel_trans': "Transitive",
        'rel_trans_y': "Transitive closure holds.",
        'rel_trans_n': "Missing: {miss}",
        'rel_eq': "Equivalence",
        'rel_eq_r': "Reflexive + Symmetric + Transitive",
        'rel_poset': "Partial Order",
        'rel_poset_r': "Reflexive + Antisymmetric + Transitive",
        'rel_func': "Mapping / Bijection",
        'rel_func_r': "Function:{f} | Injective:{i} | Surjective:{s} | Bijective:{b}",
        'no_data': "No data",
        'euler_cyc': "Eulerian circuit exists (all degrees even).",
        'euler_path': "Eulerian path exists (odd vertices: {odd}).",
        'euler_no': "No Eulerian path/circuit ({cnt} odd vertices).",
        'deuler_yes': "Directed Eulerian circuit exists.",
        'deuler_no': "No directed Eulerian circuit.",
        'perm_n': "Permutation P({n}) = {n}!",
        'arr_nk': "k-Permutation A({n}, {k}) = {n}!/({n}-{k})!",
        'comb_nk': "Combination C({n}, {k}) = {n}!/({k}!·({n}-{k})!)",
        'arr_rep': "Permutation with repetition Ā({n}, {k}) = {n}^{k}",
        'comb_rep': "Combination with repetition C̄({n}, {k}) = C({nk1}, {k})",
        'derang': "Derangements (Subfactorial !{n})",
        'catalan': "Catalan number Cat({n})",
        'binom_big': "Expansion with {cnt} terms"
    },
    'ru': {
        'empty_set': "∅ (Пустое множество)",
        'not_a_set': "Результат выражения не является множеством",
        'expr_err': "Ошибка в выражении",
        'step1': "Шаг 1: Введено множеств: {n} ({names}).",
        'step2': "Шаг 2: Универсум U = {u} (всего {cnt} элементов).",
        'step3': "Шаг 3: Вычислено выражение '{expr}' → {res}",
        'custom_op': "✨ Пользовательское выражение: {expr}",
        'union': "Объединение ({a} ∪ {b})",
        'all_union': "Объединение всех {n} множеств ({all})",
        'inter': "Пересечение ({a} ∩ {b})",
        'all_inter': "Пересечение всех {n} множеств ({all})",
        'diff': "Разность ({a} \\ {b})",
        'symdiff': "Симметрическая разность ({a} △ {b})",
        'all_symdiff': "Общая симметрическая разность ({all})",
        'comp': "Дополнение ({nm}̄ = U \\ {nm})",
        'cart': "Декартово произведение ({a} × {b}) [|A×B|={sz}]",
        'power': "Булеан P({a}) [|P({a})|={sz}]",
        'power_big': "Мощность булеана P({a})",
        'power_big_val': "2^{n} = {sz} подмножеств",
        'dm1': "Закон де Моргана 1: ¬({all})",
        'dm2': "Закон де Моргана 2: ¬({all})",
        'partition': "Разбиение множества (Partition)",
        'part_yes': "Да, образует разбиение U ✔",
        'part_no': "Нет (есть пересечения или U покрыто не полностью)",
        'kmap_big': "Карта Карно строится для 2–4 переменных (СДНФ/СКНФ вычислены)",
        'logic_err': "Ошибка синтаксиса формулы: {err}. Пример: (A ∧ B) ∨ (¬A → C)",
        'tautology': "Тавтология (Тождественно истинна — везде 1)",
        'contradiction': "Противоречие (Тождественно ложна — везде 0)",
        'satisfiable': "Выполнимая формула ({t} истинных, {f} ложных)",
        'post_t0': "T0 (Сохраняющая 0)",
        'post_t1': "T1 (Сохраняющая 1)",
        'post_s': "S (Самодвойственная)",
        'post_m': "M (Монотонная)",
        'post_l': "L (Линейная)",
        'not_eq_rel': "Не является отношением эквивалентности",
        'rel_ref': "Рефлексивность",
        'rel_ref_y': "Все пары (x,x) присутствуют.",
        'rel_ref_n': "Отсутствуют: {miss}",
        'rel_antiref': "Антирефлексивность",
        'rel_antiref_y': "Нет ни одной пары (x,x).",
        'rel_antiref_n': "Присутствуют: {pres}",
        'rel_sym': "Симметричность",
        'rel_sym_y': "Для каждой (a,b) есть (b,a).",
        'rel_sym_n': "Нет обратных: {miss}",
        'rel_antisym': "Антисимметричность",
        'rel_antisym_y': "Противоположных пар нет.",
        'rel_antisym_n': "Нарушено для: {viol}",
        'rel_trans': "Транзитивность",
        'rel_trans_y': "Транзитивное замыкание выполнено.",
        'rel_trans_n': "Не хватает: {miss}",
        'rel_eq': "Эквивалентность",
        'rel_eq_r': "Рефлексивность + Симметричность + Транзитивность",
        'rel_poset': "Частичный порядок",
        'rel_poset_r': "Рефлексивность + Антисимметричность + Транзитивность",
        'rel_func': "Отображение / Биекция",
        'rel_func_r': "Функция:{f} | Инъекция:{i} | Сюръекция:{s} | Биекция:{b}",
        'no_data': "Нет данных",
        'euler_cyc': "Эйлеров цикл существует (все степени чётные).",
        'euler_path': "Эйлеров путь существует (нечётные вершины: {odd}).",
        'euler_no': "Эйлерова пути/цикла нет ({cnt} нечётных вершин).",
        'deuler_yes': "Ориентированный эйлеров цикл существует.",
        'deuler_no': "Ориентированного эйлерова цикла нет.",
        'perm_n': "Перестановки P({n}) = {n}!",
        'arr_nk': "Размещения A({n}, {k}) = {n}!/({n}-{k})!",
        'comb_nk': "Сочетания C({n}, {k}) = {n}!/({k}!·({n}-{k})!)",
        'arr_rep': "Размещения с повторениями Ā({n}, {k}) = {n}^{k}",
        'comb_rep': "Сочетания с повторениями C̄({n}, {k}) = C({nk1}, {k})",
        'derang': "Беспорядки (Субфакториал !{n})",
        'catalan': "Число Каталана Cat({n})",
        'binom_big': "Разложение из {cnt} слагаемых"
    }
}

def tr(lang, key, **kwargs):
    d = TRANS.get(lang, TRANS['uz'])
    txt = d.get(key, TRANS['uz'].get(key, key))
    return txt.format(**kwargs) if kwargs else txt


# ==============================================================================
# 2. YORDAMCHI PARSERLAR VA XAVFSIZ HISOBLASH
# ==============================================================================

def parse_set(raw: str):
    if not raw or not str(raw).strip():
        return []
    items = [x.strip() for x in str(raw).replace('{', '').replace('}', '').split(',') if x.strip()]
    seen, res = set(), []
    for it in items:
        if it not in seen:
            seen.add(it)
            res.append(it)
    return res

def sort_elems(s):
    try:
        return sorted(list(s), key=lambda x: (0, float(x)) if str(x).replace('.', '', 1).lstrip('-').isdigit() else (1, str(x)))
    except Exception:
        return sorted(list(s), key=str)

def fmt_set(s, lang='uz'):
    if not s:
        return tr(lang, 'empty_set')
    return "{ " + ", ".join(sort_elems(s)) + " }"

def eval_custom_set_expr(expr: str, sets_map: dict, U: set, lang='uz'):
    if not expr or not expr.strip():
        return None, ""
    clean = expr.strip()
    clean = clean.replace('∪', '|').replace('+', '|').replace(' or ', '|')
    clean = clean.replace('∩', '&').replace('*', '&').replace(' and ', '&')
    clean = clean.replace('\\', '-').replace('∖', '-')
    clean = clean.replace('△', '^').replace('⊕', '^')
    clean = re.sub(r'\s+U\s+', ' | ', clean)

    for name in sorted(sets_map.keys(), key=len, reverse=True):
        clean = re.sub(rf"\b{re.escape(name)}'", f"(U - {name})", clean)
        clean = re.sub(rf"[~¬!]\s*{re.escape(name)}\b", f"(U - {name})", clean)

    env = {"__builtins__": None, "U": U}
    for k, v in sets_map.items():
        env[k] = v
    try:
        res = eval(clean, {"__builtins__": None}, env)
        if isinstance(res, set):
            return res, fmt_set(res, lang)
        return None, tr(lang, 'not_a_set')
    except Exception as e:
        return None, f"{tr(lang, 'expr_err')}: {str(e)}"


# ==============================================================================
# 3. BO'LIMLAR LOGIKASI
# ==============================================================================

def solve_sets_all(data, lang='uz'):
    raw_sets = data.get('setsList', [
        {"name": "A", "val": "1, 2, 3, 4"},
        {"name": "B", "val": "3, 4, 5, 6"},
        {"name": "C", "val": "4, 6, 7"}
    ])
    U_list = parse_set(data.get('setU', '1, 2, 3, 4, 5, 6, 7, 8'))
    custom_expr = data.get('customExpr', '(A ∪ B) \\ C')
    targets = data.get('targets', ['union', 'inter', 'diff', 'symdiff', 'comp', 'cartesian', 'power', 'laws'])

    sets_map, ordered_names = {}, []
    U = set(U_list)
    for item in raw_sets:
        raw_name = item.get('name', '').strip().upper()
        name = re.sub(r'[^A-Z0-9_]', '', raw_name)
        if not name or name == 'U' or name in sets_map:
            continue
        s_val = set(parse_set(item.get('val', '')))
        sets_map[name] = s_val
        ordered_names.append(name)
        U |= s_val

    if not ordered_names:
        sets_map = {"A": set()}
        ordered_names = ["A"]

    A = sets_map[ordered_names[0]]
    nA = ordered_names[0]
    B = sets_map[ordered_names[1]] if len(ordered_names) >= 2 else set()
    nB = ordered_names[1] if len(ordered_names) >= 2 else 'B'
    C = sets_map[ordered_names[2]] if len(ordered_names) >= 3 else set()
    nC = ordered_names[2] if len(ordered_names) >= 3 else 'C'

    results = {}
    steps = [
        tr(lang, 'step1', n=len(ordered_names), names=', '.join(ordered_names)),
        tr(lang, 'step2', u=fmt_set(U, lang), cnt=len(U))
    ]

    if custom_expr.strip():
        _, c_str = eval_custom_set_expr(custom_expr, sets_map, U, lang)
        results[tr(lang, 'custom_op', expr=custom_expr)] = c_str
        steps.append(tr(lang, 'step3', expr=custom_expr, res=c_str))

    if 'union' in targets and len(ordered_names) >= 2:
        all_union = set().union(*sets_map.values())
        results[tr(lang, 'union', a=nA, b=nB)] = fmt_set(A | B, lang)
        if len(ordered_names) > 2:
            results[tr(lang, 'all_union', n=len(ordered_names), all=' ∪ '.join(ordered_names))] = fmt_set(all_union, lang)

    if 'inter' in targets and len(ordered_names) >= 2:
        all_inter = set.intersection(*sets_map.values())
        results[tr(lang, 'inter', a=nA, b=nB)] = fmt_set(A & B, lang)
        if len(ordered_names) > 2:
            results[tr(lang, 'all_inter', n=len(ordered_names), all=' ∩ '.join(ordered_names))] = fmt_set(all_inter, lang)

    if 'diff' in targets and len(ordered_names) >= 2:
        results[tr(lang, 'diff', a=nA, b=nB)] = fmt_set(A - B, lang)
        results[tr(lang, 'diff', a=nB, b=nA)] = fmt_set(B - A, lang)

    if 'symdiff' in targets and len(ordered_names) >= 2:
        results[tr(lang, 'symdiff', a=nA, b=nB)] = fmt_set(A ^ B, lang)
        if len(ordered_names) > 2:
            sym_all = set()
            for s in sets_map.values():
                sym_all ^= s
            results[tr(lang, 'all_symdiff', all=' △ '.join(ordered_names))] = fmt_set(sym_all, lang)

    if 'comp' in targets:
        for nm in ordered_names:
            results[tr(lang, 'comp', nm=nm)] = fmt_set(U - sets_map[nm], lang)

    if 'cartesian' in targets and len(ordered_names) >= 2:
        A_list, B_list = sort_elems(A), sort_elems(B)
        cart = [(a, b) for a in A_list[:8] for b in B_list[:8]]
        cart_str = "{ " + ", ".join([f"({a},{b})" for a, b in cart]) + (" ... }" if len(A)*len(B) > 64 else " }")
        results[tr(lang, 'cart', a=nA, b=nB, sz=len(A)*len(B))] = cart_str

    if 'power' in targets:
        A_list = sort_elems(A)
        if len(A_list) <= 5:
            p_list = []
            for r in range(len(A_list) + 1):
                for comb in itertools.combinations(A_list, r):
                    p_list.append("{" + ",".join(comb) + "}" if comb else "∅")
            results[tr(lang, 'power', a=nA, sz=2**len(A))] = "{ " + ", ".join(p_list) + " }"
        else:
            results[tr(lang, 'power_big', a=nA)] = tr(lang, 'power_big_val', n=len(A), sz=2**len(A))

    if 'laws' in targets and len(ordered_names) >= 2:
        all_u = set().union(*sets_map.values())
        all_i = set.intersection(*sets_map.values())
        dm1_left = U - all_u
        dm1_right = set.intersection(*[U - s for s in sets_map.values()])
        dm2_left = U - all_i
        dm2_right = set().union(*[U - s for s in sets_map.values()])
        results[tr(lang, 'dm1', all='∪'.join(ordered_names))] = f"{fmt_set(dm1_left, lang)} ({'✔' if dm1_left == dm1_right else '✖'})"
        results[tr(lang, 'dm2', all='∩'.join(ordered_names))] = f"{fmt_set(dm2_left, lang)} ({'✔' if dm2_left == dm2_right else '✖'})"

        pairwise_disjoint = True
        for i in range(len(ordered_names)):
            for j in range(i + 1, len(ordered_names)):
                if sets_map[ordered_names[i]] & sets_map[ordered_names[j]]:
                    pairwise_disjoint = False
                    break
        is_part = pairwise_disjoint and (all_u == U)
        results[tr(lang, 'partition')] = tr(lang, 'part_yes') if is_part else tr(lang, 'part_no')

    all_sets_info = []
    for nm in ordered_names:
        others_union = set().union(*[sets_map[k] for k in ordered_names if k != nm]) if len(ordered_names) > 1 else set()
        only_this = sets_map[nm] - others_union
        shared_this = sets_map[nm] & others_union
        all_sets_info.append({
            "name": nm,
            "all": sort_elems(sets_map[nm]),
            "only": sort_elems(only_this),
            "shared": sort_elems(shared_this)
        })

    all_union_total = set().union(*sets_map.values())
    all_inter_total = set.intersection(*sets_map.values()) if len(ordered_names) >= 2 else set()

    return {
        "results": results,
        "steps": steps,
        "venn": {
            "count": len(ordered_names),
            "names": ordered_names,
            "allSets": all_sets_info,
            "allInter": sort_elems(all_inter_total),
            "outside": sort_elems(U - all_union_total),
            "nA": nA, "nB": nB, "nC": nC,
            "onlyA": sort_elems(A - B - C), "onlyB": sort_elems(B - A - C), "onlyC": sort_elems(C - A - B),
            "AB": sort_elems((A & B) - C), "AC": sort_elems((A & C) - B), "BC": sort_elems((B & C) - A),
            "ABC": sort_elems(A & B & C),
            "outside3": sort_elems(U - (A | B | C))
        }
    }


def simplify_kmap(n, minterms, vars_list, lang='uz'):
    if n > 4:
        return {"simplified": tr(lang, 'kmap_big'), "groups": [], "n": n, "vars": vars_list, "minterms": minterms}
    if not minterms:
        return {"simplified": "0", "groups": [], "n": n, "vars": vars_list, "minterms": []}
    if len(minterms) == (1 << n):
        return {"simplified": "1", "groups": [{"cells": minterms, "term": "1"}], "n": n, "vars": vars_list, "minterms": minterms}

    groups = {}
    for m in minterms:
        b = format(m, f'0{n}b')
        groups.setdefault(b.count('1'), []).append((b, frozenset([m])))

    prime_implicants = set()
    while groups:
        next_groups, used = {}, set()
        keys = sorted(groups.keys())
        for i in range(len(keys) - 1):
            k1, k2 = keys[i], keys[i + 1]
            if k2 - k1 != 1:
                continue
            for b1, m1 in groups[k1]:
                for b2, m2 in groups[k2]:
                    diffs = [idx for idx in range(n) if b1[idx] != b2[idx]]
                    if len(diffs) == 1:
                        used.add((b1, m1))
                        used.add((b2, m2))
                        idx = diffs[0]
                        nb = b1[:idx] + '-' + b1[idx + 1:]
                        nm = m1 | m2
                        if (nb, nm) not in next_groups.get(nb.count('1'), []):
                            next_groups.setdefault(nb.count('1'), []).append((nb, nm))
        for k in groups:
            for item in groups[k]:
                if item not in used:
                    prime_implicants.add(item)
        groups = next_groups

    pi_list = list(prime_implicants)
    uncovered = set(minterms)
    selected = []
    for m in list(uncovered):
        covering = [pi for pi in pi_list if m in pi[1]]
        if len(covering) == 1 and covering[0] not in selected:
            selected.append(covering[0])
            uncovered -= covering[0][1]
    while uncovered:
        best_pi = max(pi_list, key=lambda pi: len(pi[1] & uncovered))
        selected.append(best_pi)
        uncovered -= best_pi[1]

    result_groups, terms = [], []
    for mask, cells in selected:
        t_parts = [vars_list[i] if ch == '1' else f"¬{vars_list[i]}" for i, ch in enumerate(mask) if ch != '-']
        term_str = "".join(t_parts) if t_parts else "1"
        terms.append(term_str)
        result_groups.append({"cells": sorted(list(cells)), "term": term_str})

    return {"simplified": " ∨ ".join(terms), "groups": result_groups, "n": n, "vars": vars_list, "minterms": minterms}


def solve_logic_all(data, lang='uz'):
    mode = data.get('mode', 'formula')
    targets = data.get('targets', ['table', 'normal', 'kmap', 'zhegalkin', 'post'])

    if mode == 'formula':
        expr = data.get('expr', '(A ∧ B) ∨ (¬A → C)').strip() or 'A ∧ B'
        cleaned_for_vars = re.sub(r'\b(and|or|not|xor)\b', ' ', expr, flags=re.IGNORECASE)
        vars_found = sorted(list(set(re.findall(r'\b[A-F]\b', cleaned_for_vars)))) or ['A', 'B']

        py_expr = expr.replace('∧', ' and ').replace('&', ' and ').replace('*', ' and ')
        py_expr = py_expr.replace('∨', ' or ').replace('|', ' or ').replace('+', ' or ')
        py_expr = py_expr.replace('¬', ' not ').replace('!', ' not ').replace('~', ' not ')
        py_expr = py_expr.replace('→', ' <= ').replace('->', ' <= ')
        py_expr = py_expr.replace('↔', ' == ').replace('<->', ' == ')
        py_expr = py_expr.replace('⊕', ' != ').replace('^', ' != ')
        py_expr = re.sub(r'\bxor\b', ' != ', py_expr, flags=re.IGNORECASE)

        table, minterms, maxterms, sdnf_terms, sknf_terms, vals = [], [], [], [], [], []
        n = len(vars_found)
        for idx, bits in enumerate(itertools.product([0, 1], repeat=n)):
            env = {vars_found[i]: bool(bits[i]) for i in range(n)}
            try:
                val = int(bool(eval(py_expr, {"__builtins__": None}, env)))
            except Exception as e:
                return {"error": tr(lang, 'logic_err', err=str(e))}
            vals.append(val)
            row = {vars_found[i]: bits[i] for i in range(n)}
            row['F'], row['m'] = val, idx
            table.append(row)
            if val == 1:
                minterms.append(idx)
                sdnf_terms.append("".join([vars_found[i] if bits[i] == 1 else f"¬{vars_found[i]}" for i in range(n)]))
            else:
                maxterms.append(idx)
                sknf_terms.append("(" + " ∨ ".join([vars_found[i] if bits[i] == 0 else f"¬{vars_found[i]}" for i in range(n)]) + ")")
    else:
        n = max(2, min(4, int(data.get('num_vars', 4))))
        vars_found = ['A', 'B', 'C', 'D'][:n]
        raw_m = data.get('minterms', '0, 1, 2, 5, 8, 9, 10')
        minterms = sorted(list(set([int(x.strip()) for x in raw_m.split(',') if x.strip().isdigit() and 0 <= int(x.strip()) < (1 << n)])))
        table, sdnf_terms, sknf_terms, maxterms, vals = [], [], [], [], []
        for idx, bits in enumerate(itertools.product([0, 1], repeat=n)):
            val = 1 if idx in minterms else 0
            vals.append(val)
            row = {vars_found[i]: bits[i] for i in range(n)}
            row['F'], row['m'] = val, idx
            table.append(row)
            if val == 1:
                sdnf_terms.append("".join([vars_found[i] if bits[i] == 1 else f"¬{vars_found[i]}" for i in range(n)]))
            else:
                maxterms.append(idx)
                sknf_terms.append("(" + " ∨ ".join([vars_found[i] if bits[i] == 0 else f"¬{vars_found[i]}" for i in range(n)]) + ")")

    anf = list(vals)
    for i in range(n):
        step = 1 << i
        for j in range(0, 1 << n, step << 1):
            for k in range(step):
                anf[j + k + step] ^= anf[j + k]
    zhegalkin_terms = []
    for idx, coeff in enumerate(anf):
        if coeff == 1:
            if idx == 0:
                zhegalkin_terms.append("1")
            else:
                bits = format(idx, f'0{n}b')
                zhegalkin_terms.append("".join([vars_found[i] for i in range(n) if bits[i] == '1']))
    zhegalkin = " ⊕ ".join(zhegalkin_terms) if zhegalkin_terms else "0"

    t0 = (vals[0] == 0)
    t1 = (vals[-1] == 1)
    is_linear = all(bin(idx).count('1') <= 1 for idx, c in enumerate(anf) if c == 1)
    is_self_dual = all(vals[i] != vals[(1 << n) - 1 - i] for i in range(1 << n))
    is_monotone = True
    for i in range(1 << n):
        for j in range(1 << n):
            if (i & j) == i and vals[i] > vals[j]:
                is_monotone = False

    if all(v == 1 for v in vals):
        f_type = tr(lang, 'tautology')
    elif all(v == 0 for v in vals):
        f_type = tr(lang, 'contradiction')
    else:
        f_type = tr(lang, 'satisfiable', t=sum(vals), f=len(vals)-sum(vals))

    kmap_res = simplify_kmap(n, minterms, vars_found, lang)
    return {
        "targets": targets,
        "vars": vars_found,
        "table": table,
        "formula_type": f_type,
        "minterms_str": f"∑m({', '.join(map(str, minterms))})" if minterms else "∅",
        "maxterms_str": f"∏M({', '.join(map(str, maxterms))})" if maxterms else "∅",
        "sdnf": " ∨ ".join(sdnf_terms) if sdnf_terms else "0",
        "sknf": " ∧ ".join(sknf_terms) if sknf_terms else "1",
        "zhegalkin": zhegalkin,
        "post": {
            tr(lang, 'post_t0'): t0,
            tr(lang, 'post_t1'): t1,
            tr(lang, 'post_s'): is_self_dual,
            tr(lang, 'post_m'): is_monotone,
            tr(lang, 'post_l'): is_linear
        },
        "kmap": kmap_res
    }


def parse_pairs_list(raw_pairs: str):
    pairs = []
    for p in str(raw_pairs).replace('[', '(').replace(']', ')').split(')'):
        if '(' in p:
            elems = [x.strip() for x in p.split('(')[1].split(',') if x.strip()]
            if len(elems) == 2:
                pairs.append((elems[0], elems[1]))
    seen, unique = set(), []
    for a, b in pairs:
        if (a, b) not in seen:
            seen.add((a, b))
            unique.append((a, b))
    return unique


def solve_relations_all(data, lang='uz'):
    base_set = parse_set(data.get('baseSet', '1, 2, 3, 4'))
    unique_pairs = parse_pairs_list(data.get('pairs', '(1,1), (2,2), (3,3), (4,4), (1,2), (2,1), (2,3), (1,3)'))
    unique_pairs2 = parse_pairs_list(data.get('pairs2', '(1,2), (2,4), (3,1)'))
    targets = data.get('targets', ['props', 'ops', 'matrix'])

    for a, b in unique_pairs + unique_pairs2:
        if a not in base_set:
            base_set.append(a)
        if b not in base_set:
            base_set.append(b)

    pair_set = set(unique_pairs)
    n = len(base_set)

    missing_ref = [x for x in base_set if (x, x) not in pair_set]
    present_ref = [x for x in base_set if (x, x) in pair_set]
    missing_sym = [(a, b) for (a, b) in unique_pairs if (b, a) not in pair_set]
    violate_antisym = [(a, b) for (a, b) in unique_pairs if a != b and (b, a) in pair_set]
    missing_trans = []
    for (a, b) in unique_pairs:
        for (c, d) in unique_pairs:
            if b == c and (a, d) not in pair_set and (a, d) not in missing_trans:
                missing_trans.append((a, d))

    is_ref = len(missing_ref) == 0
    is_antiref = len(present_ref) == 0
    is_sym = len(missing_sym) == 0
    is_antisym = len(violate_antisym) == 0
    is_trans = len(missing_trans) == 0

    out_counts = {x: len([b for (a, b) in unique_pairs if a == x]) for x in base_set}
    in_counts = {y: len([a for (a, b) in unique_pairs if b == y]) for y in base_set}
    is_function = all(c == 1 for c in out_counts.values())
    is_injective = is_function and all(c <= 1 for c in in_counts.values())
    is_surjective = is_function and all(c >= 1 for c in in_counts.values())
    is_bijective = is_injective and is_surjective

    eq_classes = []
    if is_ref and is_sym and is_trans:
        visited = set()
        for x in base_set:
            if x not in visited:
                cls = sorted([y for y in base_set if (x, y) in pair_set])
                visited.update(cls)
                eq_classes.append("{" + ", ".join(cls) + "}")

    matrix = [[1 if (base_set[i], base_set[j]) in pair_set else 0 for j in range(n)] for i in range(n)]
    comp_rr = sorted(list(set([(a, d) for (a, b) in unique_pairs for (c, d) in unique_pairs if b == c])))
    comp_r1r2 = sorted(list(set([(a, d) for (a, b) in unique_pairs for (c, d) in unique_pairs2 if b == c])))

    return {
        "targets": targets,
        "base_set": base_set,
        "pairs": unique_pairs,
        "matrix": matrix,
        "domain": sorted(list(set([a for a, _ in unique_pairs]))),
        "codomain": sorted(list(set([b for _, b in unique_pairs]))),
        "inverse": [f"({b},{a})" for a, b in unique_pairs],
        "composition": [f"({a},{b})" for a, b in comp_rr],
        "comp_r1r2": [f"({a},{b})" for a, b in comp_r1r2],
        "eq_classes": ", ".join(eq_classes) if eq_classes else tr(lang, 'not_eq_rel'),
        "properties": [
            {"name": tr(lang, 'rel_ref'), "status": is_ref, "reason": tr(lang, 'rel_ref_y') if is_ref else tr(lang, 'rel_ref_n', miss=', '.join([f'({x},{x})' for x in missing_ref]))},
            {"name": tr(lang, 'rel_antiref'), "status": is_antiref, "reason": tr(lang, 'rel_antiref_y') if is_antiref else tr(lang, 'rel_antiref_n', pres=', '.join([f'({x},{x})' for x in present_ref]))},
            {"name": tr(lang, 'rel_sym'), "status": is_sym, "reason": tr(lang, 'rel_sym_y') if is_sym else tr(lang, 'rel_sym_n', miss=', '.join([f'({a},{b})' for a, b in missing_sym]))},
            {"name": tr(lang, 'rel_antisym'), "status": is_antisym, "reason": tr(lang, 'rel_antisym_y') if is_antisym else tr(lang, 'rel_antisym_n', viol=', '.join([f'({a},{b})' for a, b in violate_antisym]))},
            {"name": tr(lang, 'rel_trans'), "status": is_trans, "reason": tr(lang, 'rel_trans_y') if is_trans else tr(lang, 'rel_trans_n', miss=', '.join([f'({a},{b})' for a, b in missing_trans]))},
            {"name": tr(lang, 'rel_eq'), "status": (is_ref and is_sym and is_trans), "reason": tr(lang, 'rel_eq_r')},
            {"name": tr(lang, 'rel_poset'), "status": (is_ref and is_antisym and is_trans), "reason": tr(lang, 'rel_poset_r')},
            {"name": tr(lang, 'rel_func'), "status": is_function, "reason": tr(lang, 'rel_func_r', f='✔' if is_function else '✖', i='✔' if is_injective else '✖', s='✔' if is_surjective else '✖', b='✔' if is_bijective else '✖')}
        ]
    }


def solve_graphs_all(data, lang='uz'):
    directed = bool(data.get('directed', False))
    raw_edges = data.get('edges', 'A B 4\nA C 2\nB C 1\nB D 5\nC D 8\nC E 10\nD E 2')
    start_node = data.get('start', 'A').strip()
    end_node = data.get('end', 'E').strip()
    targets = data.get('targets', ['dijkstra', 'mst', 'traversal', 'matrices', 'euler'])

    edges, nodes_set = [], set()
    for line in raw_edges.strip().splitlines():
        parts = line.replace(',', ' ').split()
        if len(parts) >= 2:
            u, v = parts[0], parts[1]
            w = float(parts[2]) if len(parts) >= 3 and parts[2].replace('.', '', 1).isdigit() else 1.0
            if w.is_integer():
                w = int(w)
            edges.append((u, v, w))
            nodes_set.add(u)
            nodes_set.add(v)

    nodes = sorted(list(nodes_set))
    n = len(nodes)
    idx_map = {node: i for i, node in enumerate(nodes)}

    adj_matrix = [[0] * n for _ in range(n)]
    adj_list = {u: [] for u in nodes}
    in_deg = {u: 0 for u in nodes}
    out_deg = {u: 0 for u in nodes}

    for u, v, w in edges:
        i, j = idx_map[u], idx_map[v]
        adj_matrix[i][j] = w
        adj_list[u].append((v, w))
        out_deg[u] += 1
        in_deg[v] += 1
        if not directed:
            adj_matrix[j][i] = w
            adj_list[v].append((u, w))

    m = len(edges)
    inc_matrix = [[0] * m for _ in range(n)]
    for e_idx, (u, v, w) in enumerate(edges):
        if directed:
            inc_matrix[idx_map[u]][e_idx] = -1 if u != v else 2
            inc_matrix[idx_map[v]][e_idx] = 1 if u != v else 2
        else:
            inc_matrix[idx_map[u]][e_idx] = 1 if u != v else 2
            inc_matrix[idx_map[v]][e_idx] = 1 if u != v else 2

    bfs_order, dfs_order = [], []
    if start_node in adj_list:
        visited_b = {start_node}
        q = [start_node]
        while q:
            curr = q.pop(0)
            bfs_order.append(curr)
            for nxt, _ in sorted(adj_list[curr]):
                if nxt not in visited_b:
                    visited_b.add(nxt)
                    q.append(nxt)

        visited_d = set()
        def dfs(u):
            visited_d.add(u)
            dfs_order.append(u)
            for nxt, _ in sorted(adj_list[u]):
                if nxt not in visited_d:
                    dfs(nxt)
        dfs(start_node)

    shortest_path, shortest_dist = [], None
    if start_node in idx_map and end_node in idx_map:
        dist = {u: float('inf') for u in nodes}
        prev = {u: None for u in nodes}
        dist[start_node] = 0
        unvisited = set(nodes)
        while unvisited:
            curr = min(unvisited, key=lambda u: dist[u])
            unvisited.remove(curr)
            if dist[curr] == float('inf') or curr == end_node:
                break
            for nxt, w in adj_list[curr]:
                if nxt in unvisited and dist[curr] + w < dist[nxt]:
                    dist[nxt] = dist[curr] + w
                    prev[nxt] = curr
        if dist[end_node] != float('inf'):
            shortest_dist = dist[end_node]
            curr = end_node
            while curr is not None:
                shortest_path.append(curr)
                curr = prev[curr]
            shortest_path.reverse()

    mst_edges, mst_weight = [], 0
    if not directed and nodes:
        parent = {u: u for u in nodes}
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        for u, v, w in sorted(edges, key=lambda x: x[2]):
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
                mst_edges.append([u, v, w])
                mst_weight += w

    coloring = {}
    for u in nodes:
        used_cols = {coloring[nxt] for nxt, _ in adj_list[u] if nxt in coloring}
        c = 1
        while c in used_cols:
            c += 1
        coloring[u] = c
    chromatic_est = max(coloring.values()) if coloring else 0

    euler_info = tr(lang, 'no_data')
    if nodes:
        if not directed:
            odd = [u for u in nodes if out_deg[u] % 2 != 0]
            if len(odd) == 0:
                euler_info = tr(lang, 'euler_cyc')
            elif len(odd) == 2:
                euler_info = tr(lang, 'euler_path', odd=', '.join(odd))
            else:
                euler_info = tr(lang, 'euler_no', cnt=len(odd))
        else:
            diff = [u for u in nodes if in_deg[u] != out_deg[u]]
            euler_info = tr(lang, 'deuler_yes') if not diff else tr(lang, 'deuler_no')

    deg_summary = ", ".join([f"deg({u})={out_deg[u]}" if not directed else f"{u}(in:{in_deg[u]},out:{out_deg[u]})" for u in nodes])

    return {
        "targets": targets,
        "nodes": nodes,
        "edges": [{"from": u, "to": v, "weight": w} for u, v, w in edges],
        "directed": directed,
        "adj_matrix": adj_matrix,
        "inc_matrix": inc_matrix,
        "shortest_path": shortest_path,
        "shortest_dist": shortest_dist,
        "mst_edges": mst_edges,
        "mst_weight": mst_weight,
        "euler_info": euler_info,
        "deg_summary": deg_summary,
        "bfs": bfs_order,
        "dfs": dfs_order,
        "chromatic": chromatic_est
    }


def solve_combinatorics_all(data, lang='uz'):
    try:
        n = int(data.get('n', 5))
        k = int(data.get('k', 3))
    except Exception:
        n, k = 5, 3
    n = max(0, min(20, n))
    k = max(0, min(n, k))
    targets = data.get('targets', ['basic', 'rep', 'binom', 'special'])

    p_n = math.factorial(n)
    a_nk = math.perm(n, k)
    c_nk = math.comb(n, k)
    a_rep = n ** k
    c_rep = math.comb(n + k - 1, k) if (n + k - 1) >= 0 else 1
    derangements = round(p_n / math.e) if n > 0 else 1
    catalan = math.comb(2 * n, n) // (n + 1)

    binom_terms = []
    for i in range(n + 1):
        coeff = math.comb(n, i)
        c_str = "" if (coeff == 1 and n > 0) else str(coeff)
        a_pow, b_pow = n - i, i
        a_str = "" if a_pow == 0 else ("a" if a_pow == 1 else f"a^{a_pow}")
        b_str = "" if b_pow == 0 else ("b" if b_pow == 1 else f"b^{b_pow}")
        binom_terms.append(f"{c_str}{a_str}{b_str}")
    binom_str = " + ".join(binom_terms) if n <= 10 else tr(lang, 'binom_big', cnt=n+1)

    max_rows = min(max(n, 6), 10)
    pascal = [[math.comb(r, c) for c in range(r + 1)] for r in range(max_rows + 1)]

    sample_n = min(n, 3)
    sample_k = min(k, 3)
    items = [chr(65 + i) for i in range(sample_n)]
    combs = ["".join(c) for c in itertools.combinations(items, sample_k)]
    perms = ["".join(p) for p in itertools.permutations(items, sample_k)]

    results = {}
    if 'basic' in targets:
        results[tr(lang, 'perm_n', n=n)] = f"{p_n:,}"
        results[tr(lang, 'arr_nk', n=n, k=k)] = f"{a_nk:,}"
        results[tr(lang, 'comb_nk', n=n, k=k)] = f"{c_nk:,}"
    if 'rep' in targets:
        results[tr(lang, 'arr_rep', n=n, k=k)] = f"{a_rep:,}"
        results[tr(lang, 'comb_rep', n=n, k=k, nk1=n+k-1)] = f"{c_rep:,}"
    if 'special' in targets:
        results[tr(lang, 'derang', n=n)] = f"{derangements:,}"
        results[tr(lang, 'catalan', n=n)] = f"{catalan:,}"

    return {
        "targets": targets,
        "n": n,
        "k": k,
        "results": results,
        "binom": f"(a + b)^{n} = {binom_str}",
        "pascal": pascal,
        "sample": {"items": items, "combs": combs, "perms": perms}
    }


# ==============================================================================
# 4. FLASK ROUTELAR
# ==============================================================================

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/api/solve', methods=['POST'])
def api_solve():
    payload = request.get_json(force=True)
    topic = payload.get('topic')
    lang = payload.get('lang', 'uz')
    if lang not in ('uz', 'en', 'ru'):
        lang = 'uz'
    data = payload.get('data', {})
    try:
        if topic == 'sets':
            return jsonify(solve_sets_all(data, lang))
        elif topic == 'logic':
            return jsonify(solve_logic_all(data, lang))
        elif topic == 'relations':
            return jsonify(solve_relations_all(data, lang))
        elif topic == 'graphs':
            return jsonify(solve_graphs_all(data, lang))
        elif topic == 'combinatorics':
            return jsonify(solve_combinatorics_all(data, lang))
        return jsonify({"error": "Unknown section"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ==============================================================================
# 5. FRONTEND (MATHCORE STUDIO — MODERN SLATE & EMERALD GLASS DESIGN)
# ==============================================================================

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MathCore Studio — Discrete Mathematics Lab</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg: #060913;
            --bg-grad: radial-gradient(circle at 12% 10%, rgba(16, 185, 129, 0.09), transparent 36%),
                       radial-gradient(circle at 88% 85%, rgba(6, 182, 212, 0.08), transparent 40%);
            --panel: rgba(15, 23, 42, 0.78);
            --card: rgba(30, 41, 59, 0.65);
            --input-bg: rgba(9, 13, 24, 0.85);
            --border: rgba(148, 163, 184, 0.16);
            --border-strong: rgba(16, 185, 129, 0.45);
            --text: #f8fafc;
            --muted: #94a3b8;
            --primary: #10b981;
            --primary-hover: #059669;
            --secondary: #06b6d4;
            --accent: #34d399;
            --gfx-bg: #070b14;
            --shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.6);
        }
        body.light-mode {
            --bg: #eef2f6;
            --bg-grad: radial-gradient(circle at 15% 10%, rgba(16, 185, 129, 0.08), transparent 40%),
                       radial-gradient(circle at 85% 90%, rgba(6, 182, 212, 0.08), transparent 40%);
            --panel: rgba(255, 255, 255, 0.9);
            --card: #f1f5f9;
            --input-bg: #ffffff;
            --border: rgba(15, 23, 42, 0.12);
            --border-strong: rgba(5, 150, 105, 0.45);
            --text: #0f172a;
            --muted: #475569;
            --primary: #059669;
            --primary-hover: #047857;
            --secondary: #0284c7;
            --accent: #059669;
            --gfx-bg: #f8fafc;
            --shadow: 0 8px 24px -8px rgba(15, 23, 42, 0.1);
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--bg);
            background-image: var(--bg-grad);
            background-attachment: fixed;
            color: var(--text);
            display: flex;
            min-height: 100vh;
            line-height: 1.45;
        }
        .mono { font-family: 'JetBrains Mono', "Consolas", monospace; }

        /* Custom Scrollbar */
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb { background: rgba(148, 163, 184, 0.25); border-radius: 99px; }
        ::-webkit-scrollbar-thumb:hover { background: rgba(16, 185, 129, 0.5); }

        /* Sidebar */
        .sidebar {
            width: 325px;
            background: var(--panel);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border-right: 1px solid var(--border);
            padding: 18px 14px;
            display: flex;
            flex-direction: column;
            gap: 12px;
            max-height: 100vh;
            overflow-y: auto;
            flex-shrink: 0;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 4px 4px 14px 4px;
            border-bottom: 1px solid var(--border);
        }
        .brand-logo {
            width: 42px; height: 42px;
            background: linear-gradient(135deg, #10b981 0%, #06b6d4 100%);
            border-radius: 12px;
            display: flex; align-items: center; justify-content: center;
            font-size: 21px; font-weight: 800; color: #042f2e;
            box-shadow: 0 4px 16px rgba(16, 185, 129, 0.35);
            flex-shrink: 0;
        }
        .brand-title {
            font-weight: 800;
            font-size: 16.5px;
            letter-spacing: -0.3px;
            background: linear-gradient(90deg, var(--text), var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .sec-box {
            border: 1px solid var(--border);
            border-radius: 12px;
            overflow: hidden;
            background: var(--card);
            transition: border-color 0.2s ease;
        }
        .sec-box:hover { border-color: var(--border-strong); }
        .sec-btn {
            width: 100%;
            background: transparent;
            border: none;
            color: var(--text);
            padding: 10px 12px;
            text-align: left;
            font-weight: 700;
            font-size: 12.5px;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
            transition: all 0.2s ease;
        }
        .sec-btn:hover { background: rgba(16, 185, 129, 0.08); }
        .sec-btn.active {
            background: linear-gradient(90deg, rgba(16, 185, 129, 0.22), rgba(6, 182, 212, 0.12));
            color: var(--accent);
            border-bottom: 1px solid var(--border);
        }
        .sub-list { display: none; flex-direction: column; padding: 6px; gap: 3px; }
        .sub-list.open { display: flex; }
        .sub-btn {
            background: transparent;
            border: none;
            color: var(--muted);
            padding: 7px 10px;
            text-align: left;
            font-size: 11.8px;
            border-radius: 8px;
            cursor: pointer;
            line-height: 1.35;
            transition: all 0.15s ease;
        }
        .sub-btn:hover { background: rgba(148, 163, 184, 0.1); color: var(--text); transform: translateX(2px); }
        .sub-btn.active {
            background: var(--primary);
            color: #ffffff;
            font-weight: 600;
            box-shadow: 0 2px 10px rgba(16, 185, 129, 0.25);
        }

        /* Main Area */
        .main { flex: 1; padding: 20px; overflow-y: auto; display: flex; flex-direction: column; gap: 16px; }
        .header {
            background: var(--panel);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 16px 20px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 12px;
            box-shadow: var(--shadow);
        }
        .lang-switch {
            display: inline-flex;
            background: var(--input-bg);
            border: 1px solid var(--border);
            border-radius: 10px;
            padding: 3px;
            gap: 3px;
        }
        .lang-btn {
            background: transparent;
            border: none;
            color: var(--muted);
            padding: 5px 10px;
            border-radius: 7px;
            font-size: 11.5px;
            font-weight: 700;
            cursor: pointer;
            transition: all 0.15s ease;
        }
        .lang-btn:hover { color: var(--text); }
        .lang-btn.active { background: var(--primary); color: #ffffff; }

        .card {
            background: var(--panel);
            backdrop-filter: blur(16px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 18px;
            box-shadow: var(--shadow);
        }
        .section-label {
            font-size: 11.5px;
            font-weight: 700;
            color: var(--accent);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 8px;
        }
        .grid-inputs { display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr)); gap: 12px; }
        label { display: block; font-size: 11.5px; font-weight: 500; color: var(--muted); margin-bottom: 5px; }
        input[type="text"], input[type="number"], textarea, select {
            width: 100%;
            background: var(--input-bg);
            border: 1px solid var(--border);
            color: var(--text);
            padding: 9px 12px;
            border-radius: 10px;
            font-size: 13px;
            outline: none;
            transition: border-color 0.2s, box-shadow 0.2s;
        }
        input:focus, textarea:focus, select:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.15);
        }

        .target-box { margin-top: 14px; padding-top: 12px; border-top: 1px dashed var(--border); }
        .chip-group { display: flex; flex-wrap: wrap; gap: 8px; }
        .chip {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            background: var(--input-bg);
            border: 1px solid var(--border);
            padding: 6px 11px;
            border-radius: 99px;
            font-size: 12px;
            cursor: pointer;
            user-select: none;
            transition: all 0.15s ease;
        }
        .chip:hover { border-color: var(--primary); }
        .chip input[type="checkbox"] { accent-color: var(--primary); }

        .op-bar { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 7px; }
        .op-btn {
            background: var(--card);
            border: 1px solid var(--border);
            color: var(--text);
            padding: 5px 10px;
            border-radius: 8px;
            font-size: 12px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.15s ease;
        }
        .op-btn:hover { background: var(--primary); color: white; border-color: var(--primary); }

        .btn {
            background: var(--primary);
            color: white;
            border: none;
            padding: 8px 14px;
            border-radius: 10px;
            font-weight: 600;
            font-size: 12px;
            cursor: pointer;
            transition: all 0.15s ease;
        }
        .btn:hover { background: var(--primary-hover); transform: translateY(-1px); }
        .btn-green { background: linear-gradient(135deg, #10b981, #059669); }
        .btn-red { background: rgba(239, 68, 68, 0.18); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.35); padding: 4px 8px; font-size: 11px; }
        .btn-red:hover { background: #dc2626; color: white; }
        .btn-gray { background: var(--card); color: var(--text); border: 1px solid var(--border); }
        .btn-gray:hover { border-color: var(--primary); background: var(--card); }

        .workspace { display: grid; grid-template-columns: 1.2fr 1.05fr; gap: 18px; }
        @media (max-width: 1050px) {
            body { flex-direction: column; }
            .sidebar { width: 100%; max-height: none; border-right: none; border-bottom: 1px solid var(--border); }
            .workspace { grid-template-columns: 1fr; }
        }
        .res-row {
            background: var(--input-bg);
            border: 1px solid var(--border);
            padding: 10px 13px;
            border-radius: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 12px;
            margin-bottom: 7px;
            font-size: 12.5px;
        }
        .res-val { color: var(--accent); font-weight: 600; text-align: right; word-break: break-word; }
        table { width: 100%; border-collapse: collapse; font-size: 12px; text-align: center; border-radius: 8px; overflow: hidden; }
        th, td { border: 1px solid var(--border); padding: 7px; }
        th { background: var(--card); color: var(--accent); font-weight: 700; }
        .gfx-box {
            background: var(--gfx-bg);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 14px;
            min-height: 370px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            overflow: auto;
        }
        .prop-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 9px; margin-bottom: 12px; }
        .prop-card { padding: 9px 11px; border-radius: 10px; border: 1px solid var(--border); font-size: 11.5px; }
        .prop-yes { background: rgba(16, 185, 129, 0.12); border-color: rgba(16, 185, 129, 0.45); }
        .prop-no { background: rgba(244, 63, 94, 0.12); border-color: rgba(244, 63, 94, 0.45); }

        @media print {
            .sidebar, .no-print { display: none !important; }
            body { background: white !important; color: black !important; }
            .card { border: 1px solid #ccc !important; box-shadow: none !important; }
        }
    </style>
</head>
<body>

    <aside class="sidebar">
        <div class="brand">
            <div class="brand-logo">∑</div>
            <div>
                <div class="brand-title">MathCore Studio</div>
                <div id="brandSub" style="font-size:11px; color:var(--muted);">Cheksiz to'plamlar • Xatosiz grafika</div>
            </div>
        </div>
        <div id="sidebarNav" style="display:flex; flex-direction:column; gap:10px;"></div>
    </aside>

    <main class="main">
        <div class="header">
            <div>
                <h2 id="pageTitle" style="font-size:18px; font-weight:700; letter-spacing:-0.2px;">1-mavzu. To'plamlar va asosiy amallar</h2>
                <p id="pageHint" style="font-size:12px; color:var(--muted); margin-top:3px;"></p>
            </div>
            <div class="no-print" style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
                <div class="lang-switch">
                    <button class="lang-btn active" id="lang-uz" onclick="setLang('uz')">🇺🇿 O'zbek</button>
                    <button class="lang-btn" id="lang-en" onclick="setLang('en')">🇬🇧 English</button>
                    <button class="lang-btn" id="lang-ru" onclick="setLang('ru')">🇷🇺 Русский</button>
                </div>
                <button class="btn btn-gray" onclick="toggleTheme()" id="themeBtn">☀️ Yorug' rejim</button>
                <button class="btn btn-green" onclick="downloadPNG()" id="pngBtn">🖼️ Grafik (PNG)</button>
                <button class="btn btn-gray" onclick="window.print()" id="printBtn">🖨️ PDF</button>
            </div>
        </div>

        <div class="card no-print" id="inputPanel"></div>

        <div class="workspace">
            <div class="card">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; border-bottom:1px solid var(--border); padding-bottom:9px; gap:6px;">
                    <span id="solHeader" style="font-weight:700; color:var(--accent); font-size:13px; letter-spacing:0.3px;">YECHIM VA QADAMMA-QADAM IZOH</span>
                    <div class="no-print" style="display:flex; gap:6px;">
                        <button class="btn btn-gray" style="padding:5px 10px; font-size:11px;" onclick="copySolution()" id="copyBtn">📋 Nusxa</button>
                        <button class="btn" style="padding:5px 12px; font-size:11px;" onclick="solveNow()" id="calcBtn">Hisoblash</button>
                    </div>
                </div>
                <div id="solutionPanel"></div>
            </div>

            <div class="card">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; border-bottom:1px solid var(--border); padding-bottom:9px;">
                    <span id="gfxHeader" style="font-weight:700; color:var(--secondary); font-size:13px; letter-spacing:0.3px;">GRAFIK VIZUALIZATSIYA</span>
                    <span id="gfxSub" style="font-size:11px; color:var(--muted);">Vektorli chizma</span>
                </div>
                <div class="gfx-box" id="graphicPanel"></div>
            </div>
        </div>
    </main>

<script>
let currentLang = localStorage.getItem('mathcore_lang') || 'uz';
let activeTopic = 'sets';
let activeMavzu = 1;
let logicMode = 'formula';
let timer = null;

const UI_TEXT = {
    uz: {
        brandSub: "Cheksiz to'plamlar • Xatosiz grafika",
        lightMode: "☀️ Yorug' rejim",
        darkMode: "🌙 Tungi rejim",
        pngBtn: "🖼️ Grafik (PNG)",
        printBtn: "🖨️ PDF",
        solHeader: "YECHIM VA QADAMMA-QADAM IZOH",
        copyBtn: "📋 Nusxa",
        copied: "✔ Nusxalandi",
        calcBtn: "Hisoblash",
        vectorDraw: "Vektorli chizma",
        whatToFind: "Nimani topish kerak? (Belgilang)",
        addSet: "+ Yangi to'plam qo'shish",
        delSet: "O'chirish",
        setsLabel1: "1. To'plamlarni kiriting (Xohlagancha qo'shing — grafik barchasini ko'rsatadi)",
        univLabel: "Universum U",
        customExprLabel: "Erkin amal/ifoda yozing (masalan: (A ∪ B) \\ (C ∪ D))",
        opUnion: "∪ (Birlashma)", opInter: "∩ (Kesishma)", opDiff: "\\ (Ayirma)", opSym: "△ (Simmetrik)", opComp: "~ (To'ldiruvchi)",
        tUnion: "Birlashma (∪)", tInter: "Kesishma (∩)", tDiff: "Ayirma (\\)", tSym: "Simmetrik ayirma (△)",
        tComp: "To'ldiruvchi (Ā)", tCart: "Dekart ko'paytma (A×B)", tPower: "Bulian P(A)", tLaws: "De Morgan & Bo'linish",
        modeFormula: "Formula kiritish", modeKmap: "Mintermlar ∑m(...) kiritish",
        logicExprLabel: "Mantiqiy formula yozing (A, B, C, D, E, F o'zgaruvchilari bilan)",
        opAnd: "∧ (VA)", opOr: "∨ (YOKI)", opNot: "¬ (INKOR)", opImp: "→ (Implikatsiya)", opEq: "↔ (Ekvivalensiya)", opXor: "⊕ (XOR)",
        varsCount: "O'zgaruvchilar soni", vars2: "2 ta (A, B)", vars3: "3 ta (A, B, C)", vars4: "4 ta (A, B, C, D)",
        mintermsList: "Mintermlar ro'yxati ∑m(...)",
        tKmap: "Karno minimallashtirish", tNormal: "SDNF va SKNF", tZheg: "Jegalkin ko'phadi", tPost: "Post sinflari (T0,T1,S,M,L)", tTable: "Haqiqat jadvali",
        relBase: "Asosiy to'plam A", relR1: "1-munosabat R₁ juftliklari", relR2: "2-munosabat R₂ (kompozitsiya uchun)",
        tRelProps: "Xossalar (Refleksiv, Simmetrik...)", tRelOps: "D(R), E(R), R⁻¹, R₁∘R₂, Ekvivalentlik sinflari", tRelMat: "Binar matritsa M(R)",
        edgesLabel: "Qirralar (Tugun1 Tugun2 Og'irlik — xohlagancha qator kiriting)",
        startNode: "Boshlang'ich tugun", endNode: "Oxirgi tugun", graphType: "Graf turi",
        undirected: "Yo'naltirilmagan graf", directed: "Yo'naltirilgan graf (Digraf)",
        tDijk: "Eng qisqa yo'l (Deykstra)", tMst: "Minimal daraxt (Kruskal)", tTrav: "BFS va DFS", tEuler: "Eyler, Darajalar & Xromatik son", tMat: "Qo'shnilik & Insidentlik matritsasi",
        combN: "n (Jami elementlar soni)", combK: "k (Tanlanadigan elementlar soni)",
        tBasic: "P(n), A(n,k), C(n,k)", tRep: "Takroriy formulalar", tBinom: "Nyuton binomi", tSpec: "Tartibsizliklar (!n) va Katalan",
        gfxVenn: "EYLER–VENN DIAGRAMMASI", gfxGate: "MANTIQIY ELEMENTLAR SXEMASI", gfxKmap: "KARNO KARTASI (K-MAP)",
        gfxDigraph: "YO'NALTIRILGAN GRAF (DIGRAF)", gfxMst: "MINIMAL TAYANCH DARAXT (KRUSKAL)", gfxGraph: "GRAF CHIZMASI",
        gfxTree: "TANLOVLAR DARAXTI", gfxPascal: "PASKAL UCHBURCHAGI",
        stepsTitle: "Qadamma-qadam tushuntirish:",
        forSets: "{n} ta to'plam uchun",
        outsideU: "U tashqarisida",
        totalSets: "Jami {n} ta to'plam",
        commonInter: "Umumiy ∩",
        groupLbl: "Guruh",
        noNodes: "Tugunlar kiritilmagan",
        enterN: "n > 0 kiriting",
        kmap56: "5–6 o'zgaruvchili funksiyalar uchun chap tomonda Haqiqat jadvali, SDNF, SKNF va Jegalkin ko'phadi to'liq hisoblandi.",
        sections: [
            { id: 'sets', title: "I. To'plamlar nazariyasi (1–5)", items: [
                [1, "1. To'plamlar va asosiy amallar (∪, ∩, \\)"],
                [2, "2. Eyler–Venn diagrammalari"],
                [3, "3. To'plamlar algebrasi va De Morgan"],
                [4, "4. Bulian P(A) va Dekart ko'paytma"],
                [5, "5. To'plamni sinflarga bo'lish"]
            ]},
            { id: 'logic', title: "II. Matematik mantiq (6–10)", items: [
                [6, "6. Mulohazalar va Haqiqat jadvallari"],
                [7, "7. Tavtologiya, Ziddiyat va Teng kuchlilik"],
                [8, "8. SDNF va SKNF normal shakllari"],
                [9, "9. Karno kartalari (K-Map) soddalashtirish"],
                [10, "10. Jegalkin ko'phadi, Post sinflari, Sxema"]
            ]},
            { id: 'relations', title: "III. Binar munosabatlar (11–14)", items: [
                [11, "11. Binar munosabatlar, D(R), E(R), R⁻¹"],
                [12, "12. Refleksivlik, Simmetriklik, Tranzitivlik"],
                [13, "13. Ekvivalentlik va Qisman tartib"],
                [14, "14. Akslantirishlar: Inyeksiya, Biyeksiya"]
            ]},
            { id: 'graphs', title: "IV. Graflar nazariyasi (15–20)", items: [
                [15, "15. Graflar va tugun darajalari"],
                [16, "16. Qo'shnilik va Insidentlik matritsalari"],
                [17, "17. BFS va DFS aylanib chiqish"],
                [18, "18. Eyler va Gamilton yo'llari/sikllari"],
                [19, "19. Eng qisqa yo'l: Deykstra algoritmi"],
                [20, "20. Minimal tayanch daraxt (Kruskal)"]
            ]},
            { id: 'combinatorics', title: "V. Kombinatorika (21–24)", items: [
                [21, "21. P(n), A(n,k), C(n,k) formulalar"],
                [22, "22. Takroriy kombinatorika va !n"],
                [23, "23. Nyuton binomi va Paskal uchburchagi"],
                [24, "24. Katalan sonlari va Tanlov daraxti"]
            ]}
        ],
        resLabels: {
            formulaType: "Formula turi:", minKmap: "Minimallashtirilgan (Karno):", zheg: "Jegalkin ko'phadi:",
            inClass: "✔ Kiradi", notInClass: "✖ Kirmaydi", yes: "✔ HA", no: "✖ YO'Q",
            domR: "Aniqlanish sohasi D(R₁):", codR: "Qiymatlar sohasi E(R₁):", invR: "Teskari R₁⁻¹:",
            compRR: "Kompozitsiya R₁ ∘ R₁:", compR1R2: "Kompozitsiya R₁ ∘ R₂:", eqCls: "Ekvivalentlik sinflari:",
            dijk: "Eng qisqa yo'l (Deykstra):", noPath: "Yo'l topilmadi", dist: "Masofa",
            mst: "Minimal daraxt (Kruskal, W={w}):", bfs: "BFS (Eniga aylanish):", dfs: "DFS (Chuqurlikka aylanish):",
            euler: "Eyler tahlili:", degs: "Tugun darajalari:", chrom: "Xromatik son:",
            adjMat: "Qo'shnilik matritsasi:", incMat: "Insidentlik matritsasi:",
            binom: "Nyuton binomi:", combs: "Guruhlashlar", perms: "O'rinlashtirishlar:"
        }
    },
    en: {
        brandSub: "Unlimited Sets • Vector Graphics",
        lightMode: "☀️ Light Mode",
        darkMode: "🌙 Dark Mode",
        pngBtn: "🖼️ Export PNG",
        printBtn: "🖨️ PDF",
        solHeader: "SOLUTION & STEP-BY-STEP EXPLANATION",
        copyBtn: "📋 Copy",
        copied: "✔ Copied",
        calcBtn: "Calculate",
        vectorDraw: "Vector diagram",
        whatToFind: "What to compute? (Select)",
        addSet: "+ Add New Set",
        delSet: "Remove",
        setsLabel1: "1. Enter Sets (Add as many as needed — chart adapts automatically)",
        univLabel: "Universal Set U",
        customExprLabel: "Custom set expression (e.g., (A ∪ B) \\ (C ∪ D))",
        opUnion: "∪ (Union)", opInter: "∩ (Intersect)", opDiff: "\\ (Diff)", opSym: "△ (SymDiff)", opComp: "~ (Complement)",
        tUnion: "Union (∪)", tInter: "Intersection (∩)", tDiff: "Difference (\\)", tSym: "Symmetric Diff (△)",
        tComp: "Complement (Ā)", tCart: "Cartesian Product (A×B)", tPower: "Power Set P(A)", tLaws: "De Morgan & Partition",
        modeFormula: "Enter Formula", modeKmap: "Enter Minterms ∑m(...)",
        logicExprLabel: "Enter Boolean formula (variables A, B, C, D, E, F)",
        opAnd: "∧ (AND)", opOr: "∨ (OR)", opNot: "¬ (NOT)", opImp: "→ (Implies)", opEq: "↔ (Equiv)", opXor: "⊕ (XOR)",
        varsCount: "Number of variables", vars2: "2 vars (A, B)", vars3: "3 vars (A, B, C)", vars4: "4 vars (A, B, C, D)",
        mintermsList: "Minterms list ∑m(...)",
        tKmap: "K-Map Minimization", tNormal: "SDNF & SCNF", tZheg: "Zhegalkin Polynomial", tPost: "Post Classes (T0,T1,S,M,L)", tTable: "Truth Table",
        relBase: "Base Set A", relR1: "Relation R₁ Pairs", relR2: "Relation R₂ (for composition)",
        tRelProps: "Properties (Reflexive, Symmetric...)", tRelOps: "D(R), E(R), R⁻¹, R₁∘R₂, Equivalence Classes", tRelMat: "Binary Matrix M(R)",
        edgesLabel: "Edges (Node1 Node2 Weight — enter any number of lines)",
        startNode: "Start Node", endNode: "End Node", graphType: "Graph Type",
        undirected: "Undirected Graph", directed: "Directed Graph (Digraph)",
        tDijk: "Shortest Path (Dijkstra)", tMst: "Minimum Spanning Tree (Kruskal)", tTrav: "BFS & DFS", tEuler: "Eulerian, Degrees & Chromatic", tMat: "Adjacency & Incidence Matrices",
        combN: "n (Total items)", combK: "k (Selected items)",
        tBasic: "P(n), A(n,k), C(n,k)", tRep: "With Repetition", tBinom: "Binomial Expansion", tSpec: "Derangements (!n) & Catalan",
        gfxVenn: "EULER–VENN DIAGRAM", gfxGate: "LOGIC GATE CIRCUIT", gfxKmap: "KARNAUGH MAP (K-MAP)",
        gfxDigraph: "DIRECTED GRAPH (DIGRAPH)", gfxMst: "MINIMUM SPANNING TREE (KRUSKAL)", gfxGraph: "GRAPH VISUALIZATION",
        gfxTree: "DECISION / CHOICE TREE", gfxPascal: "PASCAL'S TRIANGLE",
        stepsTitle: "Step-by-step explanation:",
        forSets: "For {n} sets",
        outsideU: "Outside in U",
        totalSets: "Total {n} sets",
        commonInter: "Common ∩",
        groupLbl: "Group",
        noNodes: "No vertices entered",
        enterN: "Enter n > 0",
        kmap56: "For 5–6 variables, the Truth Table, SDNF, SCNF, and Zhegalkin Polynomial are computed on the left.",
        sections: [
            { id: 'sets', title: "I. Set Theory (1–5)", items: [
                [1, "1. Sets & Basic Operations (∪, ∩, \\)"],
                [2, "2. Euler–Venn Diagrams"],
                [3, "3. Set Algebra & De Morgan's Laws"],
                [4, "4. Power Set P(A) & Cartesian Product"],
                [5, "5. Set Partitions"]
            ]},
            { id: 'logic', title: "II. Mathematical Logic (6–10)", items: [
                [6, "6. Propositions & Truth Tables"],
                [7, "7. Tautology, Contradiction & Equivalence"],
                [8, "8. SDNF & SCNF Normal Forms"],
                [9, "9. Karnaugh Map (K-Map) Simplification"],
                [10, "10. Zhegalkin Polynomial, Post Classes & Gates"]
            ]},
            { id: 'relations', title: "III. Binary Relations (11–14)", items: [
                [11, "11. Binary Relations, D(R), E(R), R⁻¹"],
                [12, "12. Reflexive, Symmetric & Transitive"],
                [13, "13. Equivalence & Partial Order"],
                [14, "14. Functions: Injective, Surjective, Bijective"]
            ]},
            { id: 'graphs', title: "IV. Graph Theory (15–20)", items: [
                [15, "15. Graphs & Vertex Degrees"],
                [16, "16. Adjacency & Incidence Matrices"],
                [17, "17. Graph Traversal: BFS & DFS"],
                [18, "18. Eulerian & Hamiltonian Paths/Circuits"],
                [19, "19. Shortest Path: Dijkstra's Algorithm"],
                [20, "20. Minimum Spanning Tree (Kruskal)"]
            ]},
            { id: 'combinatorics', title: "V. Combinatorics (21–24)", items: [
                [21, "21. P(n), A(n,k), C(n,k) Formulas"],
                [22, "22. Repetitions & Derangements (!n)"],
                [23, "23. Binomial Theorem & Pascal's Triangle"],
                [24, "24. Catalan Numbers & Choice Tree"]
            ]}
        ],
        resLabels: {
            formulaType: "Formula type:", minKmap: "Minimized (K-Map):", zheg: "Zhegalkin polynomial:",
            inClass: "✔ Belongs", notInClass: "✖ Does not belong", yes: "✔ YES", no: "✖ NO",
            domR: "Domain D(R₁):", codR: "Codomain E(R₁):", invR: "Inverse R₁⁻¹:",
            compRR: "Composition R₁ ∘ R₁:", compR1R2: "Composition R₁ ∘ R₂:", eqCls: "Equivalence classes:",
            dijk: "Shortest path (Dijkstra):", noPath: "No path found", dist: "Distance",
            mst: "Minimum Spanning Tree (Kruskal, W={w}):", bfs: "BFS (Breadth-First):", dfs: "DFS (Depth-First):",
            euler: "Eulerian analysis:", degs: "Vertex degrees:", chrom: "Chromatic number:",
            adjMat: "Adjacency matrix:", incMat: "Incidence matrix:",
            binom: "Binomial expansion:", combs: "Combinations", perms: "Permutations:"
        }
    },
    ru: {
        brandSub: "Бесконечные множества • Векторная графика",
        lightMode: "☀️ Светлая тема",
        darkMode: "🌙 Тёмная тема",
        pngBtn: "🖼️ График (PNG)",
        printBtn: "🖨️ PDF",
        solHeader: "РЕШЕНИЕ И ПОШАГОВОЕ ПОЯСНЕНИЕ",
        copyBtn: "📋 Копия",
        copied: "✔ Скопировано",
        calcBtn: "Вычислить",
        vectorDraw: "Векторный чертёж",
        whatToFind: "Что вычислить? (Отметьте)",
        addSet: "+ Добавить множество",
        delSet: "Удалить",
        setsLabel1: "1. Введите множества (Добавляйте сколько угодно — график подстроится)",
        univLabel: "Универсум U",
        customExprLabel: "Произвольное выражение (например: (A ∪ B) \\ (C ∪ D))",
        opUnion: "∪ (Объединение)", opInter: "∩ (Пересечение)", opDiff: "\\ (Разность)", opSym: "△ (Симм. разн.)", opComp: "~ (Дополнение)",
        tUnion: "Объединение (∪)", tInter: "Пересечение (∩)", tDiff: "Разность (\\)", tSym: "Симм. разность (△)",
        tComp: "Дополнение (Ā)", tCart: "Декартово произв. (A×B)", tPower: "Булеан P(A)", tLaws: "Де Морган и Разбиение",
        modeFormula: "Ввод формулы", modeKmap: "Ввод минтермов ∑m(...)",
        logicExprLabel: "Введите логическую формулу (переменные A, B, C, D, E, F)",
        opAnd: "∧ (И)", opOr: "∨ (ИЛИ)", opNot: "¬ (НЕ)", opImp: "→ (Импликация)", opEq: "↔ (Эквивалентность)", opXor: "⊕ (XOR)",
        varsCount: "Количество переменных", vars2: "2 перем. (A, B)", vars3: "3 перем. (A, B, C)", vars4: "4 перем. (A, B, C, D)",
        mintermsList: "Список минтермов ∑m(...)",
        tKmap: "Минимизация Карно", tNormal: "СДНФ и СКНФ", tZheg: "Полином Жегалкина", tPost: "Классы Поста (T0,T1,S,M,L)", tTable: "Таблица истинности",
        relBase: "Базовое множество A", relR1: "Пары отношения R₁", relR2: "Отношение R₂ (для композиции)",
        tRelProps: "Свойства (Рефлексивность, Симметричность...)", tRelOps: "D(R), E(R), R⁻¹, R₁∘R₂, Классы эквивалентности", tRelMat: "Бинарная матрица M(R)",
        edgesLabel: "Рёбра (Вершина1 Вершина2 Вес — сколько угодно строк)",
        startNode: "Начальная вершина", endNode: "Конечная вершина", graphType: "Тип графа",
        undirected: "Неориентированный граф", directed: "Ориентированный граф (Орграф)",
        tDijk: "Кратчайший путь (Дейкстра)", tMst: "Минимальное остовное дерево (Краскал)", tTrav: "Обход BFS и DFS", tEuler: "Эйлеровость, Степени и Хроматическое число", tMat: "Матрицы смежности и инцидентности",
        combN: "n (Всего элементов)", combK: "k (Выбираемых элементов)",
        tBasic: "P(n), A(n,k), C(n,k)", tRep: "С повторениями", tBinom: "Бином Ньютона", tSpec: "Беспорядки (!n) и Каталан",
        gfxVenn: "ДИАГРАММА ЭЙЛЕРА–ВЕННА", gfxGate: "СХЕМА ЛОГИЧЕСКИХ ЭЛЕМЕНТОВ", gfxKmap: "КАРТА КАРНО (K-MAP)",
        gfxDigraph: "ОРИЕНТИРОВАННЫЙ ГРАФ (ОРГРАФ)", gfxMst: "МИНИМАЛЬНОЕ ОСТОВНОЕ ДЕРЕВО (КРАСКАЛ)", gfxGraph: "ВИЗУАЛИЗАЦИЯ ГРАФА",
        gfxTree: "ДЕРЕВО ВЫБОРА", gfxPascal: "ТРЕУГОЛЬНИК ПАСКАЛЯ",
        stepsTitle: "Пошаговое пояснение:",
        forSets: "Для {n} множеств",
        outsideU: "Снаружи в U",
        totalSets: "Всего {n} множеств",
        commonInter: "Общее ∩",
        groupLbl: "Группа",
        noNodes: "Вершины не введены",
        enterN: "Введите n > 0",
        kmap56: "Для 5–6 переменных слева полностью вычислены Таблица истинности, СДНФ, СКНФ и полином Жегалкина.",
        sections: [
            { id: 'sets', title: "I. Теория множеств (1–5)", items: [
                [1, "1. Множества и основные операции (∪, ∩, \\)"],
                [2, "2. Диаграммы Эйлера–Венна"],
                [3, "3. Алгебра множеств и законы де Моргана"],
                [4, "4. Булеан P(A) и Декартово произведение"],
                [5, "5. Разбиение множества на классы"]
            ]},
            { id: 'logic', title: "II. Математическая логика (6–10)", items: [
                [6, "6. Высказывания и таблицы истинности"],
                [7, "7. Тавтология, противоречие и равносильность"],
                [8, "8. Нормальные формы СДНФ и СКНФ"],
                [9, "9. Минимизация по картам Карно (K-Map)"],
                [10, "10. Полином Жегалкина, классы Поста и схемы"]
            ]},
            { id: 'relations', title: "III. Бинарные отношения (11–14)", items: [
                [11, "11. Бинарные отношения, D(R), E(R), R⁻¹"],
                [12, "12. Рефлексивность, симметричность, транзитивность"],
                [13, "13. Эквивалентность и частичный порядок"],
                [14, "14. Отображения: инъекция, сюръекция, биекция"]
            ]},
            { id: 'graphs', title: "IV. Теория графов (15–20)", items: [
                [15, "15. Графы и степени вершин"],
                [16, "16. Матрицы смежности и инцидентности"],
                [17, "17. Обход графа: алгоритмы BFS и DFS"],
                [18, "18. Эйлеровы и гамильтоновы пути/циклы"],
                [19, "19. Кратчайший путь: алгоритм Дейкстры"],
                [20, "20. Минимальное остовное дерево (Краскал)"]
            ]},
            { id: 'combinatorics', title: "V. Комбинаторика (21–24)", items: [
                [21, "21. Формулы P(n), A(n,k), C(n,k)"],
                [22, "22. Комбинаторика с повторениями и !n"],
                [23, "23. Бином Ньютона и треугольник Паскаля"],
                [24, "24. Числа Каталана и дерево вариантов"]
            ]}
        ],
        resLabels: {
            formulaType: "Тип формулы:", minKmap: "Минимизировано (Карно):", zheg: "Полином Жегалкина:",
            inClass: "✔ Принадлежит", notInClass: "✖ Не принадлежит", yes: "✔ ДА", no: "✖ НЕТ",
            domR: "Область определения D(R₁):", codR: "Область значений E(R₁):", invR: "Обратное R₁⁻¹:",
            compRR: "Композиция R₁ ∘ R₁:", compR1R2: "Композиция R₁ ∘ R₂:", eqCls: "Классы эквивалентности:",
            dijk: "Кратчайший путь (Дейкстра):", noPath: "Путь не найден", dist: "Длина",
            mst: "Минимальный остов (Краскал, W={w}):", bfs: "BFS (Обход в ширину):", dfs: "DFS (Обход в глубину):",
            euler: "Эйлеров анализ:", degs: "Степени вершин:", chrom: "Хроматическое число:",
            adjMat: "Матрица смежности:", incMat: "Матрица инцидентности:",
            binom: "Бином Ньютона:", combs: "Сочетания", perms: "Размещения:"
        }
    }
};

const mavzuPresets = {
    1: {
        title: { uz: "1-mavzu. To'plamlar va asosiy amallar (∪, ∩, \\)", en: "Topic 1. Sets & Basic Operations (∪, ∩, \\)", ru: "Тема 1. Множества и основные операции (∪, ∩, \\)" },
        hint: { uz: "A, B, C... istalgancha to'plam ustida birlashma, kesishma va ayirma amallari.", en: "Union, intersection, and difference over any number of sets A, B, C...", ru: "Объединение, пересечение и разность над любым числом множеств A, B, C..." },
        sets: [{name:'A', val:'1, 2, 3, 4'}, {name:'B', val:'3, 4, 5, 6'}, {name:'C', val:'4, 6, 7'}], U: '1, 2, 3, 4, 5, 6, 7, 8', expr: '(A ∪ B) \\ C'
    },
    2: {
        title: { uz: "2-mavzu. Eyler–Venn diagrammalari", en: "Topic 2. Euler–Venn Diagrams", ru: "Тема 2. Диаграммы Эйлера–Венна" },
        hint: { uz: "2, 3 yoki 4+ to'plamlar uchun avtomatik moslashuvchi Eyler–Venn diagrammasi.", en: "Auto-adapting Euler–Venn diagram for 2, 3, or 4+ sets.", ru: "Автоматически адаптируемая диаграмма Эйлера–Венна для 2, 3 или 4+ множеств." },
        sets: [{name:'A', val:'a, b, c, d'}, {name:'B', val:'c, d, e, f'}, {name:'C', val:'b, d, f, g'}], U: 'a, b, c, d, e, f, g, h', expr: '(A ∩ B) ∪ C'
    },
    3: {
        title: { uz: "3-mavzu. To'plamlar algebrasi va De Morgan qonunlari", en: "Topic 3. Set Algebra & De Morgan's Laws", ru: "Тема 3. Алгебра множеств и законы де Моргана" },
        hint: { uz: "De Morgan qonunlari: ¬(A ∪ B) = Ā ∩ B̄ va ¬(A ∩ B) = Ā ∪ B̄ tekshiruvi.", en: "Verification of De Morgan's laws: ¬(A ∪ B) = Ā ∩ B̄ and ¬(A ∩ B) = Ā ∪ B̄.", ru: "Проверка законов де Моргана: ¬(A ∪ B) = Ā ∩ B̄ и ¬(A ∩ B) = Ā ∪ B̄." },
        sets: [{name:'A', val:'2, 4, 6, 8'}, {name:'B', val:'1, 2, 3, 4'}], U: '1, 2, 3, 4, 5, 6, 7, 8, 9', expr: '~(A ∪ B)'
    },
    4: {
        title: { uz: "4-mavzu. Bulian P(A) va Dekart ko'paytma (A × B)", en: "Topic 4. Power Set P(A) & Cartesian Product", ru: "Тема 4. Булеан P(A) и Декартово произведение" },
        hint: { uz: "Qism to'plamlar oilasi P(A) (quvvati 2^n) va juftliklar Dekart ko'paytmasi.", en: "Family of subsets P(A) (cardinality 2^n) and Cartesian product pairs.", ru: "Семейство подмножеств P(A) (мощность 2^n) и декартово произведение." },
        sets: [{name:'A', val:'1, 2, 3'}, {name:'B', val:'x, y'}], U: '1, 2, 3, x, y', expr: 'A △ B'
    },
    5: {
        title: { uz: "5-mavzu. To'plamni sinflarga bo'lish (Partition)", en: "Topic 5. Set Partitions", ru: "Тема 5. Разбиение множества на классы" },
        hint: { uz: "O'zaro kesishmaydigan to'plamlarning Universum U ni sinflarga bo'lishini tekshirish.", en: "Checking if mutually disjoint sets form a partition of Universal set U.", ru: "Проверка, образуют ли непересекающиеся множества разбиение универсума U." },
        sets: [{name:'A', val:'1, 3, 5, 7'}, {name:'B', val:'2, 4, 6, 8'}], U: '1, 2, 3, 4, 5, 6, 7, 8', expr: 'A ∪ B'
    },
    6: {
        title: { uz: "6-mavzu. Mulohazalar va Haqiqat jadvallari", en: "Topic 6. Propositions & Truth Tables", ru: "Тема 6. Высказывания и таблицы истинности" },
        hint: { uz: "Mantiqiy amallar (∧, ∨, ¬, →, ↔) asosida haqiqat jadvalini qurish.", en: "Building truth tables for logical operations (∧, ∨, ¬, →, ↔).", ru: "Построение таблиц истинности для логических операций (∧, ∨, ¬, →, ↔)." },
        expr: '(A → B) ∧ (B ∨ ¬C)'
    },
    7: {
        title: { uz: "7-mavzu. Tavtologiya, Ziddiyat va Mantiqiy teng kuchlilik", en: "Topic 7. Tautology, Contradiction & Equivalence", ru: "Тема 7. Тавтология, противоречие и равносильность" },
        hint: { uz: "Aynan chin (Tavtologiya) yoki aynan yolg'on (Ziddiyat) formulalarni aniqlash.", en: "Identifying always-true (Tautology) or always-false (Contradiction) formulas.", ru: "Определение тождественно истинных (тавтология) и ложных (противоречие) формул." },
        expr: '(A → B) ↔ (¬A ∨ B)'
    },
    8: {
        title: { uz: "8-mavzu. SDNF va SKNF normal shakllari", en: "Topic 8. SDNF & SCNF Normal Forms", ru: "Тема 8. Нормальные формы СДНФ и СКНФ" },
        hint: { uz: "Mukammal dizyunktiv (SDNF) va mukammal konyunktiv (SKNF) normal shakllar.", en: "Principal Disjunctive (SDNF) and Conjunctive (SCNF) normal forms.", ru: "Совершенная дизъюнктивная (СДНФ) и конъюнктивная (СКНФ) нормальные формы." },
        expr: '(A ∨ B) ∧ (¬A ∨ C)'
    },
    9: {
        title: { uz: "9-mavzu. Karno kartalari (K-Map) orqali soddalashtirish", en: "Topic 9. Karnaugh Map (K-Map) Simplification", ru: "Тема 9. Минимизация по картам Карно (K-Map)" },
        hint: { uz: "Mintermlar to'plami ∑m(...) bo'yicha Karno kartasida guruhlash va minimallashtirish.", en: "Grouping and minimizing Boolean functions via Karnaugh maps from minterms ∑m(...).", ru: "Группировка и минимизация функций по картам Карно из минтермов ∑m(...)." },
        num_vars: '4', minterms: '0, 1, 2, 5, 8, 9, 10'
    },
    10: {
        title: { uz: "10-mavzu. Jegalkin ko'phadi, Post sinflari va Sxemalar", en: "Topic 10. Zhegalkin Polynomial, Post Classes & Gates", ru: "Тема 10. Полином Жегалкина, классы Поста и схемы" },
        hint: { uz: "ANF (Jegalkin ko'phadi), Post to'liqlik sinflari (T0, T1, S, M, L) va mantiqiy sxema.", en: "Algebraic Normal Form (ANF), Post completeness classes, and logic gate diagram.", ru: "Полином Жегалкина (АНФ), классы полноты Поста (T0, T1, S, M, L) и логическая схема." },
        expr: '(A ∧ B) ⊕ C'
    },
    11: {
        title: { uz: "11-mavzu. Binar munosabatlar, D(R), E(R) va R⁻¹", en: "Topic 11. Binary Relations, D(R), E(R) & R⁻¹", ru: "Тема 11. Бинарные отношения, D(R), E(R) и R⁻¹" },
        hint: { uz: "Aniqlanish sohasi D(R), qiymatlar sohasi E(R) va teskari munosabat R⁻¹.", en: "Domain D(R), codomain E(R), inverse relation R⁻¹, and composition.", ru: "Область определения D(R), область значений E(R) и обратное отношение R⁻¹." },
        set: '1, 2, 3, 4', p1: '(1,2), (2,3), (3,4), (1,4)', p2: '(2,1), (3,2)'
    },
    12: {
        title: { uz: "12-mavzu. Refleksivlik, Simmetriklik va Tranzitivlik", en: "Topic 12. Reflexive, Symmetric & Transitive Properties", ru: "Тема 12. Рефлексивность, симметричность и транзитивность" },
        hint: { uz: "Munosabatning asosiy 5 ta xossasini isbot bilan tekshirish.", en: "Checking the 5 core relation properties with counterexamples.", ru: "Проверка 5 основных свойств бинарного отношения с контрпримерами." },
        set: '1, 2, 3', p1: '(1,1), (2,2), (3,3), (1,2), (2,1)', p2: '(1,3)'
    },
    13: {
        title: { uz: "13-mavzu. Ekvivalentlik va Qisman tartib munosabatlari", en: "Topic 13. Equivalence & Partial Order Relations", ru: "Тема 13. Отношения эквивалентности и частичного порядка" },
        hint: { uz: "Ekvivalentlik sinflari va qisman tartib (refleksiv + antisimmetrik + tranzitiv).", en: "Equivalence classes and partial order (reflexive + antisymmetric + transitive).", ru: "Классы эквивалентности и частичный порядок (рефлексивность + антисимметричность + транзитивность)." },
        set: '1, 2, 3, 4', p1: '(1,1), (2,2), (3,3), (4,4), (1,2), (2,1), (3,4), (4,3)', p2: '(1,3)'
    },
    14: {
        title: { uz: "14-mavzu. Akslantirishlar: Inyeksiya, Syuryeksiya, Biyeksiya", en: "Topic 14. Mappings: Injective, Surjective, Bijective", ru: "Тема 14. Отображения: инъекция, сюръекция, биекция" },
        hint: { uz: "Binar munosabatning funksiya (biyeksiya) bo'lish shartlarini tekshirish.", en: "Verifying function, injection, surjection, and bijection conditions.", ru: "Проверка условий функции, инъекции, сюръекции и биекции." },
        set: '1, 2, 3, 4', p1: '(1,2), (2,3), (3,4), (4,1)', p2: '(1,1), (2,2)'
    },
    15: {
        title: { uz: "15-mavzu. Graflar va tugun darajalari", en: "Topic 15. Graphs & Vertex Degrees", ru: "Тема 15. Графы и степени вершин" },
        hint: { uz: "Graf tugunlari darajasi deg(v), yo'naltirilgan grafda kiruvchi va chiquvchi darajalar.", en: "Vertex degrees deg(v), in-degree and out-degree in directed graphs.", ru: "Степени вершин deg(v), полустепени захода и исхода в орграфах." },
        edges: 'A B 1\nA C 1\nB C 1\nC D 1\nD E 1', start: 'A', end: 'E', dir: '0'
    },
    16: {
        title: { uz: "16-mavzu. Qo'shnilik va Insidentlik matritsalari", en: "Topic 16. Adjacency & Incidence Matrices", ru: "Тема 16. Матрицы смежности и инцидентности" },
        hint: { uz: "Grafning qo'shnilik A(G) va insidentlik I(G) matritsalarini qurish.", en: "Constructing adjacency A(G) and incidence I(G) matrices of a graph.", ru: "Построение матриц смежности A(G) и инцидентности I(G) графа." },
        edges: '1 2 1\n1 3 1\n2 3 1\n2 4 1\n3 4 1', start: '1', end: '4', dir: '0'
    },
    17: {
        title: { uz: "17-mavzu. Grafni aylanib chiqish: BFS va DFS algoritmlari", en: "Topic 17. Graph Traversal: BFS & DFS Algorithms", ru: "Тема 17. Обход графа: алгоритмы BFS и DFS" },
        hint: { uz: "Eniga qidirish (BFS) va chuqurlikka qidirish (DFS) tartibini topish.", en: "Finding Breadth-First Search (BFS) and Depth-First Search (DFS) orders.", ru: "Нахождение порядка обхода в ширину (BFS) и в глубину (DFS)." },
        edges: 'A B 1\nA C 1\nB D 1\nB E 1\nC F 1\nE F 1', start: 'A', end: 'F', dir: '0'
    },
    18: {
        title: { uz: "18-mavzu. Eyler va Gamilton yo'llari hamda sikllari", en: "Topic 18. Eulerian & Hamiltonian Paths/Circuits", ru: "Тема 18. Эйлеровы и гамильтоновы пути и циклы" },
        hint: { uz: "Grafda Eyler sikli yoki yo'li mavjudligini tugun darajalari orqali aniqlash.", en: "Determining Eulerian path/circuit existence via vertex degrees.", ru: "Определение существования эйлерова пути или цикла по степеням вершин." },
        edges: 'A B 1\nB C 1\nC D 1\nD A 1\nA C 1\nB D 1', start: 'A', end: 'D', dir: '0'
    },
    19: {
        title: { uz: "19-mavzu. Eng qisqa yo'l: Deykstra algoritmi", en: "Topic 19. Shortest Path: Dijkstra's Algorithm", ru: "Тема 19. Кратчайший путь: алгоритм Дейкстры" },
        hint: { uz: "Vaznli grafda ikki tugun orasidagi eng qisqa yo'lni topish.", en: "Finding the shortest weighted path between two vertices.", ru: "Поиск кратчайшего пути во взвешенном графе между двумя вершинами." },
        edges: 'A B 4\nA C 2\nB C 1\nB D 5\nC D 8\nC E 10\nD E 2', start: 'A', end: 'E', dir: '0'
    },
    20: {
        title: { uz: "20-mavzu. Daraxtlar va Minimal tayanch daraxt (Kruskal)", en: "Topic 20. Trees & Minimum Spanning Tree (Kruskal)", ru: "Тема 20. Деревья и минимальное остовное дерево (Краскал)" },
        hint: { uz: "Bog'langan vaznli grafning minimal tayanch daraxtini (MST) qurish.", en: "Building the Minimum Spanning Tree (MST) of a connected weighted graph.", ru: "Построение минимального остовного дерева (MST) связного взвешенного графа." },
        edges: 'A B 3\nA D 1\nB D 3\nB C 1\nC D 1\nC E 5\nD E 6', start: 'A', end: 'E', dir: '0'
    },
    21: {
        title: { uz: "21-mavzu. P(n), A(n,k), C(n,k) formulalar", en: "Topic 21. P(n), A(n,k), C(n,k) Formulas", ru: "Тема 21. Формулы P(n), A(n,k), C(n,k)" },
        hint: { uz: "Takrorsiz o'rin almashtirish, o'rinlashtirish va guruhlash hisob-kitobi.", en: "Calculating permutations and combinations without repetition.", ru: "Вычисление перестановок, размещений и сочетаний без повторений." },
        n: 6, k: 3
    },
    22: {
        title: { uz: "22-mavzu. Takroriy kombinatorika va Tartibsizliklar (!n)", en: "Topic 22. Combinatorics with Repetition & Derangements (!n)", ru: "Тема 22. Комбинаторика с повторениями и беспорядки (!n)" },
        hint: { uz: "Takroriy tanlashlar va subfaktorial (hech bir element o'z joyida qolmasligi).", en: "Selections with repetition and subfactorial (no fixed points).", ru: "Выборки с повторениями и субфакториал (ни один элемент не на своём месте)." },
        n: 5, k: 3
    },
    23: {
        title: { uz: "23-mavzu. Nyuton binomi va Paskal uchburchagi", en: "Topic 23. Binomial Theorem & Pascal's Triangle", ru: "Тема 23. Бином Ньютона и треугольник Паскаля" },
        hint: { uz: "(a + b)^n yoyilmasi va Paskal uchburchagida C(n,k) o'rni.", en: "(a + b)^n expansion and highlighting C(n,k) in Pascal's triangle.", ru: "Разложение (a + b)^n и выделение C(n,k) в треугольнике Паскаля." },
        n: 6, k: 2
    },
    24: {
        title: { uz: "24-mavzu. Katalan sonlari va Tanlovlar daraxti", en: "Topic 24. Catalan Numbers & Choice Tree", ru: "Тема 24. Числа Каталана и дерево вариантов" },
        hint: { uz: "Katalan sonlari Cat(n) va imkoniyatlar daraxti grafikasi.", en: "Catalan numbers Cat(n) and visual decision tree.", ru: "Числа Каталана Cat(n) и визуализация дерева выбора." },
        n: 4, k: 2
    }
};

let dynamicSets = [
    { name: 'A', val: '1, 2, 3, 4' },
    { name: 'B', val: '3, 4, 5, 6' },
    { name: 'C', val: '4, 6, 7' }
];

function t(key, vars = {}) {
    const dict = UI_TEXT[currentLang] || UI_TEXT.uz;
    let str = dict[key] ?? UI_TEXT.uz[key] ?? key;
    for (const [k, v] of Object.entries(vars)) {
        str = str.replaceAll(`{${k}}`, v);
    }
    return str;
}

function setLang(lang) {
    currentLang = lang;
    localStorage.setItem('mathcore_lang', lang);
    document.documentElement.lang = lang;

    document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('active'));
    const activeBtn = document.getElementById('lang-' + lang);
    if (activeBtn) activeBtn.classList.add('active');

    document.getElementById('brandSub').innerText = t('brandSub');
    const isLight = document.body.classList.contains('light-mode');
    document.getElementById('themeBtn').innerText = isLight ? t('darkMode') : t('lightMode');
    document.getElementById('pngBtn').innerText = t('pngBtn');
    document.getElementById('printBtn').innerText = t('printBtn');
    document.getElementById('solHeader').innerText = t('solHeader');
    document.getElementById('copyBtn').innerText = t('copyBtn');
    document.getElementById('calcBtn').innerText = t('calcBtn');

    renderSidebar();
    const preset = mavzuPresets[activeMavzu] || {};
    document.getElementById('pageTitle').innerText = (preset.title && preset.title[currentLang]) || "";
    document.getElementById('pageHint').innerText = (preset.hint && preset.hint[currentLang]) || "";
    renderInputs(preset);
    solveNow();
}

function renderSidebar() {
    const nav = document.getElementById('sidebarNav');
    const secs = UI_TEXT[currentLang].sections;
    nav.innerHTML = secs.map(sec => {
        const isSecOpen = sec.id === activeTopic;
        return `
            <div class="sec-box">
                <button class="sec-btn ${isSecOpen ? 'active' : ''}" id="sec-${sec.id}" onclick="pick('${sec.id}', ${sec.items[0][0]})">
                    <span>${sec.title}</span><span>▾</span>
                </button>
                <div class="sub-list ${isSecOpen ? 'open' : ''}" id="list-${sec.id}">
                    ${sec.items.map(([num, label]) => `
                        <button class="sub-btn ${activeMavzu === num ? 'active' : ''}" onclick="pick('${sec.id}', ${num})">${label}</button>
                    `).join('')}
                </div>
            </div>
        `;
    }).join('');
}

function toggleTheme() {
    document.body.classList.toggle('light-mode');
    const isLight = document.body.classList.contains('light-mode');
    document.getElementById('themeBtn').innerText = isLight ? t('darkMode') : t('lightMode');
}

function autoSolve() {
    clearTimeout(timer);
    timer = setTimeout(solveNow, 250);
}

function insertSymbol(inputId, sym) {
    const el = document.getElementById(inputId);
    if (!el) return;
    const start = el.selectionStart || el.value.length;
    const end = el.selectionEnd || el.value.length;
    el.value = el.value.substring(0, start) + sym + el.value.substring(end);
    el.focus();
    autoSolve();
}

function getCheckedTargets(clsName) {
    return Array.from(document.querySelectorAll('.' + clsName + ':checked')).map(cb => cb.value);
}

function addSetRow() {
    const letters = 'ABCDEFGHIJKLMNOPQRSTVWXYZ';
    let nextName = 'D';
    for (let ch of letters) {
        if (!dynamicSets.some(s => s.name === ch)) { nextName = ch; break; }
    }
    dynamicSets.push({ name: nextName, val: '' });
    renderInputs();
    autoSolve();
}

function removeSetRow(idx) {
    if (dynamicSets.length <= 1) return;
    dynamicSets.splice(idx, 1);
    renderInputs();
    autoSolve();
}

function updateSetVal(idx, field, value) {
    dynamicSets[idx][field] = value;
    autoSolve();
}

function pick(topic, mavzuNum) {
    activeTopic = topic;
    activeMavzu = mavzuNum;
    const preset = mavzuPresets[mavzuNum] || {};

    if (mavzuNum === 9) logicMode = 'kmap';
    else if (topic === 'logic') logicMode = 'formula';

    if (topic === 'sets' && preset.sets) {
        dynamicSets = JSON.parse(JSON.stringify(preset.sets));
    }

    renderSidebar();
    document.getElementById('pageTitle').innerText = (preset.title && preset.title[currentLang]) || "";
    document.getElementById('pageHint').innerText = (preset.hint && preset.hint[currentLang]) || "";
    renderInputs(preset);
    solveNow();
}

function setLogicMode(m) {
    logicMode = m;
    renderInputs(mavzuPresets[activeMavzu] || {});
    solveNow();
}

function renderInputs(preset = {}) {
    const p = document.getElementById('inputPanel');
    const gH = document.getElementById('gfxHeader');

    if (activeTopic === 'sets') {
        gH.innerText = t('gfxVenn');
        let setsHtml = dynamicSets.map((s, idx) => `
            <div style="background:var(--input-bg); padding:10px; border-radius:12px; border:1px solid var(--border);">
                <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                    <input type="text" value="${s.name}" maxlength="3" style="width:52px; font-weight:700; text-align:center; padding:4px; color:var(--accent);" oninput="updateSetVal(${idx}, 'name', this.value)">
                    ${dynamicSets.length > 1 ? `<button class="btn btn-red" onclick="removeSetRow(${idx})">${t('delSet')}</button>` : ''}
                </div>
                <input type="text" value="${s.val}" placeholder="1, 2, 3..." oninput="updateSetVal(${idx}, 'val', this.value)">
            </div>
        `).join('');

        p.innerHTML = `
            <div class="section-label">
                <span>${t('setsLabel1')}</span>
                <button class="btn btn-green" onclick="addSetRow()">${t('addSet')}</button>
            </div>
            <div class="grid-inputs">${setsHtml}</div>

            <div class="grid-inputs" style="margin-top:12px;">
                <div>
                    <label>${t('univLabel')}</label>
                    <input type="text" id="setU" value="${preset.U || '1, 2, 3, 4, 5, 6, 7, 8'}" oninput="autoSolve()">
                </div>
                <div style="grid-column: span 2;">
                    <label>${t('customExprLabel')}</label>
                    <div class="op-bar">
                        <button class="op-btn" onclick="insertSymbol('customSetExpr', ' ∪ ')">${t('opUnion')}</button>
                        <button class="op-btn" onclick="insertSymbol('customSetExpr', ' ∩ ')">${t('opInter')}</button>
                        <button class="op-btn" onclick="insertSymbol('customSetExpr', ' \\ ')">${t('opDiff')}</button>
                        <button class="op-btn" onclick="insertSymbol('customSetExpr', ' △ ')">${t('opSym')}</button>
                        <button class="op-btn" onclick="insertSymbol('customSetExpr', '~')">${t('opComp')}</button>
                    </div>
                    <input type="text" id="customSetExpr" value="${preset.expr || '(A ∪ B) \\ C'}" oninput="autoSolve()">
                </div>
            </div>

            <div class="target-box">
                <div class="section-label"><span>${t('whatToFind')}</span></div>
                <div class="chip-group">
                    <label class="chip"><input type="checkbox" class="set-target" value="union" checked onchange="autoSolve()"> ${t('tUnion')}</label>
                    <label class="chip"><input type="checkbox" class="set-target" value="inter" checked onchange="autoSolve()"> ${t('tInter')}</label>
                    <label class="chip"><input type="checkbox" class="set-target" value="diff" checked onchange="autoSolve()"> ${t('tDiff')}</label>
                    <label class="chip"><input type="checkbox" class="set-target" value="symdiff" checked onchange="autoSolve()"> ${t('tSym')}</label>
                    <label class="chip"><input type="checkbox" class="set-target" value="comp" checked onchange="autoSolve()"> ${t('tComp')}</label>
                    <label class="chip"><input type="checkbox" class="set-target" value="cartesian" checked onchange="autoSolve()"> ${t('tCart')}</label>
                    <label class="chip"><input type="checkbox" class="set-target" value="power" checked onchange="autoSolve()"> ${t('tPower')}</label>
                    <label class="chip"><input type="checkbox" class="set-target" value="laws" checked onchange="autoSolve()"> ${t('tLaws')}</label>
                </div>
            </div>
        `;
    }
    else if (activeTopic === 'logic') {
        gH.innerText = activeMavzu === 10 ? t('gfxGate') : t('gfxKmap');
        p.innerHTML = `
            <div style="display:flex; gap:8px; margin-bottom:12px;">
                <button class="btn" style="background:${logicMode==='formula'?'var(--primary)':'var(--card)'}; color:${logicMode==='formula'?'white':'var(--text)'};" onclick="setLogicMode('formula')">${t('modeFormula')}</button>
                <button class="btn" style="background:${logicMode==='kmap'?'var(--primary)':'var(--card)'}; color:${logicMode==='kmap'?'white':'var(--text)'};" onclick="setLogicMode('kmap')">${t('modeKmap')}</button>
            </div>
            ${logicMode === 'formula' ? `
                <div>
                    <label>${t('logicExprLabel')}</label>
                    <div class="op-bar">
                        <button class="op-btn" onclick="insertSymbol('logicExpr', ' ∧ ')">${t('opAnd')}</button>
                        <button class="op-btn" onclick="insertSymbol('logicExpr', ' ∨ ')">${t('opOr')}</button>
                        <button class="op-btn" onclick="insertSymbol('logicExpr', '¬')">${t('opNot')}</button>
                        <button class="op-btn" onclick="insertSymbol('logicExpr', ' → ')">${t('opImp')}</button>
                        <button class="op-btn" onclick="insertSymbol('logicExpr', ' ↔ ')">${t('opEq')}</button>
                        <button class="op-btn" onclick="insertSymbol('logicExpr', ' ⊕ ')">${t('opXor')}</button>
                    </div>
                    <input type="text" id="logicExpr" value="${preset.expr || '(A ∧ B) ∨ (¬A → C)'}" oninput="autoSolve()">
                </div>
            ` : `
                <div class="grid-inputs">
                    <div>
                        <label>${t('varsCount')}</label>
                        <select id="kmapVars" onchange="autoSolve()">
                            <option value="2">${t('vars2')}</option>
                            <option value="3">${t('vars3')}</option>
                            <option value="4" selected>${t('vars4')}</option>
                        </select>
                    </div>
                    <div>
                        <label>${t('mintermsList')}</label>
                        <input type="text" id="kmapMinterms" value="${preset.minterms || '0, 1, 2, 5, 8, 9, 10'}" oninput="autoSolve()">
                    </div>
                </div>
            `}
            <div class="target-box">
                <div class="section-label"><span>${t('whatToFind')}</span></div>
                <div class="chip-group">
                    <label class="chip"><input type="checkbox" class="logic-target" value="kmap" checked onchange="autoSolve()"> ${t('tKmap')}</label>
                    <label class="chip"><input type="checkbox" class="logic-target" value="normal" checked onchange="autoSolve()"> ${t('tNormal')}</label>
                    <label class="chip"><input type="checkbox" class="logic-target" value="zhegalkin" checked onchange="autoSolve()"> ${t('tZheg')}</label>
                    <label class="chip"><input type="checkbox" class="logic-target" value="post" checked onchange="autoSolve()"> ${t('tPost')}</label>
                    <label class="chip"><input type="checkbox" class="logic-target" value="table" checked onchange="autoSolve()"> ${t('tTable')}</label>
                </div>
            </div>
        `;
    }
    else if (activeTopic === 'relations') {
        gH.innerText = t('gfxDigraph');
        p.innerHTML = `
            <div class="grid-inputs">
                <div>
                    <label>${t('relBase')}</label>
                    <input type="text" id="relSet" value="${preset.set || '1, 2, 3, 4'}" oninput="autoSolve()">
                </div>
                <div>
                    <label>${t('relR1')}</label>
                    <input type="text" id="relPairs" value="${preset.p1 || '(1,1), (2,2), (3,3), (4,4), (1,2), (2,1), (2,3), (1,3)'}" oninput="autoSolve()">
                </div>
                <div>
                    <label>${t('relR2')}</label>
                    <input type="text" id="relPairs2" value="${preset.p2 || '(1,2), (2,4), (3,1)'}" oninput="autoSolve()">
                </div>
            </div>
            <div class="target-box">
                <div class="section-label"><span>${t('whatToFind')}</span></div>
                <div class="chip-group">
                    <label class="chip"><input type="checkbox" class="rel-target" value="props" checked onchange="autoSolve()"> ${t('tRelProps')}</label>
                    <label class="chip"><input type="checkbox" class="rel-target" value="ops" checked onchange="autoSolve()"> ${t('tRelOps')}</label>
                    <label class="chip"><input type="checkbox" class="rel-target" value="matrix" checked onchange="autoSolve()"> ${t('tRelMat')}</label>
                </div>
            </div>
        `;
    }
    else if (activeTopic === 'graphs') {
        gH.innerText = activeMavzu === 20 ? t('gfxMst') : t('gfxGraph');
        p.innerHTML = `
            <div class="grid-inputs">
                <div style="grid-column: span 2;">
                    <label>${t('edgesLabel')}</label>
                    <textarea id="graphEdges" rows="4" oninput="autoSolve()">${preset.edges || 'A B 4\nA C 2\nB C 1\nB D 5\nC D 8\nC E 10\nD E 2'}</textarea>
                </div>
                <div>
                    <label>${t('startNode')}</label>
                    <input type="text" id="graphStart" value="${preset.start || 'A'}" oninput="autoSolve()">
                    <label style="margin-top:8px;">${t('endNode')}</label>
                    <input type="text" id="graphEnd" value="${preset.end || 'E'}" oninput="autoSolve()">
                </div>
                <div>
                    <label>${t('graphType')}</label>
                    <select id="graphDirected" onchange="autoSolve()">
                        <option value="0" ${preset.dir !== '1' ? 'selected' : ''}>${t('undirected')}</option>
                        <option value="1" ${preset.dir === '1' ? 'selected' : ''}>${t('directed')}</option>
                    </select>
                </div>
            </div>
            <div class="target-box">
                <div class="section-label"><span>${t('whatToFind')}</span></div>
                <div class="chip-group">
                    <label class="chip"><input type="checkbox" class="graph-target" value="dijkstra" checked onchange="autoSolve()"> ${t('tDijk')}</label>
                    <label class="chip"><input type="checkbox" class="graph-target" value="mst" checked onchange="autoSolve()"> ${t('tMst')}</label>
                    <label class="chip"><input type="checkbox" class="graph-target" value="traversal" checked onchange="autoSolve()"> ${t('tTrav')}</label>
                    <label class="chip"><input type="checkbox" class="graph-target" value="euler" checked onchange="autoSolve()"> ${t('tEuler')}</label>
                    <label class="chip"><input type="checkbox" class="graph-target" value="matrices" checked onchange="autoSolve()"> ${t('tMat')}</label>
                </div>
            </div>
        `;
    }
    else if (activeTopic === 'combinatorics') {
        gH.innerText = activeMavzu === 24 ? t('gfxTree') : t('gfxPascal');
        p.innerHTML = `
            <div class="grid-inputs">
                <div><label>${t('combN')}</label><input type="number" id="combN" value="${preset.n ?? 5}" min="0" max="20" oninput="autoSolve()"></div>
                <div><label>${t('combK')}</label><input type="number" id="combK" value="${preset.k ?? 3}" min="0" max="20" oninput="autoSolve()"></div>
            </div>
            <div class="target-box">
                <div class="section-label"><span>${t('whatToFind')}</span></div>
                <div class="chip-group">
                    <label class="chip"><input type="checkbox" class="comb-target" value="basic" checked onchange="autoSolve()"> ${t('tBasic')}</label>
                    <label class="chip"><input type="checkbox" class="comb-target" value="rep" checked onchange="autoSolve()"> ${t('tRep')}</label>
                    <label class="chip"><input type="checkbox" class="comb-target" value="binom" checked onchange="autoSolve()"> ${t('tBinom')}</label>
                    <label class="chip"><input type="checkbox" class="comb-target" value="special" checked onchange="autoSolve()"> ${t('tSpec')}</label>
                </div>
            </div>
        `;
    }
}

async function solveNow() {
    let data = {};
    if (activeTopic === 'sets') {
        data = {
            setsList: dynamicSets,
            setU: document.getElementById('setU') ? document.getElementById('setU').value : '',
            customExpr: document.getElementById('customSetExpr') ? document.getElementById('customSetExpr').value : '',
            targets: getCheckedTargets('set-target')
        };
    } else if (activeTopic === 'logic') {
        data = {
            mode: logicMode,
            expr: document.getElementById('logicExpr') ? document.getElementById('logicExpr').value : '',
            num_vars: document.getElementById('kmapVars') ? document.getElementById('kmapVars').value : 4,
            minterms: document.getElementById('kmapMinterms') ? document.getElementById('kmapMinterms').value : '',
            targets: getCheckedTargets('logic-target')
        };
    } else if (activeTopic === 'relations') {
        data = {
            baseSet: document.getElementById('relSet').value,
            pairs: document.getElementById('relPairs').value,
            pairs2: document.getElementById('relPairs2').value,
            targets: getCheckedTargets('rel-target')
        };
    } else if (activeTopic === 'graphs') {
        data = {
            edges: document.getElementById('graphEdges').value,
            start: document.getElementById('graphStart').value,
            end: document.getElementById('graphEnd').value,
            directed: document.getElementById('graphDirected').value === '1',
            targets: getCheckedTargets('graph-target')
        };
    } else if (activeTopic === 'combinatorics') {
        data = {
            n: document.getElementById('combN').value,
            k: document.getElementById('combK').value,
            targets: getCheckedTargets('comb-target')
        };
    }

    const res = await fetch('/api/solve', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({topic: activeTopic, lang: currentLang, data})
    });
    const json = await res.json();
    renderAll(json);
}

function copySolution() {
    const text = document.getElementById('solutionPanel').innerText;
    if (!text) return;
    navigator.clipboard.writeText(text).then(() => {
        const btn = document.getElementById('copyBtn');
        btn.innerText = t('copied');
        setTimeout(() => btn.innerText = t('copyBtn'), 1500);
    });
}

function renderAll(res) {
    const sol = document.getElementById('solutionPanel');
    const gfx = document.getElementById('graphicPanel');
    const gfxSub = document.getElementById('gfxSub');
    const rl = UI_TEXT[currentLang].resLabels;

    if (res.error) {
        sol.innerHTML = `<div style="padding:12px; background:rgba(244,63,94,0.15); border:1px solid #f43f5e; border-radius:10px; color:#fb7185;">${res.error}</div>`;
        return;
    }

    if (activeTopic === 'sets') {
        let html = '';
        for (const [k, v] of Object.entries(res.results)) {
            const isCustom = k.startsWith('✨');
            html += `<div class="res-row" style="${isCustom ? 'border-color:var(--primary); background:rgba(16,185,129,0.12);' : ''}">
                <span>${k}</span><span class="res-val mono" style="${isCustom ? 'color:#fbbf24;' : ''}">${v}</span>
            </div>`;
        }
        if (res.steps && res.steps.length) {
            html += `<div style="margin-top:12px; padding:12px; background:var(--input-bg); border:1px solid var(--border); border-radius:12px; font-size:12px; line-height:1.65;">
                <div style="font-weight:700; color:var(--accent); margin-bottom:4px;">${t('stepsTitle')}</div>
                ${res.steps.map(s => `<div>${s}</div>`).join('')}
            </div>`;
        }
        sol.innerHTML = html;
        gfxSub.innerText = t('forSets', { n: res.venn.count });
        drawVennSVG(res.venn, gfx);
    }

    else if (activeTopic === 'logic') {
        gfxSub.innerText = t('vectorDraw');
        const tgt = res.targets || [];
        let html = `<div class="res-row"><span>${rl.formulaType}</span><span class="res-val">${res.formula_type}</span></div>`;
        if (tgt.includes('kmap')) {
            html += `<div class="res-row" style="border-color:var(--primary);">
                <span>${rl.minKmap}</span>
                <span class="res-val mono" style="color:var(--accent); font-size:15px;">F = ${res.kmap.simplified}</span>
            </div>`;
        }
        if (tgt.includes('normal')) {
            html += `
                <div class="res-row"><span>SDNF (${res.minterms_str}):</span><span class="res-val mono">${res.sdnf}</span></div>
                <div class="res-row"><span>SKNF (${res.maxterms_str}):</span><span class="res-val mono" style="color:#38bdf8;">${res.sknf}</span></div>
            `;
        }
        if (tgt.includes('zhegalkin')) {
            html += `<div class="res-row"><span>${rl.zheg}</span><span class="res-val mono" style="color:#fbbf24;">${res.zhegalkin}</span></div>`;
        }
        if (tgt.includes('post')) {
            html += `<div class="prop-grid" style="margin-top:8px;">
                ${Object.entries(res.post).map(([k, v]) => `
                    <div class="prop-card ${v ? 'prop-yes' : 'prop-no'}"><b>${k}:</b> ${v ? rl.inClass : rl.notInClass}</div>
                `).join('')}
            </div>`;
        }
        if (tgt.includes('table')) {
            html += `<div style="max-height:235px; overflow:auto; margin-top:8px;">
                <table>
                    <thead><tr><th>m</th>${res.vars.map(v => `<th>${v}</th>`).join('')}<th>F</th></tr></thead>
                    <tbody>
                        ${res.table.map(r => `
                            <tr style="${r.F ? 'background:rgba(16,185,129,0.12);' : ''}">
                                <td>${r.m}</td>
                                ${res.vars.map(v => `<td>${r[v]}</td>`).join('')}
                                <td style="font-weight:bold; color:${r.F ? '#10b981' : '#64748b'};">${r.F}</td>
                            </tr>
                        `).join('')}
                    </tbody>
                </table>
            </div>`;
        }
        sol.innerHTML = html;
        if (activeMavzu === 10) drawLogicGateSVG(res.kmap, gfx);
        else drawKmapSVG(res.kmap, gfx);
    }

    else if (activeTopic === 'relations') {
        gfxSub.innerText = t('vectorDraw');
        const tgt = res.targets || [];
        let html = '';
        if (tgt.includes('props')) {
            html += `<div class="prop-grid">
                ${res.properties.map(p => `
                    <div class="prop-card ${p.status ? 'prop-yes' : 'prop-no'}">
                        <div style="display:flex; justify-content:space-between; font-weight:700;">
                            <span>${p.name}</span><span>${p.status ? rl.yes : rl.no}</span>
                        </div>
                        <div style="color:var(--muted); margin-top:3px;">${p.reason}</div>
                    </div>
                `).join('')}
            </div>`;
        }
        if (tgt.includes('ops')) {
            html += `
                <div class="res-row"><span>${rl.domR}</span><span class="res-val mono">{ ${res.domain.join(', ')} }</span></div>
                <div class="res-row"><span>${rl.codR}</span><span class="res-val mono">{ ${res.codomain.join(', ')} }</span></div>
                <div class="res-row"><span>${rl.invR}</span><span class="res-val mono">{ ${res.inverse.join(', ')} }</span></div>
                <div class="res-row"><span>${rl.compRR}</span><span class="res-val mono">{ ${res.composition.join(', ')} }</span></div>
                <div class="res-row"><span>${rl.compR1R2}</span><span class="res-val mono" style="color:var(--secondary);">{ ${res.comp_r1r2.join(', ')} }</span></div>
                <div class="res-row"><span>${rl.eqCls}</span><span class="res-val mono">${res.eq_classes}</span></div>
            `;
        }
        if (tgt.includes('matrix')) {
            html += `<div style="margin-top:8px;">
                <table>
                    <tr><th>M(R₁)</th>${res.base_set.map(x => `<th>${x}</th>`).join('')}</tr>
                    ${res.matrix.map((row, i) => `<tr><th>${res.base_set[i]}</th>${row.map(v => `<td style="color:${v?'#10b981':'#64748b'}; font-weight:${v?'bold':'normal'};">${v}</td>`).join('')}</tr>`).join('')}
                </table>
            </div>`;
        }
        sol.innerHTML = html;
        const edges = res.pairs.map(([u, v]) => ({from: u, to: v, weight: ''}));
        drawGraphSVG(res.base_set, edges, true, [], [], gfx);
    }

    else if (activeTopic === 'graphs') {
        gfxSub.innerText = t('vectorDraw');
        const tgt = res.targets || [];
        let html = '';
        if (tgt.includes('dijkstra')) {
            html += `<div class="res-row" style="border-color:var(--primary);">
                <span>${rl.dijk}</span>
                <span class="res-val mono" style="color:var(--accent);">${res.shortest_path.length ? res.shortest_path.join(' → ') + ` (${rl.dist}: ` + res.shortest_dist + ')' : rl.noPath}</span>
            </div>`;
        }
        if (tgt.includes('mst') && !res.directed) {
            html += `<div class="res-row"><span>${rl.mst.replace('{w}', res.mst_weight)}</span><span class="res-val mono" style="color:#fbbf24;">${res.mst_edges.map(e => e[0]+'-'+e[1]+'('+e[2]+')').join(', ')}</span></div>`;
        }
        if (tgt.includes('traversal')) {
            html += `
                <div class="res-row"><span>${rl.bfs}</span><span class="res-val mono">${res.bfs.join(' → ')}</span></div>
                <div class="res-row"><span>${rl.dfs}</span><span class="res-val mono">${res.dfs.join(' → ')}</span></div>
            `;
        }
        if (tgt.includes('euler')) {
            html += `
                <div class="res-row"><span>${rl.euler}</span><span class="res-val">${res.euler_info}</span></div>
                <div class="res-row"><span>${rl.degs}</span><span class="res-val mono">${res.deg_summary}</span></div>
                <div class="res-row"><span>${rl.chrom}</span><span class="res-val mono">χ(G) ≈ ${res.chromatic}</span></div>
            `;
        }
        if (tgt.includes('matrices')) {
            html += `
                <div style="margin-top:8px;">
                    <div style="font-size:11.5px; color:var(--muted); margin-bottom:4px;">${rl.adjMat}</div>
                    <table>
                        <tr><th>#</th>${res.nodes.map(n => `<th>${n}</th>`).join('')}</tr>
                        ${res.adj_matrix.map((row, i) => `<tr><th>${res.nodes[i]}</th>${row.map(v => `<td style="color:${v?'#10b981':'#64748b'};">${v}</td>`).join('')}</tr>`).join('')}
                    </table>
                </div>
                <div style="margin-top:10px;">
                    <div style="font-size:11.5px; color:var(--muted); margin-bottom:4px;">${rl.incMat}</div>
                    <table>
                        <tr><th>#</th>${res.edges.map((e, idx) => `<th>e${idx+1}(${e.from}${e.to})</th>`).join('')}</tr>
                        ${res.inc_matrix.map((row, i) => `<tr><th>${res.nodes[i]}</th>${row.map(v => `<td>${v}</td>`).join('')}</tr>`).join('')}
                    </table>
                </div>
            `;
        }
        sol.innerHTML = html;
        drawGraphSVG(res.nodes, res.edges, res.directed, res.shortest_path, res.mst_edges, gfx, activeMavzu === 20);
    }

    else if (activeTopic === 'combinatorics') {
        gfxSub.innerText = t('vectorDraw');
        const tgt = res.targets || [];
        let html = '';
        for (const [k, v] of Object.entries(res.results)) {
            html += `<div class="res-row"><span>${k}</span><span class="res-val mono" style="font-size:14.5px;">${v}</span></div>`;
        }
        if (tgt.includes('binom')) {
            html += `<div class="res-row"><span>${rl.binom}</span><span class="res-val mono" style="color:#38bdf8;">${res.binom}</span></div>`;
        }
        html += `
            <div class="res-row"><span>${rl.combs} ({${res.sample.items.join(',')}}):</span><span class="res-val mono" style="color:var(--accent);">{ ${res.sample.combs.join(', ')} }</span></div>
            <div class="res-row"><span>${rl.perms}</span><span class="res-val mono" style="color:#fbbf24;">{ ${res.sample.perms.join(', ')} }</span></div>
        `;
        sol.innerHTML = html;
        if (activeMavzu === 24) drawTreeSVG(res.sample.items, gfx);
        else drawPascalSVG(res.pascal, res.n, res.k, gfx);
    }
}

// ==============================================================================
// ICHKI SVG GRAFIKLAR
// ==============================================================================

function drawVennSVG(v, box) {
    if (v.count <= 2) {
        box.innerHTML = `<svg id="mainSvg" viewBox="0 0 420 260" width="100%" style="max-width:460px;">
            <rect x="8" y="8" width="404" height="244" rx="16" fill="#0b1120" stroke="#1e293b" stroke-width="2"/>
            <text x="22" y="32" fill="#94a3b8" font-size="12" font-weight="bold">${t('outsideU')}: ${v.outside3.join(', ') || '∅'}</text>
            <circle cx="165" cy="135" r="78" fill="rgba(16,185,129,0.32)" stroke="#10b981" stroke-width="2.5"/>
            ${v.count === 2 ? `<circle cx="255" cy="135" r="78" fill="rgba(6,182,212,0.32)" stroke="#06b6d4" stroke-width="2.5"/>` : ''}
            <text x="115" y="74" fill="#34d399" font-size="16" font-weight="bold">${v.nA}</text>
            ${v.count === 2 ? `<text x="295" y="74" fill="#22d3ee" font-size="16" font-weight="bold">${v.nB}</text>` : ''}
            <text x="125" y="140" fill="#fff" font-size="13" text-anchor="middle">${v.onlyA.join(', ')}</text>
            ${v.count === 2 ? `
                <text x="210" y="140" fill="#fde047" font-size="13" font-weight="bold" text-anchor="middle">${v.AB.join(', ')}</text>
                <text x="295" y="140" fill="#fff" font-size="13" text-anchor="middle">${v.onlyB.join(', ')}</text>
            ` : ''}
        </svg>`;
        return;
    }

    if (v.count === 3) {
        box.innerHTML = `<svg id="mainSvg" viewBox="0 0 420 310" width="100%" style="max-width:460px;">
            <rect x="8" y="8" width="404" height="294" rx="16" fill="#0b1120" stroke="#1e293b" stroke-width="2"/>
            <text x="22" y="30" fill="#94a3b8" font-size="12" font-weight="bold">${t('outsideU')}: ${v.outside3.join(', ') || '∅'}</text>
            <circle cx="170" cy="128" r="68" fill="rgba(16,185,129,0.30)" stroke="#10b981" stroke-width="2"/>
            <circle cx="250" cy="128" r="68" fill="rgba(6,182,212,0.30)" stroke="#06b6d4" stroke-width="2"/>
            <circle cx="210" cy="198" r="68" fill="rgba(245,158,11,0.30)" stroke="#f59e0b" stroke-width="2"/>
            <text x="112" y="78" fill="#34d399" font-size="15" font-weight="bold">${v.nA}</text>
            <text x="302" y="78" fill="#22d3ee" font-size="15" font-weight="bold">${v.nB}</text>
            <text x="210" y="284" fill="#fbbf24" font-size="15" font-weight="bold" text-anchor="middle">${v.nC}</text>
            <text x="140" y="118" fill="#fff" font-size="12" text-anchor="middle">${v.onlyA.join(',')}</text>
            <text x="280" y="118" fill="#fff" font-size="12" text-anchor="middle">${v.onlyB.join(',')}</text>
            <text x="210" y="232" fill="#fff" font-size="12" text-anchor="middle">${v.onlyC.join(',')}</text>
            <text x="210" y="110" fill="#fde047" font-size="11.5" text-anchor="middle">${v.AB.join(',')}</text>
            <text x="172" y="174" fill="#fde047" font-size="11.5" text-anchor="middle">${v.AC.join(',')}</text>
            <text x="248" y="174" fill="#fde047" font-size="11.5" text-anchor="middle">${v.BC.join(',')}</text>
            <text x="210" y="153" fill="#fb7185" font-size="12.5" font-weight="bold" text-anchor="middle">${v.ABC.join(',')}</text>
        </svg>`;
        return;
    }

    const sets = v.allSets || [];
    const palette = ['#10b981', '#06b6d4', '#f59e0b', '#ec4899', '#8b5cf6', '#84cc16', '#f97316', '#3b82f6', '#14b8a6', '#eab308'];
    const cx = 230, cy = 205, radius = 132, h = 410;

    let svg = `<svg id="mainSvg" viewBox="0 0 460 ${h}" width="100%" style="max-width:480px;">
        <rect x="6" y="6" width="448" height="${h-12}" rx="16" fill="#0b1120" stroke="#1e293b" stroke-width="2"/>
        <text x="18" y="28" fill="#94a3b8" font-size="11.5" font-weight="bold">U (${t('outsideU')}: ${v.outside.join(', ') || '∅'})</text>
        <text x="442" y="28" fill="#34d399" font-size="11" text-anchor="end">${t('totalSets', { n: sets.length })}</text>`;

    sets.forEach((s, i) => {
        const angle = (2 * Math.PI * i) / sets.length - Math.PI / 2;
        const x = cx + radius * Math.cos(angle);
        const y = cy + radius * Math.sin(angle);
        const col = palette[i % palette.length];
        const labelText = s.all.length ? s.all.join(',') : '∅';
        const shortLabel = labelText.length > 11 ? labelText.slice(0, 10) + '…' : labelText;

        svg += `
            <line x1="${cx}" y1="${cy}" x2="${x}" y2="${y}" stroke="${col}" stroke-width="1.5" stroke-dasharray="3,3" opacity="0.7"/>
            <circle cx="${x}" cy="${y}" r="36" fill="${col}33" stroke="${col}" stroke-width="2.2"/>
            <text x="${x}" y="${y - 10}" fill="${col}" font-size="13" font-weight="bold" text-anchor="middle">${s.name}</text>
            <text x="${x}" y="${y + 6}" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">{${shortLabel}}</text>
            ${s.shared.length ? `<text x="${x}" y="${y + 20}" fill="#fde047" font-size="9.5" text-anchor="middle">∩: ${s.shared.join(',')}</text>` : ''}
        `;
    });

    const centerInter = v.allInter.length ? v.allInter.join(',') : '∅';
    svg += `
        <circle cx="${cx}" cy="${cy}" r="34" fill="#1e293b" stroke="#fbbf24" stroke-width="2.5"/>
        <text x="${cx}" y="${cy - 6}" fill="#fbbf24" font-size="10.5" font-weight="bold" text-anchor="middle">${t('commonInter')}</text>
        <text x="${cx}" y="${cy + 10}" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="middle">${centerInter}</text>
    </svg>`;

    box.innerHTML = svg;
}

function drawKmapSVG(kmap, box) {
    const n = kmap.n;
    if (n > 4) {
        box.innerHTML = `<div style="color:var(--muted); font-size:13px; text-align:center;">${t('kmap56')}</div>`;
        return;
    }
    const minSet = new Set(kmap.minterms);
    const palette = ['#10b981', '#06b6d4', '#f59e0b', '#f43f5e', '#a855f7'];
    let rCodes = ['0', '1'], cCodes = ['0', '1'], rLbl = 'A', cLbl = 'B';
    if (n === 3) { rCodes = ['0', '1']; cCodes = ['00', '01', '11', '10']; rLbl = 'A'; cLbl = 'BC'; }
    if (n === 4) { rCodes = ['00', '01', '11', '10']; cCodes = ['00', '01', '11', '10']; rLbl = 'AB'; cLbl = 'CD'; }

    const cellW = 68, cellH = 54, startX = 75, startY = 55;
    const w = startX + cCodes.length * cellW + 25;
    const h = startY + rCodes.length * cellH + 35;

    let svg = `<svg id="mainSvg" viewBox="0 0 ${w} ${h}" width="100%" style="max-width:440px;">
        <rect x="4" y="4" width="${w-8}" height="${h-8}" rx="14" fill="#0b1120" stroke="#1e293b"/>
        <text x="38" y="38" fill="#34d399" font-size="13" font-weight="bold" text-anchor="middle">${rLbl} \\ ${cLbl}</text>`;

    cCodes.forEach((c, ci) => {
        svg += `<text x="${startX + ci*cellW + cellW/2}" y="38" fill="#cbd5e1" font-size="13" font-weight="bold" text-anchor="middle">${c}</text>`;
    });

    rCodes.forEach((r, ri) => {
        svg += `<text x="42" y="${startY + ri*cellH + cellH/2 + 5}" fill="#cbd5e1" font-size="13" font-weight="bold" text-anchor="middle">${r}</text>`;
        cCodes.forEach((c, ci) => {
            const idx = parseInt(r + c, 2);
            const val = minSet.has(idx) ? 1 : 0;
            const grpIdx = kmap.groups.findIndex(g => g.cells.includes(idx));
            const strokeCol = (val === 1 && grpIdx !== -1) ? palette[grpIdx % palette.length] : '#1e293b';
            const fillCol = (val === 1 && grpIdx !== -1) ? strokeCol + '33' : '#111827';
            const x = startX + ci * cellW, y = startY + ri * cellH;
            svg += `
                <rect x="${x+2}" y="${y+2}" width="${cellW-4}" height="${cellH-4}" rx="8" fill="${fillCol}" stroke="${strokeCol}" stroke-width="${val?2.5:1}"/>
                <text x="${x + cellW/2}" y="${y + cellH/2 + 6}" fill="${val?'#ffffff':'#64748b'}" font-size="18" font-weight="bold" text-anchor="middle">${val}</text>
                <text x="${x + cellW - 8}" y="${y + cellH - 6}" fill="#94a3b8" font-size="9" text-anchor="end">m${idx}</text>
            `;
        });
    });
    svg += `</svg>`;

    const legend = kmap.groups.map((g, i) => `
        <div style="font-size:12px; margin-top:6px; padding:6px 10px; border-radius:8px; border-left:4px solid ${palette[i%palette.length]}; background:#111827; color:#f1f5f9;">
            ${t('groupLbl')} #${i+1}: { m${g.cells.join(', m')} } → <b>${g.term}</b>
        </div>
    `).join('');

    box.innerHTML = svg + `<div style="width:100%; margin-top:8px;">${legend}</div>`;
}

function drawLogicGateSVG(kmap, box) {
    const terms = kmap.groups.length ? kmap.groups.map(g => g.term) : [kmap.simplified];
    const h = Math.max(180, terms.length * 55 + 60);
    let svg = `<svg id="mainSvg" viewBox="0 0 420 ${h}" width="100%">
        <rect x="4" y="4" width="412" height="${h-8}" rx="14" fill="#0b1120" stroke="#1e293b"/>`;
    terms.forEach((t, i) => {
        const y = 45 + i * 50;
        svg += `
            <text x="20" y="${y+4}" fill="#34d399" font-size="12" font-weight="bold">${t}</text>
            <line x1="95" y1="${y}" x2="150" y2="${y}" stroke="#64748b" stroke-width="2"/>
            <rect x="150" y="${y-15}" width="55" height="30" rx="6" fill="#111827" stroke="#06b6d4" stroke-width="2"/>
            <text x="177" y="${y+4}" fill="#fff" font-size="11" text-anchor="middle">AND</text>
            <line x1="205" y1="${y}" x2="280" y2="${h/2}" stroke="#10b981" stroke-width="2"/>
        `;
    });
    svg += `
        <rect x="280" y="${h/2 - 22}" width="60" height="44" rx="10" fill="#111827" stroke="#10b981" stroke-width="2.5"/>
        <text x="310" y="${h/2 + 4}" fill="#34d399" font-size="12" font-weight="bold" text-anchor="middle">OR</text>
        <line x1="340" y1="${h/2}" x2="385" y2="${h/2}" stroke="#fbbf24" stroke-width="2.5"/>
        <text x="392" y="${h/2 + 4}" fill="#fbbf24" font-size="14" font-weight="bold">F</text>
    </svg>`;
    box.innerHTML = svg;
}

function drawGraphSVG(nodes, edges, directed, shortestPath, mstEdges, box, preferMST=false) {
    if (!nodes.length) { box.innerHTML = t('noNodes'); return; }
    const cx = 210, cy = 180, r = 125;
    const pos = {};
    nodes.forEach((n, i) => {
        const angle = (2 * Math.PI * i) / nodes.length - Math.PI / 2;
        pos[n] = { x: cx + r * Math.cos(angle), y: cy + r * Math.sin(angle) };
    });

    const spSet = new Set();
    for (let i = 0; i < shortestPath.length - 1; i++) {
        spSet.add(`${shortestPath[i]}->${shortestPath[i+1]}`);
        if (!directed) spSet.add(`${shortestPath[i+1]}->${shortestPath[i]}`);
    }
    const mstSet = new Set();
    mstEdges.forEach(([u, v]) => { mstSet.add(`${u}->${v}`); mstSet.add(`${v}->${u}`); });

    let svg = `<svg id="mainSvg" viewBox="0 0 420 360" width="100%" style="max-width:440px;">
        <defs>
            <marker id="arrow" markerWidth="10" markerHeight="10" refX="24" refY="3" orient="auto">
                <path d="M0,0 L0,6 L9,3 z" fill="#94a3b8"/>
            </marker>
            <marker id="arrowGreen" markerWidth="10" markerHeight="10" refX="24" refY="3" orient="auto">
                <path d="M0,0 L0,6 L9,3 z" fill="#10b981"/>
            </marker>
        </defs>
        <rect x="4" y="4" width="412" height="352" rx="16" fill="#0b1120" stroke="#1e293b"/>`;

    edges.forEach(e => {
        const p1 = pos[e.from], p2 = pos[e.to];
        if (!p1 || !p2) return;
        const key = `${e.from}->${e.to}`;
        const isSP = spSet.has(key);
        const isMST = mstSet.has(key);
        let col = '#475569', width = 2;
        if (preferMST && isMST) { col = '#f59e0b'; width = 4; }
        else if (isSP) { col = '#10b981'; width = 4; }
        else if (isMST) { col = '#f59e0b'; width = 3; }

        if (e.from === e.to) {
            svg += `<circle cx="${p1.x}" cy="${p1.y - 26}" r="16" fill="none" stroke="${col}" stroke-width="2"/>`;
        } else {
            svg += `<line x1="${p1.x}" y1="${p1.y}" x2="${p2.x}" y2="${p2.y}" stroke="${col}" stroke-width="${width}" ${directed ? `marker-end="url(#${isSP?'arrowGreen':'arrow'})"` : ''}/>`;
            if (e.weight !== '') {
                const mx = (p1.x + p2.x) / 2, my = (p1.y + p2.y) / 2;
                svg += `<rect x="${mx-11}" y="${my-10}" width="22" height="18" rx="5" fill="#060913" stroke="#1e293b"/>
                        <text x="${mx}" y="${my+3}" fill="#fde047" font-size="11" font-weight="bold" text-anchor="middle">${e.weight}</text>`;
            }
        }
    });

    nodes.forEach(n => {
        const p = pos[n];
        const inSP = shortestPath.includes(n);
        svg += `
            <circle cx="${p.x}" cy="${p.y}" r="20" fill="${inSP ? '#10b981' : '#0284c7'}" stroke="#ffffff" stroke-width="2.5"/>
            <text x="${p.x}" y="${p.y + 5}" fill="#ffffff" font-size="14" font-weight="bold" text-anchor="middle">${n}</text>
        `;
    });

    svg += `</svg>`;
    box.innerHTML = svg;
}

function drawPascalSVG(pascal, targetN, targetK, box) {
    const h = pascal.length * 36 + 40;
    let svg = `<svg id="mainSvg" viewBox="0 0 440 ${h}" width="100%">
        <rect x="4" y="4" width="432" height="${h-8}" rx="14" fill="#0b1120" stroke="#1e293b"/>`;
    pascal.forEach((row, r) => {
        const y = 32 + r * 35;
        const startX = 220 - (row.length * 38) / 2;
        row.forEach((val, c) => {
            const x = startX + c * 38;
            const active = (r === Number(targetN) && c === Number(targetK));
            svg += `
                <rect x="${x}" y="${y-16}" width="34" height="26" rx="6" fill="${active ? '#10b981' : '#111827'}" stroke="${active ? '#a7f3d0' : '#1e293b'}" stroke-width="${active?2:1}"/>
                <text x="${x+17}" y="${y+2}" fill="${active ? '#042f2e' : '#cbd5e1'}" font-size="11" font-weight="bold" text-anchor="middle">${val}</text>
            `;
        });
    });
    svg += `</svg>`;
    box.innerHTML = svg;
}

function drawTreeSVG(items, box) {
    if (!items.length) { box.innerHTML = t('enterN'); return; }
    let svg = `<svg id="mainSvg" viewBox="0 0 420 260" width="100%">
        <rect x="4" y="4" width="412" height="252" rx="14" fill="#0b1120" stroke="#1e293b"/>
        <circle cx="210" cy="35" r="14" fill="#06b6d4"/><text x="210" y="39" fill="#fff" font-size="11" text-anchor="middle">Start</text>`;
    const step = 360 / items.length;
    items.forEach((it, i) => {
        const x = 30 + step * i + step / 2;
        svg += `
            <line x1="210" y1="49" x2="${x}" y2="110" stroke="#475569" stroke-width="2"/>
            <circle cx="${x}" cy="122" r="16" fill="#10b981"/><text x="${x}" y="126" fill="#fff" font-size="12" font-weight="bold" text-anchor="middle">${it}</text>
        `;
        items.filter(x2 => x2 !== it).forEach((it2, j) => {
            const x2 = x + (j === 0 ? -28 : 28);
            svg += `
                <line x1="${x}" y1="138" x2="${x2}" y2="195" stroke="#334155" stroke-width="1.5"/>
                <circle cx="${x2}" cy="208" r="14" fill="#f59e0b"/><text x="${x2}" y="212" fill="#042f2e" font-size="11" font-weight="bold" text-anchor="middle">${it}${it2}</text>
            `;
        });
    });
    svg += `</svg>`;
    box.innerHTML = svg;
}

function downloadPNG() {
    const svg = document.getElementById('mainSvg');
    if (!svg) return;
    const svgData = new XMLSerializer().serializeToString(svg);
    const canvas = document.createElement('canvas');
    const viewBox = svg.getAttribute('viewBox').split(' ');
    canvas.width = Number(viewBox[2]) * 2;
    canvas.height = Number(viewBox[3]) * 2;
    const ctx = canvas.getContext('2d');
    const img = new Image();
    img.onload = function() {
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        const a = document.createElement('a');
        a.download = `MathCore_Topic_${activeMavzu}_${currentLang}.png`;
        a.href = canvas.toDataURL('image/png');
        a.click();
    };
    img.src = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svgData)));
}

setLang(currentLang);
</script>
</body>
</html>
"""

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
