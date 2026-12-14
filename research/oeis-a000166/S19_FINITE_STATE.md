# 19 分支：ℓ≥7 切片的有限状态闭合自动化

日期：2026-12-13。记号沿用 [S19_AUXILIARY.md](S19_AUXILIARY.md)。
脚本 `scripts/s19_finite_state.py`，数据 `data/s19_finite_state.json`。

## 0. 结论摘要

本轮把 [S19_AUXILIARY.md](S19_AUXILIARY.md) §5 标记的"ℓ≥7 切片闭合（机器可做）"
做成可复现自动化，并完成 **ℓ=7,11,13,17,19,23,29,31,37,41,43** 的闭合证书。

- **COMP**：在残余形状
  \[
  n-1=2^{\ell A}\cdot3^2\cdot11^c,\qquad c\equiv-1\pmod\ell,
  \]
  且 \(\ell\mid v_3(D_n)\) 的有限状态切片上，每个切片都被一个小的辅助素数集零残留覆盖。
  全部 11 个请求的切片 `closed=true`，`replay_ok=true`。
- **PAPER/算法**：有限化不依赖枚举 \(A\) 的大范围。Hensel 类 \(S_\ell\) 只有 9 个；
  给定 \(s\in S_\ell\) 和 \(c\)，用模 \(3^\ell\) 的离散对数把 \(A\) 的相容类压缩到
  \(\gcd(2\cdot3^{\ell-1},\operatorname{ord}_q(2^\ell))\) 个小剩余类。
- **边界**：这是对**纯 2/3/11 残余形状**的 COMP 闭合。把好素数 \(\ell\) 次幂因子
  \(G^\ell\) 纳入后，自动化给出结构性负面结果（§4）：好素数见证会被 \(G\) 整除而失效，
  当前搜索范围内没有可用的坏素数见证。未 Lean 形式化；原题仍未解决。

## 1. 有限状态模型

### 1.1 Hensel 类只有 9 个

令 \(F_n=(-1)^nD_n\)。用下降阶乘展开
\[
F_n=\sum_{t=0}^{n}(-1)^t\,n(n-1)\cdots(n-t+1).
\]
模 \(3^k\) 时，任意 \(3k\) 个连续整数中至少 \(k\) 个被 3 整除，所以
\(t\ge3k\) 的项贡献 \(v_3\ge k\)，可截断。由此可以在 \(O(k^2)\) 时间内检验
\(F_r\equiv0\pmod{3^k}\)，无需构造长度 \(3^k\) 的表。

从 \(S_5=\{19+27j:0\le j<9\}\) 逐层提升得到
\[
S_k=\{n\bmod3^k:v_3(D_n)\ge k\},\qquad |S_k|=9\quad(k\ge5).
\]
脚本自检覆盖 \(k=5..12\)，与直接递推结果一致。自动化实际用到 \(k=\ell\le43\)。

### 1.2 把 \(A\) 压缩成有限剩余类

设 \(m=3^\ell\)，\(\phi=2\cdot3^{\ell-1}\)，\(g=2^\ell\bmod m\)。因 \(\ell\) 为奇素数且
\(\ell\ne3\)，\(g\) 是 \((\mathbb Z/m\mathbb Z)^\times\) 的生成元。对 \(s\in S_\ell\)，
\(s\equiv19\pmod{27}\)，故 \((s-1)/9\) 是单位，定义
\[
E_s=\log_g\bigl((s-1)/9\bigr)\pmod\phi.
\]
再令 \(d_K=\log_2(11)\pmod\phi\)。残余形状给出
\[
(s-1)/9\equiv2^{\ell A}11^c
=g^{\ell A+d_Kc}\pmod m,
\]
所以
\[
\ell A\equiv E_s-d_Kc\pmod\phi.
\]

对辅助素数 \(q\equiv1\pmod\ell\)，令
\[
\operatorname{ord}_A=\operatorname{ord}_q(2^\ell),\qquad
g_A=\gcd(\phi,\operatorname{ord}_A).
\]
因为 \(\ell\nmid\phi\)，上式在模 \(g_A\) 下可唯一解出
\[
A\equiv\ell^{-1}(E_s-d_Kc)\pmod{g_A}.
\]
而 \(n\bmod q\) 只依赖 \(A\bmod\operatorname{ord}_A\) 与 \(c\bmod\operatorname{ord}_q(11)\)。
一个 \(q\) 只有在它杀死与该 \((s,c)\) 相容的**全部** \(A\bmod\operatorname{ord}_A\) 时才算覆盖该状态。

### 1.3 贪心集合覆盖

初始状态为 \((s,\ell-1)\)，\(s\in S_\ell\)。每轮选一个新覆盖状态最多的素数
\(q\equiv1\pmod\ell\)（\(q\le3000\)，跳过 \(q=11\)），把公共周期
\[
L=\operatorname{lcm}\bigl(\ell,\ \operatorname{ord}_q(11),\ g_A\bigr)
\]
细化并重新展开剩余状态。终止时用最终 \(L\) 做一次独立重放，要求零残留。

## 2. 计算结果

参数：`--qmax 3000 --max-l 200000 --max-states 200000`。

| ℓ | 见证素数集 | 公共周期 \(L\) | 状态数 | 结果 |
|---:|---|---:|---:|---|
| 7 | {1429, 2269, 337, 29} | 154224 | 198288 | 零残留 |
| 11 | {2971, 683, 89} | 92070 | 75330 | 零残留 |
| 13 | {2731, 1613, 53} | 169260 | 117180 | 零残留 |
| 17 | {2857, 443} | 37128 | 19656 | 零残留 |
| 19 | {2053, 2129, 457} | 57456 | 27216 | 零残留 |
| 23 | {2393, 1979, 47} | 102856 | 40248 | 零残留 |
| 29 | {2089, 1451} | 52200 | 16200 | 零残留 |
| 31 | {1861} | 1860 | 540 | 零残留 |
| 37 | {2887, 1259} | 49062 | 11934 | 零残留 |
| 41 | {2707, 2543} | 83886 | 18414 | 零残留 |
| 43 | {2753} | 1376 | 288 | 零残留 |

见证素数均满足 \(q\equiv1\pmod\ell\)。对 ℓ=7 另做了小范围直接抽样：
在 \(A<40,\ c<40\ell\) 中命中 89 个 \(v_3\ge7\) 的样本，全部被见证集杀死。

ℓ=5 的回归检查也被脚本自检覆盖；贪心得到 {241, 271, 61}，与旧集
{31,41,61} 不同但同样零残留。差异来自本脚本要求单个 \(q\) 覆盖相容的全部 \(A\) 类。

## 3. 为什么与 R2-3 的 CRT 障碍不矛盾

R2-3 否证的是**无限制 n** 的固定有限素数集。这里 \(n\) 被限制在
\(2^{\ell A}9\cdot11^c\) 形状；一旦 \(s\in S_\ell\) 固定，\(A\) 只剩有限个与见证模数相容的类，
\(c\) 也只剩有限周期。因此每个切片的有限覆盖不构成对 R2-3 的反例。

## 4. 纳入好素数 \(\ell\) 次幂因子：有限见证集的负面障碍

本轮随后按用户要求把
\[
n-1=2^{\ell A}\cdot9\cdot11^c\cdot G^\ell
\]
纳入模型并重新运行（`--include-good-ell-powers`）。脚本新增
`data/s19_finite_state_with_g.json`：ℓ=7..43 全部 `closed=false`，
`chosen_witnesses=[]`。这不是搜索失败，而是一个结构性障碍：

**定理（好素数幂抵消，PAPER）**：设 \(W\) 是一个有限辅助素数集，
每个 \(q\in W\) 满足 \(q\equiv1\pmod\ell\) 且 \(q\) 是好素数
（\(D_{q-1}\not\equiv1\pmod q\)）。则存在满足残余形状且 \(\ell\mid v_3(D_n)\)
的 \(n\)，使 \(W\) 中每个 \(q\) 都不是剩余见证。

证明：取 \(G\) 为 \(W\) 中全部（好）素数的乘积。因 \(\gcd(\ell,2\cdot3^{\ell-1})=1\)，
映射 \(x\mapsto x^\ell\) 在 \((\mathbb Z/3^\ell\mathbb Z)^\times\) 上是双射，
故 \(G^\ell\) 可吸收任意 3-adic 离散对数差；选 \(s\in S_\ell\) 后可解出 \(A\) 使
\(n\equiv s\pmod{3^\ell}\)。另一方面每个 \(q\in W\) 都整除 \(G\)，于是
\(n\equiv1\pmod q\)；由 V2/V11/W3 的同一赋值机制，\(q\mid D_n\)，
所以 \(D_n\equiv0\pmod q\)，\(q\) 无法给出 ℓ 次非剩余见证。∎

数据侧：在 \(q\le3000\) 且 \(q\equiv1\pmod\ell\) 的全部候选中，
ℓ=7..43 的 `aux_bad_primes` 均为空，即所有候选辅助素数都是好素数，
都会被 \(G\) 抵消。结合项目已验证的坏素数表（\(p<10^6\) 只有 3、11），
在 \(q<10^6\) 范围内没有可用的坏素数见证。因此**有限好素数见证集路线不能闭合含
\(G^\ell\) 的 19 分支**；这不是周期性不够，而是 witness 与 \(G\) 共享同一类素因子。

## 5. 开放边界

1. 含 \(G^\ell\) 的闭合若坚持剩余见证，必须寻找/证明存在坏的辅助素数
   \(q\equiv1\pmod\ell\)（目前搜索范围内不存在）；或改用不依赖 \(q\nmid G\) 的新障碍。
2. "用 \(n\) 自身做模数"的补救路线已核查并失败：范式成立，但模 \(n\) 条件塌回
   \(D_n\equiv(-1)^n\pmod n\)，见 [SELF_MODULUS_ATTEMPT.md](SELF_MODULUS_ATTEMPT.md)。
3. 本结果是无 \(G\) 情形的逐切片 COMP 证书，不是对所有奇素数 \(\ell\) 的统一定理。
4. 贪心见证集不保证最小，也未证明对任意更大的 \(\ell\) 一定能在给定 \(qmax\) 内闭合。
5. 无 Lean 验证；原题 A000166 仍未解决。

## 6. 复现

```bash
python scripts/s19_finite_state.py --self-check
python scripts/s19_finite_state.py --out data/s19_finite_state.json
python scripts/s19_finite_state.py --include-good-ell-powers \
  --out data/s19_finite_state_with_g.json
```
