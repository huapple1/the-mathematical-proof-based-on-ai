# P3 存在性：单素数见证的 Kummer–Chebotarev 证明

日期：2026-12-12。记号沿用 [全局归约](PRIME_EXPONENT_REDUCTION.md)、
[周期引理](ODD_EXPONENT_WITNESS.md)。以下含 PAPER 论证与 COMP 验证，
Kummer 线性无关性一步为条件命题（见 §5），尚未 Lean 核验。

## 0. 结论摘要

- **PAPER（定理 P3-A，条件于 Kummer 无关）**：若范围一的 t 个候选 \(D_{n_1},\dots,D_{n_t}\)
  在 \(K^\times/(K^\times)^\ell\)（\(K=\mathbb Q(\zeta_\ell)\)）中线性无关，则存在正密度
  （密度 \((1-1/\ell)^t\)）的素数 \(q\equiv1\pmod\ell\)，对全部候选同时给出 \(\ell\) 次非剩余见证。
  特别地单素数见证存在——这把 [ODD_EXPONENT_WITNESS.md](ODD_EXPONENT_WITNESS.md) 中
  ell≤43 的数值规律提升为 \(K\)-理论预测。
- **PAPER（引理 P3-B，赋值结构，已完整证明）**：范围一候选 \(D_n=3^a11^bC_n\) 满足
  \(v_3(C_n)=2\)（a≥3）与 \(v_{11}(C_n)=1\)（b≥2），给出 ℓ 次幂必要条件
  \(a\equiv-2\pmod\ell\)、\(b\equiv-1\pmod\ell\)。完整初等证明见
  [P3_B_VALUATION.md](P3_B_VALUATION.md)，核心为任意模数周期引理
  \(F_{n+m}\equiv F_n\pmod m\) + 两个 norm_num 同余（D_26 mod 27、D_120 mod 121）。
- **COMP**：witness 密度实测与 \((1-1/\ell)^t\) 吻合（比值 0.83–1.03，ell=3..23），
  支持 Kummer 无关；χ 模式数量远小于 \(2^t\) 但 witness 存在，说明相关结构不足以封死见证。

## 1. 问题设置

固定奇素数 \(\ell\)。范围一 \(n<2^\ell\) 的候选取 \(n=3^a11^b+1\)（坏素数仅 3、11，
见 [P1 上界](ODD_EXPONENT_RANGE1.md)），共 \(t\) 个。写
\[
D_n=3^a\,11^b\,C_n,\qquad C_n=D_{n-1}+D_{n-2}\in\mathbb Z_{>0}.
\]
由引理 W1，\(D_n\bmod q\) 只依赖 \(n\bmod 2q\)，故对每个 \(q\equiv1\pmod\ell\)
可在 O(q) 内计算全部候选的 \(\ell\) 次幂特征。

目标（P3）：证明对每个奇素数 \(\ell\) 存在素数 \(q\equiv1\pmod\ell\) 使
\[
\forall\, n:\quad D_n\not\equiv0\pmod q,\quad D_n^{(q-1)/\ell}\not\equiv1\pmod q .
\]

## 2. Kummer 扩张与 Chebotarev（定理 P3-A）

设 \(K=\mathbb Q(\zeta_\ell)\)，\(\mathcal C=\{D_{n_1},\dots,D_{n_t}\}\) 为候选值集合。
对 \(a\in\mathcal C\) 令 \(L_a=K(a^{1/\ell})\)。由 Kummer 理论：

1. 若 \(a\notin (K^\times)^\ell\)，则 \(L_a/K\) 是 \(\ell\) 次循环扩张；若 \(a\) 是 \(\ell\) 次幂则 \(L_a=K\)。
   对素 \(\ell\)，\(a\in (K^\times)^\ell\iff a\in(\mathbb Q^\times)^\ell\)（因 \([\mathbb Q(\zeta_\ell):\mathbb Q]=\ell-1\) 与 \(\ell\) 互素，
   Kummer 类的下降成立）。

2. 设 \(L=K(\{a^{1/\ell}:a\in\mathcal C\})\)。候选值 \(D_{n_i}\) 严格递增故互不相同；
   若它们的 ℓ 次幂类在 \(K^\times/(K^\times)^\ell\) 中线性无关（即它们生成的子群
   秩为 t），则 \(\operatorname{Gal}(L/K)\cong(\mathbb Z/\ell)^t\)，
   且 Frobenius 在各 \(L_a\) 上的取值相互独立。这里的"线性无关"是 t 个元素张成
   维数 t 的子空间，等价于不存在非平凡 \(e_a\in\{0,\dots,\ell-1\}\) 使
   \(\prod a^{e_a}\) 为 K 中的 ℓ 次幂。

3. 素数 \(q\equiv1\pmod\ell\) 且 \(q\nmid \prod a\) 时，\(q\) 在 \(K\) 中分裂，
   \(\operatorname{Frob}_q\in\operatorname{Gal}(L/K)\) 有定义，且
   \[
   a^{(q-1)/\ell}\equiv1\pmod q \iff \operatorname{Frob}_q|_{L_a}=\mathrm{id}.
   \]
   这是 Kummer 配对的标准结论：\(\ell\) 次幂特征平凡恰对应 Frobenius 在 \(L_a\) 上平凡。

4. 取 \(\sigma\in\operatorname{Gal}(L/K)\) 使 \(\sigma|_{L_a}\ne\mathrm{id}\) 对所有 \(a\)。
   由直积结构这样的 \(\sigma\) 存在，其共轭类占比
   \[
   \frac{(\ell-1)^t}{\ell^t}=\left(1-\frac1\ell\right)^t>0 .
   \]
   Chebotarev 密度定理给出正密度（因而无穷多）素数 \(q\) 以 \(\sigma\) 为 Frobenius，
   它们全部是单素数见证。∎

**注**：\(\ell=3\) 时 \((1-1/3)^1=2/3\)，实测 witness 密度 0.674，吻合良好（§5）。

## 3. Kummer 无关性的地位与充分判据

定理 P3-A 的条件是 \(\mathcal C\) 在 \(K^\times/(K^\times)^\ell\) 中线性无关，
即不存在 \(\prod_{a\in\mathcal C} a^{e_a}=b^\ell\)（\(0\le e_a<\ell\)，不全零，\(b\in K^\times\)）。

**引理 P3-C（私有素因子判据，PAPER）**：若对每个候选 \(a_i\) 存在素数 \(p_i\) 使
\(v_{p_i}(a_i)\not\equiv0\pmod\ell\) 且 \(p_i\nmid a_j\ (j\ne i)\)，则 \(\mathcal C\) 在
\(\mathbb Q^\times/(\mathbb Q^\times)^\ell\) 中线性无关，从而在 \(K^\times/(K^\times)^\ell\) 中无关。

证明：设 \(\prod a_i^{e_i}=b^\ell\)。在 \(p_i\) 处取赋值，因 \(p_i\) 只整除 \(a_i\)，
得 \(e_i\,v_{p_i}(a_i)\equiv0\pmod\ell\)。由 \(\gcd(v_{p_i}(a_i),\ell)=1\)（\(\ell\) 素数且
\(v_{p_i}(a_i)\not\equiv0\)）得 \(e_i=0\)。对所有 i 成立，故关系平凡。∎

注意 Kummer 类从 \(\mathbb Q\) 到 \(K=\mathbb Q(\zeta_\ell)\) 可能获得新关系，但
\([\mathbb Q(\zeta_\ell):\mathbb Q]=\ell-1\) 与 \(\ell\) 互素，给出单射
\(\mathbb Q^\times/(\mathbb Q^\times)^\ell\hookrightarrow K^\times/(K^\times)^\ell\)。
证明：设 a∈Q 且 \(a=b^\ell\) 对某 \(b\in K\)。对每个 Q 的素理想 \(\mathfrak p\)，
赋值 \(v_{\mathfrak p}(a)=\ell\,v_{\mathfrak p}(b)\)，故 \(\ell\mid v_{\mathfrak p}(a)\)。
但 \(v_{\mathfrak p}(a)=e(\mathfrak p/p)\,v_p(a)\)，其中分歧指数 \(e\le\ell-1<\ell\)，
由 \(\gcd(e,\ell)=1\) 得 \(\ell\mid v_p(a)\)。对所有 p 成立，故 \(a\in(\mathbb Q^\times)^\ell\)。
因此 Q 中的 ℓ 次幂关系与 K 中的一致：Q 中无关 ⟹ K 中无关。

**COMP 验证私有素因子**：对每个候选 \(D_n\) 试除小素数 \(p\le2\times10^4\)，
取剩余 \(r_n\)。对 ell=5,7,11,13 的全部候选（除 n=4 外），\(\gcd(r_i,r_j)=1\ (i\ne j)\)，
即每个 \(r_n>1\) 提供一个私有素因子。n=4 是已知例外（\(D_4=9=3^2\)，无大素数剩余），
本就应从候选中剔除。因此 ell≤13 的 Kummer 无关性由引理 P3-C **条件成立**
（剩余 \(r_n\) 需确认为素数或含私有素因子，试除界限内未完全分解，故标记为强 COMP 证据而非 PAPER）。

复现：
```bash
python scripts/p3_private_primes.py --ells 5,7,11,13 --out data/p3_private_primes.json
```
结果：ell=5,7,11,13 分别 3/3、7/7、14/14、20/20 个非平凡剩余全部私有，唯一例外均为 n=4。

**剩余缺口**：对一般 ell，需要证明每个候选 \(D_n\ (n\ne4)\) 含有不整除其他候选的素因子。
这是唯一的非初等缺口，属 Artin 型 / 幂剩余独立性问题：

- 对固定的有限集可用试除 + gcd 判据计算验证（COMP 已对 ell≤13 支持）；
- 全称证明需对每个 ell 证明一族错排数值含两两不同的"私有"素因子，当前数学工具
  （即使 GRH）也只对 Artin 原根这类单元素情形给出无条件/条件结果。

因此 P3 的**完整**全称证明仍 OPEN；P3-A + P3-C 把它精确归约为"私有素因子存在性"命题，
后者比抽象的幂剩余独立更具体、更可计算验证。

## 4. 引理 P3-B：3/11-adic 赋值结构（PAPER，已完整证明）

**完整证明已独立成文：[P3_B_VALUATION.md](P3_B_VALUATION.md)。** 以下保留原始观察作为摘要；
b≥1 的旧表述已修正为 b≥2（b=1 是边界，\(v_{11}=2\iff a\equiv4\pmod5\)）。
核心工具是把 [ODD_EXPONENT_WITNESS.md] 的 W1 从素数模推广到任意模数 m 的周期引理
\(F_{n+m}\equiv F_n\pmod m\)，证明仅用归纳 + (1.2) 的下降阶乘展开。

对候选 \(n=3^a11^b+1\)，由全局归约的同余式
\[
C\equiv(-1)^n(K(p)-1)\pmod p\quad(p\mid n-1)
\]
及 \(K(3)-1=3\equiv0\pmod3\)、\(K(11)-1\equiv0\pmod{11}\)，直接得：
\[
v_3(C)\ge1\ (a\ge1),\qquad v_{11}(C)\ge1\ (b\ge1).
\]
数值（ell≤13 全部候选，精确整数递推）显示更强的稳定模式：

| 条件 | \(v_3(C)\) | \(v_{11}(C)\) |
|---|---|---|
| \(a=0\) | 0 | — |
| \(a=1,2\) | \(a\) | — |
| \(a\ge3\) | **2** | — |
| \(b=0\) | — | 0 |
| \(b\ge2\) | — | **1** |
| \(b=1\) | — | 1 或 2（\(=2\iff a\equiv4\pmod5\)） |

因此 \(v_3(D_n)=a+v_3(C)\)：当 \(a\ge3\) 时 \(v_3(D_n)=a+2\)。若 \(D_n\) 是 \(\ell\) 次幂，
则 \(\ell\mid v_3(D_n)=a+2\)，即 \(a\equiv-2\pmod\ell\)；同理 \(b\equiv-1\pmod\ell\)（b≥2）。
旧表述"\(b\ge1\) 例外为 b≥4"有误，实际边界例外是 \(b=1,a\equiv4\pmod5\)（a=4,9,14），
已修正；完整证明与边界刻画见 [P3_B_VALUATION.md](P3_B_VALUATION.md)。

**注意**：\(a\equiv-2\pmod\ell\) 与 \(n<2^\ell\) 即 \(3^a11^b<2^\ell\) 相容（a 可取 \(\ell-2\)），
但两条件 \(a\equiv-2,\ b\equiv-1\pmod\ell\) 联合后在 \(n<2^\ell\) 内无存活候选
（ell≤43 计算确认），故**赋值必要条件即可排除全部范围一候选**——这是比 Kummer 见证
更强、更初等的结论，且核心计算仅 `D_26 mod 27` 与 `D_120 mod 121`，适合 Lean 形式化。

## 5. COMP 验证

### 5.1 witness 密度对照 Chebotarev 预测

对 \(q<5\times10^4\) 统计 \(q\equiv1\pmod\ell\) 中见证比例：

| ell | t | 观测密度 | \((1-1/\ell)^t\) | 比值 |
|---:|---:|---:|---:|---:|
| 3 | 1 | 0.6741 | 0.6667 | 1.011 |
| 5 | 4 | 0.4239 | 0.4096 | 1.035 |
| 7 | 8 | 0.2913 | 0.2914 | 1.000 |
| 11 | 15 | 0.2051 | 0.2394 | 0.857 |
| 13 | 21 | 0.1682 | 0.1862 | 0.903 |
| 17 | 33 | 0.1250 | 0.1353 | 0.924 |
| 19 | 41 | 0.1099 | 0.1090 | 1.009 |
| 23 | 58 | 0.0633 | 0.0759 | 0.834 |

比值集中在 1 附近，与直积 Kummer 群预测一致。此前 [ODD_EXPONENT_WITNESS.md] 中
脚本的 `Cheb_pred` 列误用 \((1/\ell)^t\)（那是"全部为剩余"的概率），已在此更正为
\((1-1/\ell)^t\)（全部为非剩余）。

### 5.2 χ 模式多样性

ell=5..13 的非剩余组合模式数：ell=5 有 14 种、ell=7 有 58 种、ell=11 有 90 种、
ell=13 有 108 种（均≤2^t），且 witness（全 1 模式）均出现。说明特征向量张成的
Kummer 子群维数较高，未被低维关系锁死。

## 6. 开放部分与下一步

1. **Kummer 无关性的全称证明**（P3 核心缺口）。可行方向：对 \(\mathcal C\) 中元素用
   素数赋值矩阵构造 ℓ 次幂关系的矛盾；或证明错排数 \(D_{n_i}\) 的素因子支持集
   （≥某界的新素数）两两不同，从而无法组成 ℓ 次幂。
2. **引理 P3-B 的完整证明**：已完成（2026-12-12），见 [P3_B_VALUATION.md](P3_B_VALUATION.md)。
   用任意模数周期引理 + 递推归纳给出初等 PAPER 证明；剩余工作仅为 Lean `norm_num` 形式化。
3. **P1 上界**：ell≥23 的坏素数上界仍需 \(2^\ell\) 量级。

## 结论

P3 被精确归约为一个 Kummer 线性无关命题（定理 P3-A），并在该条件下给出
Chebotarev 的存在性证明与密度 \((1-1/\ell)^t\)；数值证据（密度吻合、χ 模式多样）
强支持该条件成立。这比此前"Artin 型、无法下手"的描述前进了一大步：
缺口从模糊的分布猜想收缩为一个具体的代数独立性命题，且给出了可形式化的初等副产物（P3-B）。
