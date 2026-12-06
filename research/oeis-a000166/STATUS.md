# A000166 状态台账

日期：2026-12-03  
项目章程：`CHARTER.md`

完整研究步骤和每轮更新规则见 [ROADMAP.md](ROADMAP.md)。

## 状态标签

| 标签 | 含义 |
|---|---|
| LEAN | Lean 4 + Mathlib 已机器验证 |
| PLATFORM | 平台已合并或平台数据已确认 |
| PAPER | 数学推导完成，但未 Lean 验证 |
| LIT | 文献已有 |
| COMP | 数值计算，不是证明 |
| OPEN | 未解决 |
| DEAD | 已证明此路不够或失败 |

当前没有任何本会话推导达到 LEAN。

## 原题状态

| 项目 | 状态 | 说明 |
|---|---|---|
| 原题完整证明 | OPEN | 公开未解猜想 |
| `D_4=9` | PLATFORM/初等 | 可直接 norm_num |
| `n≤10000` 验证 | PLATFORM | brief 中 R1.H1 已证 |
| 根级 reduction | PLATFORM | R1/R2/R3 已存在，名额用满 |
| Lean 文件提交 | OPEN | 尚未 fork/setup |

## 已证或强推导的引理

| 编号 | 内容 | 状态 |
|---|---|---|
| L1 | 素指数归约：\(D_n=a^k\Rightarrow \exists \ell\mid k\) prime, \(D_n=b^\ell\) | PAPER/初等 |
| L2 | 奇数 \(n\)：\((D_n)_{\{2\}}=(n-1)_{\{2\}}\) | PAPER |
| L3 | \(D_n=(n-1)(D_{n-1}+D_{n-2})\) | PAPER/递推 |
| L4 | 平方支 \(n=3v^2+1\)：\(C=3w^2\) | PAPER，依赖已知 \(v_3(D_n)=2\) |
| L5 | \(w^2-v^2=n(n-2)m,\ m=D_{n-3}/3\) | PAPER |
| L6 | \(g=\gcd(W_+,W_-)=\gcd(v,w)\) | PAPER |
| L7 | \(g\) 的素因子只能是坏素数 | PAPER |
| L8 | \(g^2\mid D_{n-3}/3\) | PAPER |
| L9 | 条件定理：若 \((\operatorname{sf}(D_n)/p)=-1\)，则 \(D_n\) 非平方 | PAPER |

## 偏移筛

令 \(q_m=3v^2+1-m\)。已推导：

| 偏移 | 必要条件 |
|---|---|
| \(m=5\) | \((q_5/11)=1\) |
| \(m=7\) | \((q_7/103)=1\) |
| \(m=9\) | \((q_9/11)(q_9/37)(q_9/41)=-1\) |
| \(m=11\) | \((q_{11}/5)(q_{11}/1468457)=1\) |
| \(m=15\) | \((q_{15}/7)(q_{15}/34361893981)=-1\) |
| \(m=17\) | \((q_{17}/17713)(q_{17}/461702183)=1\) |
| \(m=21\) | \((q_{21}/5)(q_{21}/13)(q_{21}/149837)(q_{21}/482455223267)=1\) |
| \(m=23\) | \(-(q_{23}/47)(q_{23}/101)(q_{23}/166349)(q_{23}/141199)(q_{23}/352463)=1\) |

状态：PAPER + COMP。  
有限筛不能闭合，已有存活样例：

\[
v=582397274425255.
\]

## gcd 控制

已得：

- 若奇素数 \(p\mid g\)，则 \(D_{p-1}\equiv1\pmod p\)；
- \(p\neq3,11\)；
- 已搜索范围内坏素数只有 \(11\)；
- \(p=11\) 不满足高提升条件。

状态：PAPER + COMP；未 LEAN。

## P4 / 二阶 Kurepa

设

\[
K(p)=\sum_{r=0}^{p-1}r!,\qquad
q=\frac{K(p)-1}{p}\pmod p.
\]

正确命题：

\[
p>3,\ K(p)\equiv1\pmod p
\Longrightarrow
K(p)\not\equiv1+p\pmod{p^2}.
\]

状态：OPEN。

已知等价链：

\[
q=1
\iff
K_\infty\equiv1\pmod{p^2}
\iff
D_{p^2-2}\equiv0\pmod{p^2}
\iff
-2\text{ 是高提升类}.
\]

若 \(p\mid v\)，则：

\[
p\mid w\iff q=1.
\]

状态：PAPER，未 LEAN。

数值：

- \(p=3\)：\(q=1\)，但被原问题排除；
- \(p=11\)：\(q=2\)，高提升不成立；
- \(5\le p<20000\)：坏素数仅 \(11\)；
- Miska 三个特殊素数 \(2633,429943,480143\) 都不是坏素数。

## 路线 3：平方条件压 gcd

设 \(f=f_{p,\infty}\)，\(\lambda_p=f'(-1)\bmod p\)，若 \(q=1\) 设 \(s_p=(K_\infty-1)/p^2\bmod p\)。

候选必要条件：

\[
\chi\!\left(3^{-1}(s_p+3u^2(1+\lambda_p))\right)=1.
\]

状态：PAPER/待复核，未 LEAN。  
简单形式已被字符和估计否定：不可能对所有 \(u\) 都为非剩余。  
需要额外利用偏移筛选或证明 \(\lambda_p\equiv-1\)。

## 失败/不足路径

| 路径 | 状态 | 原因 |
|---|---|---|
| 最小二次非剩余上界 | DEAD for now | 现有 GRH/Burgess 界远弱于所需 |
| 有限固定偏移筛 | DEAD | 有样例穿过全部当前筛选 |
| 有限小素数直接筛 | DEAD | CRT 可构造穿过的 \(v\) |
| P4 用 Sun–Zagier 直接推出 | OPEN | 只给模 \(p\)，不给模 \(p^2\) |
| 平方条件普遍压 gcd | DEAD in simple form | 二次特征和矛盾 |

## 下一步

1. `gh auth status`（已通过）；
2. 等待用户确认 fork 仓库；
3. 等待用户确认安装 Lean/Mathlib；
4. 先形式化 L1、L2、L3、L9；
5. 写计算脚本目录：
   - `scripts/bad_primes.py`
   - `scripts/high_lift.py`
   - `scripts/offset_filters.py`
6. 写平台 notes 草稿，但不提交未验证证明。

## 相关文件

- `agent.txt`：题目 brief；
- `join.txt`：平台规则；
- `open-prs.json`：开放 PR；
- `miska.html`：Miska 论文；
- `CHARTER.md`：项目章程。

## 2026-12-06 更新：文献审查与计算证据

### 文献审查（详见 `literature/REVIEW.md`）

- **P4 无直接现成证明。** 保持 OPEN，不能当引用定理。
- Petojević (1998, Filomat) 已全文核对（PDF 转图片 + 视觉读图，9 页）：
  `u_{n,m}(x)=u_m^(n)(0)`，m=2 时是 f(x)=e^{−x}/(1−x) 积分两次的 n 阶导数，
  **不是左阶乘 K(n)**；其模 p² 条件不能平移到 P4。该线索关闭，P4 保持 OPEN。
- Miska (2016) 的集合 B（坏素数）与本项目定义一致，证 B 无限，
  但无二阶 Kurepa 商排除结果。
- OEIS A003422：Kurepa 猜想仍开放，2004 证明于 2011 撤回。
- Miska 特殊素数 2633 不是坏素数（K ≡ 1517 mod 2633），不构成本项目反例。

### 计算证据（COMP，非证明）

脚本全部在仓库 `scripts/`，数据输出在 `data/`，可复现：

| 脚本 | 结果 | 数据文件 |
|---|---|---|
| `bad_primes.py --limit 20000` | 2262 个素数中坏素数仅 3、11；q=1 仅 p=3 | `data/bad_primes.json` |
| `lifting.py --limit 20000` | 等价式 q=1 ⇔ p²\|D_{p²−2} 全部成立；p=11 时 q=2、D₁₁₉≡110 mod 121 | `data/lifting.json` |
| `offset_sieve.py --samples 5000` | 8 个偏移筛后 1212 → 27 存活，证实有限筛不能闭合 H1 | `data/offset_sieve.json` |

### 环境状态

- 本地仓库已 clone：`the-mathematical-proof-based-on-ai/`，remote 走 gh-proxy，push 已验证。
- elan 4.5.0 已装（`~/.elan/bin/`），但 Lean 工具链 v4.36.0（587 MB）因网络限速未下载完成；
  `lean`/`lake` 暂不可用。计算脚本用纯 Python，不依赖 Lean。
- git 全局已配 `url."https://gh-proxy.com/https://github.com/".insteadOf "https://github.com/"`。

### P7 第一批候选引理（2026-12-06 14:16）

详见 `research/oeis-a000166/P7_CANDIDATES.md`，脚本 `scripts/p7_candidates.py`。

| 编号 | 内容 | 状态 |
|---|---|---|
| L10 | g=1 ⇒ gcd(v,m)=1 | PAPER，初等已证 |
| L11 | g=1 ⇒ 2abm 是模 v 的二次剩余 | PAPER，初等已证 |
| L12 | g=1 ⇒ 对每个 p\|v，Legendre(2abm/p)=1 | PAPER，L11 推论 |
| L13 | g=1 ⇒ sf(2abm) 的 Jacobi 符号 (sf(2abm)/v)=1 | PAPER，L11 推论 |
| L14 | gcd(m,ab) 为平方 | L10–L13 推不出，筛选反例 v=17,59,107,169 |
| L15 | L10–L13 联合仅允许 v=1 | **DEAD**，反例族 \(v=5^k\)，\(k\ge1\) |

数值结果（`data/p7_candidates.json`）：v≤200 的 67 个候选中，L10/L11 联合通过 43 个，
排除 35.8%。L11 使用实际模平方根检验时单独通过 48 个。P7 的整数因子分配问题仍为 OPEN。

### 平方根附近的因子分配（2026-12-06）

详见 [P7_NEAR_DIVISORS.md](P7_NEAR_DIVISORS.md)。

- **PAPER**：令 \(N=2abm\)、\(M=2ab(v^2-1)\)、\(t=\lfloor\sqrt N\rfloor\)。若 \(D_n\) 为平方，则对某个 \(0\le j\le(v-1)/2\)，有 \(M\mid(t-j)(t-j+v)\)。这一条件也适用于 \(g>1\)。
- **PAPER**：由 \(\gcd(M,v)=1\)，每个整除 \(M\) 的完整素数幂必须尽数分给近因子对中的一边。允许 \(t\bmod M\) 落入的剩余类比例至多为 \((v+1)/\sqrt M\)。
- **COMP**：`scripts/p7_near_divisors.py --limit 200` 测试了 66 个 \(1<v\le200\) 的奇数候选（\(3\nmid v\)），均被新条件筛除。数据见 `data/p7_near_divisors.json`。
- **OPEN**：证明实际的 \(t\bmod M\) 不落入允许类，或找到更强的显式模数。

### GPT 提交 59dd99e 审查（2026-12-06 15:34）

详见 `research/oeis-a000166/GPT_REVIEW.md`。已复现全部脚本结果，数学证明审查通过：

- L11 判据修正正确：Jacobi=1 对奇合数不是充分条件，v=529 为误收实例；
- L15 反例族 v=5^k 正确，已额外验证 v=625；
- L14 状态修正正确：必要条件推不出 ≠ 完整假设下为假；
- 近因子条件证明闭合，且不依赖 P4，对 g>1 也成立。

**当前主线建议**：从 P4 转向近因子条件。第一目标：证明 v=5^k 无限家族被近因子条件排除；第二目标：寻找可扩大 M 的显式因子；长期目标：约束 t mod M 的实际落点。

### 五幂家族与扩大模数（2026-12-06）

详见 [P7_FIVE_POWERS.md](P7_FIVE_POWERS.md)。主线为近因子条件，P4 保持独立的开放问题。

- **PAPER** 五个小素数排除了 \(k\bmod504\) 的 464 类，其中 \(v=5^k\)。任意固定的有限模数组合都会留下无穷多个指数，连约去已知平方因子后的 \(D_n/(3v)^2\) 也会通过。
- **PAPER** \(M\) 至少可以扩大 9 倍。已证明额外因子 27、11 的适用条件，并由偏移最大公因数公式得到六个可能加入原模数的新素因子。
- **COMP** 分治递推与可选 GMP 后端完成了 \(1<v\le1000\) 的 332 个候选及五幂家族的 \(1\le k\le5\)。原模数和扩大模数都没有存活候选。
- **OPEN** 控制剩余指数类的实际平方根落点，或找到新的随 \(k\) 变化的约束。五幂家族的全称排除仍待证明。

### 最新方向与进展：指数整除证书（2026-12-06）

详见 [P7_EXPONENT_REFINEMENT.md](P7_EXPONENT_REFINEMENT.md)。

- **PAPER + COMP** 模 504 的 40 个剩余指数类只剩零类。又用 53 轮有限同余证书证明，在五幂家族中若 \(D_n\) 为平方，则 \(42034950682216845996081698516699349747840000000\mid k\)。
- **PAPER** 对任意 \(h\ge1\)，近因子方程在模 \((M')^h\) 下仍恰有 \(2^{\omega(M')}\) 个解类。提升后仍需约束实际的平方根短区间。
- **当前优先方向** 寻找按当前指数除数 \(L\) 构造下一轮完整覆盖的方法。若可构造无限的严格整除链，就能排除五幂家族的全部正指数。继续研究实际平方根落点作为补充。P4 不参与这些推导。

### 整体规划第 1 步完成（2026-12-06）

详见 [全局归约](PRIME_EXPONENT_REDUCTION.md)。

- **PAPER** 排除所有奇数下标平方。偶数下标的平方条件可按 \(n-1=sv^2\) 精确化为方程 \(d(d+v)=N\)，且有明确的近因子模数 \(B\mid N\)。该归约覆盖 \(s\ne3\) 和 \(3\mid v\)，无需因子互素假设。
- **PAPER** 对每个奇素数指数得到统一的余因子等价式。当 \(n<2^\ell\) 时，例外必须为偶数下标且 \(n-1\) 的所有素因子均满足特殊左阶乘同余。对两种范围都可用 \(n\equiv4,7\pmod9\) 排除一批下标。
- **COMP** 在 \(3\le n\le100000\) 的平方支只发现 \(D_4=9\)。偶数下标的近因子筛排除了全部 62 个通过前置条件的候选，独立的模素数筛交叉核验了范围内的结果。数据见 [square_branch.json](../../data/square_branch.json)。
- **下一任务** 执行规划第 2 步的下一检查点，从五幂的现有指数除数构造新的完整覆盖。第 3 步按本轮结果扩大到一般平方自由部分；第 4–5 步保持开放。
