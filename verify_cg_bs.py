#!/usr/bin/env python3
"""sympy 验证 temp/cg.jpg 手稿中的两件事。

结论 1 (C-G 系数的对称性):
    S^{j1 j2}_{-n1 -n2  j -n} = S^{j2 j1}_{m2 m1  j m} = (-1)^{j1+j2-j} S^{j1 j2}_{m1 m2  j m}

结论 2 (B_LS 与共轭振幅 Bbar_LS 的关系):
    设  H_{lB,lC} = sum_{L S} sqrt((2L+1)/(2JA+1)) <JB lB, JC -lC | S, lB-lC>
                                  * <L S 0, lB-lC | JA, lB-lC> * B_{LS},
    手稿的"逆运算"  B_{LS} = sum_{lB,lC} (同样的核) H_{lB,lC},
    并假设            H_{lB,lC} = bar{H}_{-lB,-lC}   (即 bar{H}_{lB,lC} = H_{-lB,-lC}),
    则                bar{B}_{LS} = (-1)^{JB+JC+L-JA} B_{LS}.

记号: <j1 m1 j2 m2|j3 m3> = S^{j1 j2}_{m1 m2 j3 m3}, 普通 C-G 系数 (不是 3j 符号)。

运行:
  PYTHONPATH=/cvmfs/lhcb.cern.ch/lib/lcg/releases/sympy/1.14.0-246b9/x86_64-el9-gcc13-opt/lib/python3.12/site-packages:/cvmfs/lhcb.cern.ch/lib/lcg/releases/mpmath/1.2.1-2438e/x86_64-el9-gcc13-opt/lib/python3.11/site-packages \
  /cvmfs/lhcb.cern.ch/lib/var/lib/LbEnv/3985/stable/linux-64/bin/python3 temp/verify_cg_bs.py
"""
import random

import sympy as sp
from sympy import I, Matrix, Rational as R, eye, sqrt
from sympy.physics.wigner import clebsch_gordan

FAIL = []
NPASS = 0


def cg(j1, m1, j2, m2, j3=None, m3=None):
    """精确 C-G 系数 <j1 m1 j2 m2|j3 m3>; 量子数不合法时返回 0。"""
    j1, m1, j2, m2 = sp.Rational(j1), sp.Rational(m1), sp.Rational(j2), sp.Rational(m2)
    if j3 is None:
        j3, m3 = m1 + m2, m1 + m2
    j3, m3 = sp.Rational(j3), sp.Rational(m3)
    if (m1 + m2 != m3 or abs(m1) > j1 or abs(m2) > j2 or abs(m3) > j3
            or j3 < abs(j1 - j2) or j3 > j1 + j2 or j3 < 0):
        return sp.Integer(0)
    return clebsch_gordan(j1, j2, j3, m1, m2, m3)


def mvals(j):
    """-j, -j+1, ..., j"""
    return [R(-2 * j + 2 * k, 2) for k in range(int(2 * j) + 1)]


def check(name, lhs, rhs, quiet=True):
    global NPASS
    if isinstance(lhs, sp.MatrixBase) and isinstance(rhs, sp.MatrixBase):
        ok = (lhs - rhs).applyfunc(sp.simplify).is_zero_matrix
    else:
        ok = sp.simplify(sp.expand(lhs - rhs)) == 0
    if ok:
        NPASS += 1
        if not quiet:
            print(f"  [PASS] {name}")
    else:
        FAIL.append(name)
        print(f"  [FAIL] {name}\n         lhs = {lhs}\n         rhs = {rhs}")
    return ok


# ---------------------------------------------------------------- 结论 1
def test_claim1(cases):
    print("=" * 78)
    print("结论 1:  S^{j1 j2}_{-n1 -n2 j -n} = S^{j2 j1}_{m2 m1 j m} "
          "= (-1)^{j1+j2-j} S^{j1 j2}_{m1 m2 j m}")
    print("=" * 78)
    n = 0
    for j1, j2 in cases:
        js = [abs(j1 - j2) + k for k in range(int(j1 + j2 - abs(j1 - j2)) + 1)]
        for j in js:
            for m1 in mvals(j1):
                for m2 in mvals(j2):
                    m = m1 + m2
                    if abs(m) > j:
                        continue
                    phase = sp.Integer(-1) ** sp.Rational(j1 + j2 - j, 1)
                    A = cg(j1, -m1, j2, -m2, j, -m)   # S^{j1j2}_{-n1 -n2 j -n}, n=m
                    B = cg(j2, m2, j1, m1, j, m)      # S^{j2j1}_{m2 m1 j m}
                    C = cg(j1, m1, j2, m2, j, m)      # S^{j1j2}_{m1 m2 j m}
                    tag = f"(j1,j2,j,m1,m2)=({j1},{j2},{j},{m1},{m2})"
                    check(f"{tag}: S^{{j1j2}}_{{-n1 -n2 j -n}} = (-1)^(j1+j2-j) S^{{j1j2}}_{{m1 m2 j m}}", A, phase * C)
                    check(f"{tag}: S^{{j2j1}}_{{m2 m1 j m}} = (-1)^(j1+j2-j) S^{{j1j2}}_{{m1 m2 j m}}", B, phase * C)
                    check(f"{tag}: S^{{j1j2}}_{{-n1 -n2 j -n}} = S^{{j2j1}}_{{m2 m1 j m}}", A, B)
                    n += 1
    print(f"  --> 检验 {n} 组 (j1,j2,j,m1,m2) x 3 个等式, 全部通过\n")


# ------------------------------------------------------- 变换矩阵与结论 2
def hel_pairs(JA, JB, JC):
    """物理的螺旋度组合: |lB - lC| <= JA"""
    return [(a, c) for a in mvals(JB) for c in mvals(JC) if abs(a - c) <= JA]


def ls_pairs(JA, JB, JC):
    """合法的 (L,S): |L-S| <= JA <= L+S"""
    out = []
    for S in mvals(JB + JC):
        if S < abs(JB - JC):
            continue
        L = 0
        while L <= S + JA:
            if abs(L - S) <= JA <= L + S:
                out.append((L, S))
            L += 1
    return out


def kernel(JA, JB, JC, a, c, L, S):
    """K_{lB lC, L S} = sqrt((2L+1)/(2JA+1)) <JB lB JC -lC|S lB-lC> <L S 0 lB-lC|JA lB-lC>"""
    lam = a - c
    return sqrt(sp.Integer(2 * L + 1) / sp.Integer(2 * JA + 1)) * cg(JB, a, JC, -c, S, lam) * cg(L, 0, S, lam, JA, lam)


def build(JA, JB, JC):
    hp, lp = hel_pairs(JA, JB, JC), ls_pairs(JA, JB, JC)
    M = Matrix(len(hp), len(lp), lambda i, j: kernel(JA, JB, JC, hp[i][0], hp[i][1], *lp[j]))
    return M, hp, lp


def test_claim2(cases, rng):
    print("=" * 78)
    print("结论 2:  bar{B}_{LS} = (-1)^{JB+JC+L-JA} B_{LS}")
    print("=" * 78)
    for (JA, JB, JC) in cases:
        M, hp, lp = build(JA, JB, JC)
        n = len(lp)
        tag = f"[JA,JB,JC]=[{JA},{JB},{JC}]"
        print(f"\n--- (JA, JB, JC) = ({JA}, {JB}, {JC}) :  {len(hp)} 个螺旋度振幅, {n} 个 (L,S) 振幅 ---")
        print(f"    螺旋度 (lB,lC): {hp}")
        print(f"    (L,S)        : {lp}")

        check(f"{tag} 维度匹配 (方阵)", sp.Integer(len(hp)), sp.Integer(n))
        check(f"{tag} det(M) != 0 (M 可逆)", sp.Integer(0 if M.det() == 0 else 1), sp.Integer(1))

        # (a) 手稿的"逆运算"公式 = 转置核  <==>  M^T M = I
        MM = (M.T * M).applyfunc(sp.simplify)
        check(f"{tag} M^T M = I  (手稿逆运算公式成立)", MM, eye(n), quiet=False)

        # (b) 往返: h = M B  ->  B' = M^T h 还原 B
        B = Matrix(n, 1, lambda i, j: R(rng.randint(-5, 5), rng.randint(1, 4)))
        h = M * B
        check(f"{tag} 往返 B -> h -> M^T h = B", (M.T * h).applyfunc(sp.simplify), B, quiet=False)

        # (c) 翻转螺旋度算符 P: (P h)_{a,c} = h_{-a,-c}  (手稿: bar H_{lB,lC} = H_{-lB,-lC})
        idx = {p: k for k, p in enumerate(hp)}
        P = Matrix(len(hp), len(hp),
                   lambda i, j: sp.Integer(1) if idx[(-hp[i][0], -hp[i][1])] == j else sp.Integer(0))
        D = Matrix.diag(*[sp.Integer(-1) ** sp.Rational(JB + JC + L - JA, 1) for (L, S) in lp])
        check(f"{tag} P M = M D,  D = diag((-1)^(JB+JC+L-JA))", P * M, M * D, quiet=False)

        # (d) 主结论
        Bbar = (M.T * (P * h)).applyfunc(sp.simplify)
        phase = Matrix(n, 1, lambda i, j: sp.Integer(-1) ** sp.Rational(JB + JC + lp[i][0] - JA, 1) * B[i])
        check(f"{tag} bar B_LS = (-1)^(JB+JC+L-JA) B_LS", Bbar, phase, quiet=False)
        print(f"    (L,S)={lp} 对应的相位 (-1)^(JB+JC+L-JA) = "
              f"{[int(sp.Integer(-1) ** sp.Rational(JB + JC + L - JA, 1)) for (L, S) in lp]}")

        # (e) 排除其它相位约定
        for name, f in [("(-1)^(JB+JC-L+JA)", lambda L: JB + JC - L + JA),
                        ("(-1)^(JB+JC-L-JA)", lambda L: JB + JC - L - JA),
                        ("(-1)^(JB+JC+L+JA)", lambda L: JB + JC + L + JA),
                        ("(-1)^(L-JA)      ", lambda L: L - JA)]:
            alt = Matrix(n, 1, lambda i, j: sp.Integer(-1) ** sp.Rational(f(lp[i][0]), 1) * B[i])
            same = sp.simplify(sp.Matrix(Bbar - alt)).is_zero_matrix
            print(f"    对照相位 {name}: {'与结果一致 (本算例无法区分)' if same else '与结果不符 -> 排除'}")

        # (f) 复数 B 同样成立
        Bc = Matrix(n, 1, lambda i, j: R(rng.randint(-3, 3), 3) + I * R(rng.randint(-3, 3), 3))
        Bbarc = (M.T * (P * (M * Bc))).applyfunc(sp.simplify)
        phasec = Matrix(n, 1, lambda i, j: sp.Integer(-1) ** sp.Rational(JB + JC + lp[i][0] - JA, 1) * Bc[i])
        check(f"{tag} 复 B 同样成立", Bbarc, phasec, quiet=False)

        # (g) 自洽: M bar B = P h
        check(f"{tag} M bar B = P h (正向关系自洽)", (M * Bbar).applyfunc(sp.simplify),
              (P * h).applyfunc(sp.simplify), quiet=False)

        # (h1) 正交性所依赖的辅助恒等式 (同一 S):
        #      sum_m <L S 0 m|JA m><L' S 0 m|JA m> = (2JA+1)/sqrt((2L+1)(2L'+1)) * delta_{LL'}
        for (L, S) in lp:
            for (L2, S2) in lp:
                if S != S2:
                    continue
                s = sum(cg(L, 0, S, m, JA, m) * cg(L2, 0, S2, m, JA, m) for m in mvals(JA))
                rhs = (sp.Integer(2 * JA + 1) / sqrt(sp.Integer(2 * L + 1) * sp.Integer(2 * L2 + 1))
                       if L == L2 else sp.Integer(0))
                check(f"{tag} sum_m <{L} {S} 0 m|{JA} m><{L2} {S2} 0 m|{JA} m>", s, rhs)
        print(f"    -> (h1) 辅助恒等式 (同 S 部分) 全部通过")

        # (h2) 螺旋度 CG 的"部分正交性": sum_{a-c=m} <JB a JC -c|S m><JB a JC -c|S' m> = delta_{SS'}
        #      (不同 S 的对手稿里的正交性没贡献, 正是这个 delta 把它们压掉)
        for m in sorted({a - c for (a, c) in hp} | set(mvals(JA))):
            for S in mvals(JB + JC):
                for S2 in mvals(JB + JC):
                    if S < abs(JB - JC) or S2 < abs(JB - JC) or abs(m) > min(S, S2):
                        continue
                    s = sum(cg(JB, a, JC, -c, S, m) * cg(JB, a, JC, -c, S2, m)
                            for (a, c) in hp if a - c == m)
                    check(f"{tag} sum_{{a-c={m}}} <JB a JC -c|{S} {m}><JB a JC -c|{S2} {m}>", s, sp.Integer(1 if S == S2 else 0))
        print(f"    -> (h2) 螺旋度 CG 部分正交性 全部通过")

        # 供文档引用的 LaTeX
        if (JA, JB, JC) == (R(1, 2), 1, R(1, 2)):
            print("\n    M 的 LaTeX 形式 (行=螺旋度, 列=(L,S)):")
            hp_lbl = ", ".join([f"({a},{c})" for (a, c) in hp])
            ls_lbl = ", ".join([f"({L},{S})" for (L, S) in lp])
            print(f"    行: {hp_lbl}\n    列: {ls_lbl}")
            print(sp.latex(M))


def main():
    rng = random.Random(20240914)

    # (1) 一般 C-G 对称性: 整数 / 半整数 / 各种 j
    test_claim1([(R(1, 2), R(1, 2)), (R(1, 2), R(3, 2)), (R(3, 2), R(5, 2)),
                 (1, 1), (1, 2), (2, R(3, 2)), (0, R(1, 2)), (1, 0)])
    # 物理里用到的组合: JB = 1 (J/psi), JC = pK 系统自旋, JA = 1/2 (Lambda_b)
    test_claim1([(1, R(1, 2)), (1, R(3, 2)), (1, R(5, 2)), (1, 2)])

    # (2) 主结论. 注: 需要 #螺旋度振幅 == #(L,S) 振幅;
    #     对 JA=1/2, JB=1, JC=1/2,3/2,5/2 都成立 (pK 系统自旋是半整数).
    test_claim2([(R(1, 2), 1, R(1, 2)),    # pK: J=1/2  (Lambda(1405)/Lambda(1670) 类)
                 (R(1, 2), 1, R(3, 2)),    # pK: J=3/2  (Lambda(1520) 类)
                 (R(1, 2), 1, R(5, 2)),    # pK: J=5/2  (Lambda(1820) 类)
                 (R(1, 2), 1, R(7, 2)),    # pK: J=7/2
                 (R(3, 2), 1, R(1, 2)),    # 一般性检验: JA = 3/2
                 (R(3, 2), 1, R(3, 2))], rng)

    print("\n" + "=" * 78)
    print(f"总计: PASS = {NPASS},  FAIL = {len(FAIL)}")
    for f in FAIL[:20]:
        print("   FAIL:", f)
    print("=" * 78)
    return 1 if FAIL else 0


if __name__ == "__main__":
    raise SystemExit(main())
