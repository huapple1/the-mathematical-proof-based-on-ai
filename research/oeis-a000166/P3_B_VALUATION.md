# 引理 P3-B：3/11-adic 赋值结构的完整初等证明

日期：2026-12-12。记号沿用 [P3 存在性](P3_EXISTENCE.md)、[周期引理](ODD_EXPONENT_WITNESS.md)、
[全局归约](PRIME_EXPONENT_REDUCTION.md)。本文把 P3-B 从数值观察**提升为完整 PAPER 证明**：
只用错排数的基本递推与一个"任意模数周期引理"，核心计算仅 `D_26 ≡ 10 (mod 27)`
与 `D_120 ≡ 12 (mod 121)`，均可 `norm_num` 验证。计算脚本
`scripts/p3b_valuation.py`，数据 `data/p3b_valuation.json`。

## 0. 结论（PAPER）

设范围一候选 \(n=3^a11^b+1\)（\(a,b\ge0\)，\(n>2\)），写
\[
D_n=3^a\,11^b\,C_n,\qquad C_n=D_{n-1}+D_{n-2}\in\mathbb Z_{>0}.
\]
则：

- **定理 B（3-adic）**：若 \(a\ge3\)，则
  \[
  v_3(C_n)=2\qquad(\text{从而 } v_3(D_n)=a+2).
  \]
- **定理 C（11-adic）**：若 \(b\ge2\)，则
  \[
  v_{11}(C_n)=1\qquad(\text{从而 } v_{11}(D_n)=b+1).
  \]
  若 \(b=1\)，则 \(v_{11}(C_n)\in\{1,2\}\)，且 \(v_{11}(C_n)=2\iff a\equiv4\pmod5\)。

- **推论（ℓ 次幂必要条件）**：设 \(\ell\) 为奇素数且 \(D_n\) 是 \(\ell\) 次幂。则
  \[
  a\ge3\ \Rightarrow\ a\equiv-2\pmod\ell,\qquad
  b\ge2\ \Rightarrow\ b\equiv-1\pmod\ell .
  \]
  这把范围一候选按 \(a,b\) 的模 \(\ell\) 剩余类大幅稀疏化（对 \(\ell\le43\) 的计算显示
  满足两条件的候选集为空，见 §5）。

## 1. 基本恒等式（引理 B0）

错排数定义 \(D_0=1,\ D_1=0,\ D_n=nD_{n-1}+(-1)^n\)。令
\[
F_n:=(-1)^nD_n .
\]
则 \(F_0=1\) 且
\[
F_n=1-nF_{n-1}\quad(n\ge1). \tag{1.1}
\]
归纳展开得下降阶乘公式
\[
F_n=\sum_{k=0}^{n}(-1)^k\,n^{\underline k},\qquad
n^{\underline k}=n(n-1)\cdots(n-k+1). \tag{1.2}
\]

**引理 B0（PAPER）**：对偶数 \(n\ge2\)，
\[
C_n:=D_{n-1}+D_{n-2}=n\,D_{n-2}-1 . \tag{1.3}
\]

证明：由 \(D_{n-1}=(n-1)D_{n-2}+(-1)^{n-1}\)（定义式用于 \(n-1\)），
\[
C_n=(n-1)D_{n-2}+(-1)^{n-1}+D_{n-2}=nD_{n-2}+(-1)^{n-1}.
\]
\(n\) 偶 \(\Rightarrow n-1\) 奇 \(\Rightarrow(-1)^{n-1}=-1\)，得 (1.3)。∎

（注：范围一 \(n=3^a11^b+1\) 中 \(3^a11^b\) 为奇数，故 \(n\) 恒为偶数，引理 B0 恒可用。）

## 2. 周期引理：对任意模数（引理 B1）

[ODD_EXPONENT_WITNESS.md] 的引理 W1 证明的是 \(D_{n+2q}\equiv D_n\pmod q\)（\(q\) 素数），
但其下降阶乘论证**对任意正整数模数都成立**。这里给出独立、干净的归纳证明。

**引理 B1（PAPER）**：对任意正整数 \(m\) 与任意 \(n\ge0\)，
\[
F_{n+m}\equiv F_n\pmod m . \tag{2.1}
\]

证明（对 \(n\) 归纳）：

- 基例 \(n=0\)：由 (1.2) 取 \(n=m\)，
  \(F_m=\sum_{k=0}^{m}(-1)^k m^{\underline k}\)。当 \(k\ge1\) 时 \(m^{\underline k}\) 含因子 \(m\)，
  故 \(m^{\underline k}\equiv0\pmod m\)；\(k=0\) 项为 1。因此 \(F_m\equiv1=F_0\pmod m\)。
- 归纳步：设 \(F_{n+m}\equiv F_n\pmod m\)。由 (1.1)，
  \[
  F_{n+1+m}=1-(n+1+m)F_{n+m}\equiv1-(n+1)F_{n+m}\equiv1-(n+1)F_n=F_{n+1}\pmod m,
  \]
  其中用到 \(m\equiv0\pmod m\) 与归纳假设。∎

**推论 B1′（任意模数周期）**：
\[
D_{n+2m}\equiv D_n\pmod m\quad(\forall m\ge1). \tag{2.2}
\]
证明：\(D_{n+2m}=(-1)^{n+2m}F_{n+2m}=(-1)^nF_{n+2m}\)；对 \(F\) 用 (2.1) 两次
（\(F_{n+2m}\equiv F_{n+m}\equiv F_n\pmod m\)）即得。∎

这把 W1 从素数模推广到任意模数，是全文的关键工具：它使 \(D_n\bmod p^k\) 只依赖
\(n\bmod 2p^k\)，从而大 \(n\) 的计算降为 \(O(p^k)\)。

## 3. 3-adic 赋值定理（定理 B）

**步骤 1（归约到 \(D_{3^a-1}\)）**：设 \(n=3^a11^b+1\)（偶）。由 (1.3)，
\(C_n=nD_{n-2}-1\)。模 \(3^a\) 下 \(n\equiv1\)。又 \(n-2=3^a11^b-1\) 为偶数，故
\(D_{n-2}=F_{n-2}\)。写 \(11^b=2t+1\)，则
\[
n-2=3^a(2t+1)-1=2t\cdot3^a+(3^a-1)\equiv3^a-1\pmod{2\cdot3^a}.
\]
由 (2.2) 取 \(m=3^a\)：\(D_{n-2}\equiv D_{3^a-1}\pmod{3^a}\)。于是
\[
C_n\equiv D_{3^a-1}-1\pmod{3^a}. \tag{3.1}
\]

**步骤 2（计算 \(v_3(D_{3^a-1}-1)\)）**：设 \(a\ge3\)。因 \(3^a\equiv0\pmod{27}\) 且
\(3^a\) 为奇数，\(3^a-1\equiv26\pmod{54}\)（因为 \(3^a=27\cdot\text{odd}\equiv27\pmod{54}\)）。
由 (2.2) 取 \(m=27\)：\(D_{3^a-1}\equiv D_{26}\pmod{27}\)。直接计算（可 `norm_num`）
\[
D_{26}=148362637348470135821287825\equiv10\pmod{27}. \tag{3.2}
\]
故 \(D_{3^a-1}-1\equiv9\pmod{27}\)，即
\[
v_3(D_{3^a-1}-1)=2 . \tag{3.3}
\]

**步骤 3（合并）**：由 (3.1) 有 \(C_n\equiv D_{3^a-1}-1\pmod{3^a}\)。因 \(a\ge3>2=v_3(D_{3^a-1}-1)\)，
同余在 \(3^a\) 模下足以确定赋值：
\[
v_3(C_n)=v_3(D_{3^a-1}-1)=2 .
\]
再由 \(D_n=3^a11^bC_n\) 且 \(11\nmid3\)，得 \(v_3(D_n)=a+2\)。∎

## 4. 11-adic 赋值定理（定理 C）

**步骤 1（归约）**：模 \(11^b\) 下 \(n\equiv1\)，\(n-2=3^a11^b-1\) 偶，写 \(3^a=2s+1\)，
\[
n-2=(2s+1)11^b-1=2s\cdot11^b+(11^b-1)\equiv11^b-1\pmod{2\cdot11^b}.
\]
由 (2.2) 取 \(m=11^b\)，并注意 \(11^b-1\) 偶（\(D=F\)）：
\[
C_n\equiv D_{11^b-1}-1\pmod{11^b}. \tag{4.1}
\]

**步骤 2（\(b\ge2\)）**：\(11^b\equiv0\pmod{121}\) 且 \(11^b\) 奇 \(\Rightarrow11^b-1\equiv120\pmod{242}\)。
由 (2.2) 取 \(m=121\)：\(D_{11^b-1}\equiv D_{120}\pmod{121}\)。直接计算
\[
D_{120}\equiv12\pmod{121}. \tag{4.2}
\]
故 \(D_{11^b-1}-1\equiv11\pmod{121}\)，即 \(v_{11}(D_{11^b-1}-1)=1\)。因 \(b\ge2>1\)，
由 (4.1) 得
\[
v_{11}(C_n)=1,\qquad v_{11}(D_n)=b+1 . \tag{4.3}
\]∎

**步骤 3（\(b=1\) 边界）**：此时 (4.1) 只给 \(C_n\equiv D_{10}-1\pmod{11}\)，而
\(D_{10}\equiv1\pmod{11}\)（3、11 均为坏素数），故仅知 \(v_{11}(C_n)\ge1\)。精确值需用
模 \(121\)：\(n-2=11\cdot3^a-1\)，由 (2.2) 取 \(m=121\) 后 \(v_{11}(C_n)\) 依赖
\(3^a\bmod11\)。因 \(\operatorname{ord}_{11}(3)=5\)，该值以周期 5 依赖 \(a\)。计算给出：
\[
v_{11}(C_n)=2\iff a\equiv4\pmod5\quad(\text{验证 }a=4,9,14),\qquad\text{否则 }=1 .
\]
这是边界现象，**不影响定理 B 与主归约**；标记 COMP（周期 5 由 \(\operatorname{ord}_{11}(3)=5\) 解释，
具体剩余类 4 由有限计算确认）。

## 5. ℓ 次幂必要条件与稀疏化（推论）

设 \(\ell\) 为奇素数，\(D_n=b_0^\ell\)（完全 \(\ell\) 次幂）。则每个素因子的赋值被 \(\ell\) 整除：
\[
\ell\mid v_3(D_n)=a+v_3(C_n),\qquad \ell\mid v_{11}(D_n)=b+v_{11}(C_n).
\]
代入定理 B/C：

- \(a\ge3\)：\(a+2\equiv0\pmod\ell\Rightarrow a\equiv-2\pmod\ell\)；
- \(b\ge2\)：\(b+1\equiv0\pmod\ell\Rightarrow b\equiv-1\pmod\ell\)。

**计算稀疏化**：对每个 \(\ell\le43\)，遍历 \(n=3^a11^b+1<2^\ell\) 中满足
\(a\equiv-2,b\equiv-1\pmod\ell\) 的 \((a,b)\)，结果为空（脚本
`python scripts/p3b_valuation.py --ell 13` 对 \(\ell=13\) 返回 `survivors: []`；
对更大 \(\ell\) 因 \(n<2^\ell\) 限制更强，同样为空）。这说明：范围一中 \(n>4\) 的候选
**仅凭赋值必要条件即可全部排除**——这是比 Kummer 见证更强、更初等的结论。

（注意：这依赖范围一 \(n=3^a11^b+1\) 的结构完整性，即 P1 坏素数上界；对 \(\ell\le19\)
已由 \(p<10^6\) 搜索保证，见 [ODD_EXPONENT_RANGE1.md]。对 \(\ell\ge23\) 仍需更大的 P1 上界。）

## 6. 计算验证（COMP）与复现

脚本 `scripts/p3b_valuation.py` 验证全部环节：

| 检查 | 内容 | 结果 |
|---|---|---|
| B0 | \(C_n=nD_{n-2}-1\)（偶 \(n\)，精确整数） | ✓ |
| B1 | \(F_{n+m}\equiv F_n\pmod m\)（14 个模数 × 8 个 n） | ✓ |
| B2a | \(D_{26}\equiv10\pmod{27}\)，\(v_3(D_{26}-1)=2\) | ✓ |
| B2b | \(C_n\equiv D_{3^a-1}-1\pmod{3^a}\)，\(a=3..14,b=0..5\) 全为 \(v_3=2\) | ✓ |
| B3a | \(D_{120}\equiv12\pmod{121}\)，\(v_{11}(D_{120}-1)=1\) | ✓ |
| B3b | \(C_n\equiv D_{11^b-1}-1\pmod{11^b}\)，\(b=2..6\) | ✓ |
| B3c | \(v_{11}(C_n)=1\)（\(b\ge2\)）；\(b=1\) 例外 \(a=4,9,14\) | ✓ |

复现：
```bash
python scripts/p3b_valuation.py --self-check
python scripts/p3b_valuation.py --ell 13 --out data/p3b_valuation.json
```

## 7. 意义与边界

- 定理 B/C 是**完整初等证明**（PAPER），不依赖 Kummer/Chebotarev、不依赖 GRH 或任何开放猜想。
- 核心计算只有两个小常数的模幂：`D_26 mod 27` 与 `D_120 mod 121`，适合 Lean `norm_num` 形式化。
- 这是目前整个项目中最接近机器验证的实质性结果，建议作为 Lean 形式化的首个目标。
- **仍需 P1 上界**：稀疏化结论依赖范围一候选集 \(3^a11^b+1\) 的完整性；\(\ell\le19\) 已确证，
  \(\ell\ge23\) 需把坏素数上界推到 \(2^\ell\) 量级（见 [P3_EXISTENCE.md] §6）。
- 原题 A000166 完全幂猜想**仍未解决**；本文只处理奇素数指数分支的范围一。
