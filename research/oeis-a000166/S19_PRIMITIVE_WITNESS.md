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
- **OPEN**：需要证明对任意残余 \(Y\)，\(\Phi_\ell(Y)\) 的本原素因子中至少有一个不在失败集合。
  这等价于证明 \(\Phi_\ell(Y)\) 不会完全由失败素数支撑。尚未证明。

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

## 6. 精确开放问题

**核心命题（OPEN）**：对任意满足残余形状的 \(Y\)，存在素数 \(q\notin B_\ell\) 且
\(\operatorname{ord}_q(Y)=\ell\)。

等价说法：\(\Phi_\ell(Y)\) 的本原素因子不能全部落在 \(B_\ell\)。

需要解决的三个子问题：

1. **存在性**：证明或否证上述核心命题。可行方向是把所有本原素因子上的 ℓ 次幂剩余符号
   相乘，利用 \(\Phi_\ell(Y)\) 的全局互反律强制至少一个非平凡符号。
2. **大 q 计算**：当前脚本用 \(O(q)\) 建 \(D\) 表，只适用于 \(q<10^5\)；本原素因子可能很大，
   需要更快的 \(D_{20/11\bmod q}\bmod q\) 算法。
3. **奇偶分支**：\(A=0\) 与 \(A\ge1\) 的提升不同。脚本要求单个 \(q\) 同时杀死两种奇偶；
   若允许按 \(A\) 分支选不同 \(q\)，覆盖条件会弱很多，值得单独建模。

## 7. 与已有负面结果的关系

- [S19_FINITE_STATE.md](S19_FINITE_STATE.md) §4 否证的是固定辅助素数表：好素数 \(q\)
  可被加入 \(G\) 而失效。这里 \(q\mid\Phi_\ell(Y)\Rightarrow q\nmid Y\)，
  所以不触发该抵消。
- [SELF_MODULUS_ATTEMPT.md](SELF_MODULUS_ATTEMPT.md) 的模 \(n\) 条件塌成恒等式；
  本路线改用由 \(Y\) 生成的模 \(q\)，不是同一个构造。

## 8. 复现

```bash
python scripts/s19_primitive_witness.py --self-check
python scripts/s19_primitive_witness.py --qmax 100000 \
  --out data/s19_primitive_witness.json
```
