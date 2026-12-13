# 依赖 n 的见证存在性：无条件澄清与初等赋值路线

日期：2026-12-13。记号沿用 [第 5 步](RANGE2_LARGE_N.md)、
[P3 存在性](P3_EXISTENCE.md)、[P3-B 赋值](P3_B_VALUATION.md)、[全局归约](PRIME_EXPONENT_REDUCTION.md)。
脚本 `scripts/dependent_witness.py`，数据 `data/dependent_witness.json`。

## 0. 结论摘要（含对旧表述的修正）

本轮攻"依赖 n 的见证存在性"，得到三项结果，其中一项是**对上一轮错误表述的修正**：

- **修正（PAPER）**：单候选 Chebotarev 见证密度定理是**无条件**的，不需要 GRH、
  也不需要 Kummer 线性无关性。此前 [RANGE2_LARGE_N.md](RANGE2_LARGE_N.md) §6.1 与
  [P3_EXISTENCE.md](P3_EXISTENCE.md) 中"Artin 型 / 无条件证据不足"的描述是**错的**——
  那混淆了"见证存在性"（无条件）与"最小见证的有效上界"（需 GRH）。修正见 §2。
- **PAPER（引理 W2）**：\(D_{p-1}\equiv !p\pmod p\)（\( !p=\sum_{r=0}^{p-1}r!\) 为左阶乘）。
  这给出了 `common.py` 中"坏素数等价性 \(K(p)\equiv1\iff D_{p-1}\equiv1\)"的初等证明（§3）。
- **PAPER（引理 W3）**：若 \(p\mid n-1\) 是"好素数"（\(D_{p-1}\not\equiv1\pmod p\)），则
  \(v_p(D_n)=v_p(n-1)\)。故 \(D_n=b^\ell\Rightarrow \ell\mid v_p(n-1)\)——这是一个**初等、
  依赖 n、无条件**的必要条件，完全不经 Chebotarev（§4）。
- **逻辑地位（关键，§5）**：Chebotarev 只能给出"若 \(D_n\) 非 \(\ell\) 次幂则见证存在"；
  反过来用见证证明非幂性是**循环**。要闭合原题，只能靠 W2/W3/P3-B/R2-1 这类
  **不预设结论的初等障碍**。原题仍未解决。

## 1. 问题设置：两种见证

固定奇素数 \(\ell\) 与 \(n>2\)。若 \(D_n=b^\ell\)，则对每个素数 \(q\nmid b\)，
\(D_n\) 自动是模 \(q\) 的 \(\ell\) 次剩余。因此排除 \(D_n\) 为 \(\ell\) 次幂有两类证书：

1. **赋值见证**：素数 \(p\mid D_n\) 且 \(\ell\nmid v_p(D_n)\)。初等、可直接验证。
   P3-B / R2-1 / 本轮 W3 都属此类——它们给出 \(v_p(D_n)\) 的精确公式，
   把"非幂"归约为对 \(p\mid n-1\) 的指数同余条件。
2. **剩余见证**：素数 \(q\equiv1\pmod\ell\) 且 \(D_n^{(q-1)/\ell}\not\equiv1\pmod q\)。
   由 Kummer–Chebotarev 控制，是"依赖 n 的见证"的主对象（§2）。

R2-3 已证：**不存在有限素数集**充当对所有 n 通用的剩余见证——所以剩余见证必须依赖 n 选取。
本轮回答的问题正是：给定 n，剩余见证是否一定存在？

## 2. 单候选 Chebotarev 见证密度（无条件，PAPER）

**定理 DW（修正）**：设 \(\ell\) 为奇素数，\(n>2\)，且 \(D_n\) **不是** \(\ell\) 次幂
（在 \(\mathbb Q^\times\) 中）。则
\[
\delta\!\left(\{q\equiv1\!\!\pmod\ell:\ D_n^{(q-1)/\ell}\not\equiv1\pmod q\}\right)
=\frac{\ell-1}{\ell},
\]
其中 \(\delta\) 是素数中的相对密度。特别地存在无穷多剩余见证，最小见证无条件存在（但无有效上界）。

证明：设 \(K=\mathbb Q(\zeta_\ell)\)，\(L=K(D_n^{1/\ell})\)。由 P3-C 中的单射
\(\mathbb Q^\times/(\mathbb Q^\times)^\ell\hookrightarrow K^\times/(K^\times)^\ell\)，
\(D_n\notin(K^\times)^\ell\)，故 \(L/K\) 是 \(\ell\) 次循环 Galois 扩张，
\(\operatorname{Gal}(L/K)\cong\mathbb Z/\ell\)。对 \(q\equiv1\pmod\ell,\ q\nmid\ell D_n\)，
\(q\) 在 \(K\) 中完全分裂，\(\operatorname{Frob}_q|_{L/K}\) 有定义，且 Kummer 配对给出
\[
D_n^{(q-1)/\ell}\equiv1\pmod q\iff \operatorname{Frob}_q|_{L/K}=\mathrm{id}.
\]
\(\mathbb Z/\ell\) 中非单位元占 \((\ell-1)/\ell\)。Chebotarev 密度定理（**无条件**）
给出相对密度 \((\ell-1)/\ell\)。∎

**关键点**：本定理**仅对单个 \(D_n\)**，因此不需要"多候选 Kummer 无关性"——
P3-A 中的条件 \((1-1/\ell)^t\) 是"一个素数同时见证 t 个候选"，那是更强的要求，
与此处无关。定理 DW 无 GRH、无无关性假设。GRH 只出现在"最小见证 \(q=O((\log D_n)^2)\)"
这类**有效界**中；存在性本身无条件。

**数值验证**（`scripts/dependent_witness.py`，素数 \(q<6\times10^4\)）：

| \(\ell\) | \(n\) | 实测密度 | \((1-1/\ell)\) | \(q_{\min}\) |
|---:|---:|---:|---:|---:|
| 3 | 5 | 0.6669 | 0.6667 | 7 |
| 3 | 8 | 0.6563 | 0.6667 | 19 |
| 5 | 10 | 0.7863 | 0.8000 | — |
| 5 | 17 | 0.8229 | 0.8000 | — |
| 7 | 20 | 0.8517 | 0.8571 | — |

全部吻合（COMP）。这也解释了 R2-4 中"小素数见证在有限窗口高效"：对单个非幂候选，
见证密度本就有 \((1-1/\ell)\)，远大于多候选同时覆盖的 \((1-1/\ell)^t\)。

## 3. 引理 W2：\(D_{p-1}\equiv !p\pmod p\)（PAPER，初等）

**引理 W2**：对任意素数 \(p\)，\(D_{p-1}\equiv !p=\sum_{r=0}^{p-1}r!\pmod p\)。

证明：用错排数的下降阶乘展开 \(D_n=\sum_{k=0}^n(-1)^k n^{\underline k}\)，其中
\(n^{\underline k}=n(n-1)\cdots(n-k+1)\)。取 \(n=p-1\)，则
\(n^{\underline k}=(p-1)(p-2)\cdots(p-k)\equiv(-1)^k k!\pmod p\)。
故
\[
D_{p-1}\equiv\sum_{k=0}^{p-1}(-1)^k(-1)^k k!=\sum_{k=0}^{p-1}k!=!p\pmod p. \tag{W2}
\]
∎（\(k=p-1\) 项合法；\(p=2\) 亦成立。）

**推论（补上旧笔记的证明缺口）**：`common.py` 长期使用"坏素数 \(K(p)\equiv1\pmod p
\iff D_{p-1}\equiv1\pmod p\)"，此前只由数值观察支持。现由 W2 与 \(K(p)=!p\) 立即得证。
数值：\(p<3000\) 全部 429 个素数验证 W2 成立；坏素数仍只有 \(\{3,11\}\)。

## 4. 引理 W3：好素数给出初等依赖 n 障碍（PAPER，初等）

**引理 W3**：设奇素数 \(p\mid n-1\) 是"好素数"（\(D_{p-1}\not\equiv1\pmod p\)），
\(a=v_p(n-1)\ge1\)。则
\[
v_p(D_n)=a.
\]
从而若 \(D_n=b^\ell\)，必有 \(\ell\mid a=v_p(n-1)\)。

证明：由恒等式 \(D_n=(n-1)C_n\)，\(C_n=D_{n-1}+D_{n-2}\)，只需证 \(v_p(C_n)=0\)。
写 \(n-1=p^a t\)，\(p\nmid t\)。由 R2-0，\(F_{j+p^a}\equiv F_j\pmod{p^a}\)，故
\(F_{n-1}=F_{p^a t}\equiv F_0=1\pmod{p^a}\)，而 \(n-2=p^a t-1\equiv p^a-1\pmod{p^a}\)，
故 \(F_{n-2}\equiv F_{p^a-1}\pmod{p^a}\)。于是
\[
C_n=(-1)^{n-1}(F_{n-1}-F_{n-2})\equiv(-1)^{n-1}\bigl(1-F_{p^a-1}\bigr)\pmod{p^a}.
\]
又 \(F_{p^a-1}\equiv F_{p-1}\pmod p\)（周期 \(p\)），而 \(p-1\) 偶使 \(F_{p-1}=D_{p-1}\not\equiv1\pmod p\)
（好素数）。故 \(1-F_{p^a-1}\not\equiv0\pmod p\)，即 \(v_p(C_n)=0\)，得 \(v_p(D_n)=a\)。∎

数值验证：`p<60` 的 14 个好素数，\(a\le3,\ p^a t\le10^5\)，全部 \(v_p(D_n)=a\)（脚本 W3）。

**含义**：W3 把"好素数不能整除 \(n-1\) 的非 \(\ell\) 倍次幂"变成初等必要条件，无需 Chebotarev。
它与 P3-B（坏素数 3、11 的 \(v_3(C)=2\)、\(v_{11}(C)=1\)）合起来，给出对全部
\(p\mid n-1\) 的赋值刻画。这是"依赖 n 的见证"的**初等实现**：对每个具体 n，
扫描 \(p\mid n-1\) 即可给出赋值证书。

## 5. 逻辑地位：为什么仍不能闭合原题（PAPER，澄清）

把两类见证的逻辑方向写清楚，避免循环：

- 定理 DW：\(D_n\) **非** \(\ell\) 次幂 \(\Longrightarrow\) 剩余见证存在且密度 \((\ell-1)/\ell\)。
- 若要用剩余见证**证明** \(D_n\) 非幂，需逆方向：见证存在 \(\Longrightarrow\) 非幂。
  但证明定理 DW 时已假设了非幂，故逆推是循环——**定理 DW 不能用于证明原题**。
- 赋值见证（W3、P3-B、R2-1）则不循环：它们从 \(D_n=(n-1)C_n\) 与周期引理出发，
  无条件算出 \(v_p(D_n)\) 的公式，再要求 \(\ell\mid v_p(D_n)\)，得指数同余必要条件。
  这些条件的排除力依赖对 \(n-1\) 素因子结构的控制（坏素数集 P1），仍有缺口：
  \(v_3(n-1)\in\{0,2\}\) 两类无初等障碍（R2-3 与第 5 步 §6）。

**结论**：依赖 n 的见证存在性本身已在"给定非幂 \(D_n\)"的意义下无条件解决（定理 DW），
但把它转化为原题证明需要**不预设非幂的初等障碍**——这正是 W2/W3/P3-B/R2-1 的方向。
原题 A000166 完全幂猜想**仍未解决**。

## 6. 下一步

1. \(a=v_3(n-1)=2\) 的提升链已于 2026-12-13 精确刻画（见 [A2_LIFTING.md](A2_LIFTING.md)）：
   \(n\equiv10\bmod27\) 被 \(v_3(D_n)=4\) 一次排除；\(n\equiv19\bmod27\) 是无限 Hensel 链
   （每层 9 类），3-adic 单独无法闭合，与五幂链同构。剩余需 3-adic 以外的障碍。
2. 把 W2/W3 形式化为 Lean（PAPER 中最易验收的部分，核心为下降阶乘展开与周期引理）。
3. P1：\(\ell\ge23\) 的坏素数上界仍需 \(2^\ell\) 量级。

## 7. 复现

```bash
python scripts/dependent_witness.py --self-check
python scripts/dependent_witness.py --out data/dependent_witness.json
```
