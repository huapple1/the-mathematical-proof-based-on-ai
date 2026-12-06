# 文献审查：P4 是否已有现成结果

日期：2026-12-06
方法：WebSearch + WebFetch + OEIS 原文核对。目标不是全面综述，而是回答一个具体问题：**P4 的二阶同余是否已被别人证明或命名？**

## 结论（先说）

**没有找到 P4 的直接证明。** 但找到了三块密切相关的工作，把 P4 精确定位在一个已有研究的领域里：

1. Petojević (1998) 证明了一族与 Kurepa 猜想等价的命题，其中一条是模 p² 条件，形式与 P4 相似但**下标不同**；
2. Miska (2016) 定义了与我们的"坏素数"完全一致的集合 B，并证明了 B 无限，但对 B 中元素的二阶提升只给出判据、没有排除；
3. OEIS A003422 明确记载 Kurepa 猜想仍是开放问题（2004 年的证明已于 2011 撤回）。

判断：P4 仍应标记为 Open，不能作为引用定理使用。

## P4 的精确形式（回顾）

设 K(p) = sum_{r=0}^{p-1} r!（左阶乘，OEIS A003422）。
坏素数：K(p) ≡ 1 (mod p)，等价于 D_{p-1} ≡ 1 (mod p)。
二阶商：q = (K(p) - 1)/p mod p。

**P4**：对 p > 3，q ≠ 1，即 K(p) ≢ 1 + p (mod p²)。

等价链（本项目已证）：
q = 1 ⇔ p² | D_{p²-2} ⇔ −2 是坏素数 p 的高提升类 ⇔ 平方支中 p | v ⇒ p | w。

## 找到的相关结果

### 1. Petojević, "On Kurepa's hypothesis for the left factorial", Filomat 12 (1998), 29–37

来源：搜索摘要。**PDF 已下载到 `literature/petojevic1998.pdf`（1.3 MB），但它是扫描版且本机无 OCR 引擎（PaddleOCR/Tesseract），无法提取文字，全文尚未核对。以下仅依据搜索摘要，引用前必须人工阅读原 PDF。**

论文定义了 u_{n,m}(x) = u_m^(n)(0)，并证明以下命题彼此等价，且都等价于 Kurepa 猜想（K. H.）：

- u_{p-1,2} ≢ 0 (mod p)，对所有素数 p ≥ 3；
- u_{p-2,2} ≢ 0 (mod p)，对所有素数 p ≥ 3；
- **u_{p+1,2} ≢ p+1 (mod p²)**，对所有素数 p ≥ 3。

还定义了 S_t = t! · sum_{i=0}^t (−1)^i / i!，满足 S_t = t·S_{t−1} + (−1)^t，S_0 = 1。
前几项 S = 1, 0, 1, 2, 9, 44, … —— 这正是失序数 D_t（A000166）。

**与 P4 的关系（我的判断，需全文核对）**：
第三条是与 P4 最相似的已知条件——它也是一个"左阶乘型量 ≢ p+1 (mod p²)"的禁止条件，且被证明与 Kurepa 猜想等价。但它的下标是 p+1，P4 的下标是 p 且限定在坏素数上；u_{n,2} 与 K(n) 的确切关系还需读原文第 1–2 节确认。**不能把这条当成 P4 的证明。**

### 2. Miska, "Arithmetic properties of the sequence of derangements", J. Number Theory 163 (2016), 114–145；arXiv:1508.01987

来源：arXiv HTML 4.1.3 节原文（已核对）。

Loss 序数满足 D_n = (n−1)(D_{n−1} + D_{n−2})，故 n−1 | D_n，从而 v_p(n−1) ≤ v_p(D_n)。
定义：

- A = {p 素数 : v_p(n−1) = v_p(D_n) 对所有 n}；
- B = P \ A。

**这就是我们的"好/坏素数"划分。** Miska 证明：

- Proposition 3：B 是无限集。证明用 (−1)^n D_n mod p_i 的周期性 + E_n = D_n/(n−1) → ∞ 的矛盾。
- E_n = D_n/(n−1) = D_{n−2} + D_{n−1}。
- OEIS A337986 列出 A 的元素（Miska 发现 10^6 以下有 28990 个，约 37%，猜想密度 1/e）。

**与 P4 的关系**：Miska 只刻画了 B 的无限性和 E_n 的赋值行为，没有给出 B 中元素的二阶 Kurepa 商 q 的排除结果。我们的 P4 是关于 B 中元素的更深一层的条件，不在他的定理范围内。

论文中还列出三个特殊素数 2633、429943、480143（与可无限提升有关）。本项目脚本已验证：2633 不是坏素数（K(2633) ≡ 1517 mod 2633），因此不能作为 P4 的反例。

### 3. OEIS A003422 与 Kurepa 猜想状态

来源：OEIS 原文（已核对）。

- Kurepa 猜想：gcd(!n, n!) = 2 对 n > 1，等价于 !p ≢ 0 (mod p)。
- OEIS 原文："Whether n|a(n) only for 1 and 2 remains an open problem. A published 2004 proof was retracted in 2011."
- Meštrović (2013)、Kellner (2004) 等给出等价形式，但都停留在模 p 层面。
- 条目注明左阶乘序列在 p-adic 拓扑下收敛（Harry Richman, 2024）——这支持我们此前使用的 K_∞ 记号。

**与 P4 的关系**：Kurepa 猜想只管 !p mod p 非零；P4 管 !p ≡ 1 mod p 时的 p² 阶信息。即使 Kurepa 猜想成立，也推不出 P4。

## 未解决的具体问题

1. 读 Petojević 1998 全文，确认 u_{n,2} 与 K(n) / D_n 的精确关系，以及 u_{p+1,2} ≢ p+1 (mod p²) 是否能通过指标平移推出 P4。
2. 查 Howard 2026 的 KBW 商式（arXiv:2604.09714）是否给出 K(p) mod p² 的非零性判据——此前核对发现其记号不稳定，未采信。
3. 查是否存在"derangement-Wieferich 素数"这一术语的正式定义与已知列表。

## 结论与下一步

P4 不是已知定理，但它与 Kurepa 猜想的一个已证明等价条件（Petojević 的模 p² 条件）非常接近。**最优先的下一步是拿到 Petojević 全文**，确认能否直接引用或平移。若不能，P4 保持 Open。

计算证据（见 data/bad_primes.json、data/lifting.json）：p < 20000 范围内坏素数只有 3 和 11，q=1 仅出现在 p=3。这与 P4 一致，但计算不是证明。
