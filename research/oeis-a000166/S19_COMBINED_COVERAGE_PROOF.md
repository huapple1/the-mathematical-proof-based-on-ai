# 19 分支：全称联合覆盖的条件证明与当前缺口

日期：2026-12-14。本文回应"证明全称联合覆盖"的要求。

**先说结论：目前不能给出无条件证明。** 可以严格证明的是：在某个明确命名的
"救援引理"成立时，联合覆盖给出全称排除；该引理本身仍是 OPEN。把结论写成已证
会是不诚实的。

## 1. 精确设置

设 \(\ell\ge7\) 为奇素数，19 分支残余候选满足 \(D_n=b^\ell\)。由 V2/V11/W3：
\[
n-1=2^{\ell A}\cdot3^2\cdot11^{\ell t-1}\cdot G^\ell,\qquad t\ge1,
\]
其中 \(G\) 是好素数乘积。按 \(A\) 的奇偶拆两支：

\[
\begin{array}{c|c|c}
\text{分支} & Y & n-1\\
\hline
A=0\ (n\text{ 偶}) & 11x,\ x\text{ 奇} & (a_e-1)x^\ell,\ a_e=9\cdot11^{\ell-1}+1\\
A\ge1\ (n\text{ 奇}) & 22x & (a_o-1)x^\ell,\ a_o=9\cdot2^\ell11^{\ell-1}+1
\end{array}
\]

记两支的 parity 为 \(P\in\{{\rm even},{\rm odd}\}\)，对应 \(a_P\in\{a_e,a_o\}\)。

## 2. 已证的构件

### 引理 1（残余范式，PAPER）

在上述设置下
\[
D_n=(n-1)C_n,\qquad 9Y^\ell=11(n-1),
\]
且
\[
C_n=3^{\ell-2}\cdot11\cdot Z^\ell
\]
（偶分支同理，按 \(c=\ell t-1\) 的赋值计算）。这是
[SELF_MODULUS_ATTEMPT.md](SELF_MODULUS_ATTEMPT.md) §1 的范式；注意它没有给出新模 \(n\) 障碍。

### 引理 2（本原素因子，PAPER）

若 \(x>1\)，由 Zsigmondy 定理，\(x^\ell-1\) 有本原素因子 \(q\)，即
\[
\operatorname{ord}_q(x)=\ell,\quad q\equiv1\pmod\ell,\quad q\nmid x.
\]
因为 \(q\nmid x\)，且 \(q\neq 2,3,11\)，所以 \(q\nmid Y\)，尤其 \(q\nmid G\)。
又 \(Y^\ell=(11\text{ 或 }22)^\ell x^\ell\equiv(11\text{ 或 }22)^\ell\pmod q\)，故
\[
n\equiv a_P\pmod q,\qquad D_n\bmod q=D_{a_P}\bmod q.
\]
 witness 状态是固定整数 \(D_{a_P}\) 的 \(\ell\) 次幂剩余符号；见
[S19_PRIMITIVE_WITNESS.md](S19_PRIMITIVE_WITNESS.md) §6。

### 引理 3（辅助见证的可中和性，PAPER）

设 \(W_\ell\) 是 [S19_FINITE_STATE.md](S19_FINITE_STATE.md) 的有限辅助见证集。
若 \(q\in W_\ell\) 且 \(q\mid Y\)，则 \(q\) 可被并入 \(G\)，由 W3 得 \(q\mid D_n\)，
所以 \(q\) 不能给出 \(\ell\) 次非剩余见证。因此辅助见证可用必须满足 \(q\nmid Y\)。

## 3. 联合覆盖的必要条件

定义：

- \(A_\ell(x,P)=1\)：存在 \(q\in W_\ell\) 使 \(q\nmid Y\) 且 \(D_n\bmod q\) 是 \(\ell\) 次非剩余；
- \(B_\ell(x,P)=1\)：存在 \(x^\ell-1\) 的本原素因子 \(q\)，其 \(D_{a_P}\) 幂剩余符号非平凡。

若 \(A_\ell=1\) 或 \(B_\ell=1\)，则候选被排除。

**救援引理（Rescue，OPEN）**：
\[
\forall x>1,\ \forall P:\quad A_\ell(x,P)=0\Longrightarrow B_\ell(x,P)=1.
\]

边界 \(x=1\) 没有本原素因子，需要单独有限检查（未纳入本轮证明）。

## 4. 条件定理

**定理（条件全称联合覆盖）**：若对每个 \(\ell\ge7\) 与两支 \(P\)，救援引理成立，且
\(x=1\) 的有限边界被直接见证排除，则 19 分支中所有满足残余形状的 \(D_n=b^\ell\) 候选
都不存在。

**证明（PAPER，条件于 Rescue）**：取任一残余候选。若 \(A_\ell(x,P)=1\)，则存在
\(q\in W_\ell\)、\(q\nmid Y\) 且 \(D_n\bmod q\) 为 \(\ell\) 次非剩余；但 \(D_n=b^\ell\)
模任意素数只能是零或 \(\ell\) 次幂剩余，矛盾。

若 \(A_\ell(x,P)=0\)，由 Rescue 得 \(B_\ell(x,P)=1\)。取对应本原素因子 \(q\)。
由引理 2，\(q\nmid Y\) 且 \(D_n\bmod q=D_{a_P}\bmod q\) 是 \(\ell\) 次非剩余，
同样与 \(D_n=b^\ell\) 矛盾。两种情形皆矛盾，故候选不存在。∎

## 5. 为什么这不是已证定理

救援引理仍未证明。已知事实：

- \(W_\ell\) 是有限集，可被 \(Y\) 吸收；
- 本原素因子路线单独有反例：\(\ell=7,\ Y=44,\ q=127\)，见
  [S19_PRIMITIVE_WITNESS.md](S19_PRIMITIVE_WITNESS.md) §7；
- 因此简单的"任意本原因子都可用"是假的；Rescue 比它弱，只在辅助见证全部失效时要求本原见证，
  但仍没有任何定理保证；
- Chebotarev 密度只说明好素数比例高，不能推出具体 \(x^\ell-1\) 的本原因子一定好；
- 计算只支持小范围：见 [S19_COMBINED_WITNESS.md](S19_COMBINED_WITNESS.md)，
  \(\ell=7,11,13,\ x\le500\) 以及 \(\ell=7,\ x\le2000\) 均无确定未覆盖状态；
- 救援引理的 Kummer/理想形式、乘积符号证明路线与真正缺口见
  [S19_RESCUE_LEMMA.md](S19_RESCUE_LEMMA.md)。

所以 Rescue 是真正的开放命题。若继续推进，必须证明它或找到反例。

## 6. 复现

```bash
python scripts/s19_combined_witness.py --self-check
python scripts/s19_combined_witness.py --ells 7,11,13 --xmax 500 \
  --out data/s19_combined_witness.json
python scripts/s19_combined_witness.py --ells 7 --xmax 2000 \
  --out data/s19_combined_witness_7_2000.json
```
