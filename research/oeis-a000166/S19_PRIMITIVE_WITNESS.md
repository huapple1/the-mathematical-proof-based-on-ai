# 19 分支：\(Y^\ell-1\) 本原素因子见证路线

日期：2026-12-14。记号沿用 [SELF_MODULUS_ATTEMPT.md](SELF_MODULUS_ATTEMPT.md)
与 [S19_FINITE_STATE.md](S19_FINITE_STATE.md)。脚本 `scripts/s19_primitive_witness.py`，
数据 `data/s19_primitive_witness.json`。

## 0. 结论摘要

这条路线给出了一个**不被 \(G^\ell\) 抵消**的见证来源，但还没有闭合：

- **PAPER**：残余候选可写成 \(9Y^\ell=11(n-1)\)。取 \(Y^\ell-1\) 的本原素因子 \(q\)，
  则 \(q\nmid Y\)、\(q\nmid G\)，且 \(n\equiv20\cdot11^{-1}\pmod q\)。
  若此时 \(D_n\bmod q\) 是 ℓ 次非剩余，就排除该候选。
- **COMP**：对 \(q<10^5\) 分类了所有 \(q\equiv1\pmod\ell\)。大多数 \(q\) 满足非剩余条件，
  但失败集合非空，ℓ=7 时 1593 个候选中 219 个失败（13.75%），ℓ=13 时 798 个中 60 个失败。
- **PAPER（第一关完成）**：按奇偶分别取 \(c=11,22\)，可把见证条件写成固定整数
  \(D_a\) 的 ℓ 次幂剩余符号，即 Kummer 扩张 \(K(D_a^{1/\ell})/K\) 的 Frobenius 字符；
  详见 §6。
- **DEAD（第二关强形式）**：对任意残余 \(Y\)，\((Y/c)^\ell-1\) 的本原素因子中至少有一个
  不在失败 Frobenius 类——此命题已被显式反例否证（ℓ=7，Y=44，q=127），见 §7。
  原始问题不受影响；纯 2/3/11 形状仍可由 [S19_FINITE_STATE.md](S19_FINITE_STATE.md) 的见证集排除。

## 1. 残余形状与 \(Y\)

19 分支、\(D_n=b^\ell\)、且已通过 V2/V11/W3 后：
\[
n-1=2^{\ell A}\cdot3^2\cdot11^{\ell t-1}\cdot G^\ell,\qquad t\ge1,
\]
其中 \(G\) 是好素数乘积。令
\[
Y=2^A\cdot11^t\cdot G.
\]
则
\[
n-1=\frac{9Y^\ell}{11},\qquad 9Y^\ell=11(n-1). \tag{1}
\]
注意 \(Y\) 含全部 \(G\) 的素因子以及 2 的 \(\ell\) 次根部分。只要控制 \(q\nmid Y\)，
就自动有 \(q\nmid G\)。

## 2. 本原素因子为什么不会被 \(G\) 抵消

设 \(q\) 是 \(Y^\ell-1\) 的本原素因子，即
\[
\operatorname{ord}_q(Y)=\ell.
\]
则：

1. \(q\equiv1\pmod\ell\)（且 \(q\ne\ell\)，因为 \(\operatorname{ord}_\ell(Y)\mid\ell-1\)）；
2. \(q\nmid Y\)，所以 \(q\nmid G\)；
3. \(q\ne2,3\)，且 \(\ell\ge7\) 时 \(q\ne11\)（否则 \(11\equiv1\pmod\ell\) 迫使 \(\ell\mid10\)）；
4. 由 Zsigmondy 定理，\(Y>1\) 且 \(\ell\) 为奇素数时，\(Y^\ell-1\) 总有本原素因子。

因此 \(q\) 不能像普通辅助素数那样被“把 \(q\) 加进 \(G\)”抵消。

## 3. 见证判据

由 \(Y^\ell\equiv1\pmod q\) 和 (1)：
\[
11(n-1)\equiv9\pmod q,
\qquad
n\equiv1+9\cdot11^{-1}=20\cdot11^{-1}\pmod q. \tag{2}
\]
因为 \(D_{n+2q}\equiv D_n\pmod q\)，\(D_n\bmod q\) 只由 \(n\bmod2q\) 决定。
式 (2) 给出两个可能的提升：

- \(A=0\)：\(n\) 偶，取 \(r_{\rm even}\equiv20/11\pmod q\) 中的偶数代表；
- \(A\ge1\)：\(n\) 奇，取奇数代表 \(r_{\rm odd}=r_{\rm even}+q\)。

若
\[
D_{r_{\rm even}}\not\equiv0,\quad D_{r_{\rm odd}}\not\equiv0\pmod q,
\]
且两者都满足
\[
D_r^{(q-1)/\ell}\not\equiv1\pmod q, \tag{3}
\]
则无论 \(A\) 取何值，\(q\) 都给出 ℓ 次非剩余见证，排除 \(D_n=b^\ell\)。

失败素数集合记为
\[
B_\ell=\{q\equiv1\pmod\ell:\ q\text{ 不满足 }(3)\}.
\]
若某个残余 \(Y\) 的所有本原素因子都落在 \(B_\ell\)，本路线对该 \(Y\) 失效。

## 4. 为什么不能用有限素数表

对任意有限候选集 \(Q\)，取 \(Y\equiv1\pmod q\) 对所有 \(q\in Q\)，则每个
\(q\in Q\) 都不整除 \(\Phi_\ell(Y)=(Y^\ell-1)/(Y-1)\)（因为 \(\Phi_\ell(1)=\ell\)，
而 \(q\equiv1\pmod\ell\Rightarrow q\ne\ell\)）。Zsigmondy 仍给出本原素因子，
但它在 \(Q\) 之外。因此本路线必须是依赖 \(n\) 的，不能用固定小素数表替代。

## 5. 计算结果

脚本对 \(q<10^5\) 的全部 \(q\equiv1\pmod\ell\) 分类，要求两种奇偶提升都通过 (3)：

| ℓ | 候选 q 数 | 见证 q | 失败 q | 见证比例 |
|---:|---:|---:|---:|---:|
| 7 | 1593 | 1374 | 219 | 0.8625 |
| 11 | 945 | 870 | 75 | 0.9206 |
| 13 | 798 | 738 | 60 | 0.9248 |
| 17 | 603 | 574 | 29 | 0.9519 |
| 19 | 525 | 498 | 27 | 0.9486 |
| 23 | 429 | 400 | 29 | 0.9324 |
| 29 | 345 | 335 | 10 | 0.9710 |
| 31 | 320 | 312 | 8 | 0.9750 |
| 37 | 264 | 259 | 5 | 0.9811 |
| 41 | 242 | 238 | 4 | 0.9835 |
| 43 | 238 | 232 | 6 | 0.9748 |

失败集合非空，尤其小 ℓ 不可忽略。这排除了“任意本原素因子都可用”的简单版本。

## 6. 第一关已完成：固定整数的 Frobenius 字符

上一版用 \(q\mid Y^\ell-1\)，得到 \(n\equiv20/11\pmod q\)，见证条件依赖 \(q\) 的奇偶提升，
不是固定整数的字符。现在按 \(A\) 的奇偶拆开，改用固定的 \(\ell\) 次幂：

| 分支 | \(c\) | 本原素因子来源 | 固定余数 \(a\) |
|---|---:|---|---|
| \(A=0\)，\(n\) 偶 | 11 | \((Y/11)^\ell-1\) | \(a_e=9\cdot11^{\ell-1}+1\)（偶） |
| \(A\ge1\)，\(n\) 奇 | 22 | \((Y/22)^\ell-1\) | \(a_o=9\cdot2^\ell11^{\ell-1}+1\)（奇） |

在各自分支内 \(Y/c\) 是整数。若 \(Y>c\)，Zsigmondy 给出 \(q\) 使
\(\operatorname{ord}_q(Y/c)=\ell\)，故 \(q\equiv1\pmod\ell\)、\(q\nmid Y\)、\(q\nmid G\)，且
\[
Y^\ell\equiv c^\ell\pmod q
\Longrightarrow n=\frac{9Y^\ell}{11}+1\equiv\frac{9c^\ell}{11}+1=a\pmod q.
\]
奇偶与 \(a\) 匹配，所以
\[
D_n\bmod q=D_a\bmod q.
\]

因此见证条件变成**固定整数** \(D_a\) 的 ℓ 次幂剩余符号：
\[
\chi_e(q)=\left(\frac{D_{a_e}}{q}\right)_\ell,\qquad
\chi_o(q)=\left(\frac{D_{a_o}}{q}\right)_\ell.
\]
对 \(q\equiv1\pmod\ell\)、\(q\nmid\ell D_a\)，\(\chi(q)=1\) 当且仅当 \(q\) 在
\[
K=\mathbb Q(\zeta_\ell),\qquad L=K(D_a^{1/\ell})
\]
中完全分裂（若 \(D_a\) 在 \(K^\times/(K^\times)^\ell\) 中非平凡）。所以 \(\chi\) 是
\(L/K\) 的 Frobenius 字符。**第一关完成。**

脚本 `scripts/s19_galois_character.py`，数据 `data/s19_galois_character.json`，
\(q<10^5\) 的失败素数计数：

| ℓ | 候选 q | 偶分支失败 | 奇分支失败 | 两分支同时见证 |
|---:|---:|---:|---:|---:|
| 7 | 1593 | 248 | 202 | 1169 |
| 11 | 945 | 76 | 80 | 796 |
| 13 | 798 | 58 | 60 | 688 |
| 43 | 238 | 6 | 5 | 227 |

失败集非空，但现在是明确的 Frobenius 类，不再是无法解释的经验集合。

## 7. 第二关强形式被反例否证（2026-12-14）

**强命题**：在每个奇偶分支内，\((Y/c)^\ell-1\) 的本原素因子中至少有一个
满足 \(\chi(q)\ne1\)。

**反例**：取 \(\ell=7\)、奇分支 \(c=22\)、\(Y/22=2\)，即 \(Y=44\)
（对应 \(A=2,\ t=1,\ G=1\)，故 \(n-1=2^{14}\cdot3^2\cdot11^6\)）。

- \(\Phi_7(2)=2^6+2^5+\cdots+1=127\)；
- \(\operatorname{ord}_{127}(2)=7\)，故 \(q=127\) 是唯一本原素因子，且 \(q\nmid Y\)；
- 奇分支固定余数 \(a_o=9\cdot2^7\cdot11^6+1\)，满足 \(a_o\equiv89\pmod{254}\)；
- \(D_{a_o}\bmod127=103\)，且
  \[
  103^{18}\equiv1\pmod{127}
  \]
  因为 \((127-1)/7=18\)，所以 103 是 7 次幂剩余；
- \(n\bmod254=89\)，故 \(D_n\bmod127=103\)，\(q=127\) 不能见证。

因此“本原素因子必有一个不在完全分裂类”的强形式是**假的**。

这个反例不推翻原题，也不推翻已有的有限状态闭合：该 \(Y\) 属于纯 2/3/11 形状，
[S19_FINITE_STATE.md](S19_FINITE_STATE.md) 的 ℓ=7 见证集已经排除相应 \(n\)。
它只说明本原素因子路线**不能单独闭合** 19 分支。

仍需解决：

1. 本原素因子与辅助素数的联合覆盖已开始，见 [S19_COMBINED_WITNESS.md](S19_COMBINED_WITNESS.md)；
   \(x\le500,\ \ell=7,11,13\) 无确定未覆盖状态，但还不是证明。
2. 大 q 计算：脚本目前用 \(O(q)\) 建表计算 \(D_a\bmod q\)；
3. 边界 \(Y=c\)：此时没有本原素因子，需单独检查有限个显式 \(n\)。

## 8. 与已有负面结果的关系

- [S19_FINITE_STATE.md](S19_FINITE_STATE.md) §4 否证的是固定辅助素数表：好素数 \(q\)
  可被加入 \(G\) 而失效。这里 \(q\mid\Phi_\ell(Y)\Rightarrow q\nmid Y\)，
  所以不触发该抵消。
- [SELF_MODULUS_ATTEMPT.md](SELF_MODULUS_ATTEMPT.md) 的模 \(n\) 条件塌成恒等式；
  本路线改用由 \(Y\) 生成的模 \(q\)，不是同一个构造。

## 9. 复现

```bash
python scripts/s19_primitive_witness.py --self-check
python scripts/s19_primitive_witness.py --qmax 100000 \
  --out data/s19_primitive_witness.json
python scripts/s19_galois_character.py --self-check
python scripts/s19_galois_character.py --qmax 100000 \
  --out data/s19_galois_character.json
```
