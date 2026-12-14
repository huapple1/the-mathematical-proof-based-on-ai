# 救援引理：展开、等价形式与当前缺口

日期：2026-12-14。本文展开
[S19_COMBINED_COVERAGE_PROOF.md](S19_COMBINED_COVERAGE_PROOF.md) 中唯一未证的
Rescue 引理。结论先说：**目前没有完整证明；本文给出精确的证明框架和真正缺的定理。**

## 1. 引理原句

固定奇素数 \(\ell\ge7\) 与奇偶分支 \(P\in\{e,o\}\)，对应

\[
a_e=9\cdot11^{\ell-1}+1,\qquad a_o=9\cdot2^\ell11^{\ell-1}+1,
\]
\[
Y=\begin{cases}11x,&P=e\\22x,&P=o.\end{cases}
\]

设 \(W_\ell\) 是 [S19_FINITE_STATE.md](S19_FINITE_STATE.md) 的辅助见证集。

- \(A_\ell(x,P)=1\)：存在 \(q\in W_\ell\)，使 \(q\nmid Y\) 且 \(D_n\bmod q\) 为 \(\ell\) 次非剩余；
- \(B_\ell(x,P)=1\)：存在 \(x^\ell-1\) 的本原素因子 \(q\)，使
  \(\left(\frac{D_{a_P}}{q}\right)_\ell\ne1\)。

**Rescue（OPEN）**：
\[
A_\ell(x,P)=0\Longrightarrow B_\ell(x,P)=1.
\]

边界 \(x=1\) 无本原素因子，需单独检查。

## 2. 为什么 \(A_\ell=0\) 是强条件

\(A_\ell=0\) 意味着每个 \(q\in W_\ell\) 至少出现一种失效：

1. \(q\mid Y\)：此时 \(q\) 可并入 \(G\)，由 W3 得 \(q\mid D_n\)，辅助见证归零；
2. \(q\nmid Y\) 但 \(D_{(a_P-1)x^\ell+1}\bmod q\) 是 \(\ell\) 次幂剩余或 0。

因此 \(A_\ell=0\) 把 \(x\) 限制在有限多个模 \(\prod_{q\in W_\ell}q\) 的条件下。
它不是"所有素数都失效"，只是有限辅助集失效。这一点使 Rescue 比一个全称密度命题更细。

## 3. Kummer/Ideal 形式

令
\[
K=\mathbb Q(\zeta_\ell),\qquad \alpha_P=D_{a_P}\in\mathbb Z\subset K,
\qquad L_P=K(\alpha_P^{1/\ell}).
\]
若 \(\alpha_P\notin K^{\times\ell}\)，则 \(L_P/K\) 是循环的 \(\ell\) 次 Kummer 扩张。
对 \(q\equiv1\pmod\ell,\ q\nmid\ell\alpha_P\)：

\[
\left(\frac{\alpha_P}{q}\right)_\ell=1
\iff q\text{ 在 }L_P/K\text{ 中完全分裂}.
\]

所以 \(B_\ell(x,P)=1\) 等价于：

> \(x^\ell-1\) 的本原素因子中，至少有一个在 \(L_P/K\) 中不完全分裂。

令 \(\mathfrak a=(x-\zeta_\ell)\subset\mathcal O_K\)，则
\[
N_{K/\mathbb Q}(\mathfrak a)=\Phi_\ell(x).
\]
本原素因子对应 \(\mathfrak a\) 上方不整除 \(x-1\) 的素理想。Rescue 的 ideal 形式是：

> 若辅助见证全失效，则 \(\mathfrak a\) 至少有一个 prime ideal 因子在 \(L_P/K\) 中不完全分裂。

## 4. 可能的证明路线：乘积符号

设 \(S\) 为 \(\mathfrak a\) 的本原素理想因子（不计 \(x-1\) 与非本原 \(\ell\) 部分）。
如果所有本原因子都完全分裂，则
\[
\prod_{\mathfrak p\in S}\left(\frac{\alpha_P}{\mathfrak p}\right)_\ell^{v_\mathfrak p(\mathfrak a)}=1. \tag{1}
\]
左边可以写成 Kummer 符号
\[
\left(\frac{\alpha_P}{\prod_{\mathfrak p\in S}\mathfrak p^{v_\mathfrak p(\mathfrak a)}}\right)_\ell.
\]
由 ℓ 次互反律，它等于（差一个可控的单位因子）
\[
\left(\frac{\prod_{\mathfrak p\in S}\mathfrak p^{v_\mathfrak p(\mathfrak a)}}{\alpha_P}\right)_\ell. \tag{2}
\]

如果能够证明右边的符号在 \(A_\ell=0\) 时非平凡，就与 (1) 矛盾，Rescue 得证。

**这就是唯一像样的证明路线。** 但没有现成定理保证右边非平凡。困难有三点：

- \(\alpha_P=D_{a_P}\) 极大，无法实际分解其素理想支撑；
- \(A_\ell=0\) 给出的条件是关于 \(x\bmod q\)（\(q\in W_\ell\)）的，而 (2) 是关于 \(x\bmod\alpha_P\) 的；
- 非本原部分（\(x-1\) 与 \(\ell\)）的符号必须单独控制。

## 5. 为什么密度/Chebotarev 不够

Chebotarev 给出好素数（不完全分裂素数）密度
\[
1-\frac{1}{[L_P:K]} >0
\]
（数据里见证比例约 0.86–0.98）。但 Rescue 需要的是：

> 对某个具体整数 \(\Phi_\ell(x)\)，其有限个素因子中必有一个落在好类。

Chebotarev 是素数集合的渐近分布定理，不控制单个多项式值的素因子。
这不是技术细节：本原素因子路线单独已有反例（ℓ=7, \(Y=44\), \(q=127\)），
说明"任意多项式值都有好本原因子"这种无条件命题本来就不能靠密度推出。

## 6. 一个真正被救援的实例

在无 \(G\) 联合搜索中，ℓ=13、奇分支、\(x=53\) 是唯一辅助见证全部失效的小样例：

- 本原素因子：\(q_1=3\,297\,113\)，\(q_2=11\,681\,692\,691\,969\)；
- 脚本原先把两者标为 UNKNOWN（因超过 \(10^5\) 分类上界）；
- 直接计算 \(q_1\)：
  \[
  D_{a_o}\bmod3\,297\,113=1\,872\,467,
  \]
  且
  \[
  1\,872\,467^{(q_1-1)/13}\not\equiv1\pmod{q_1}.
  \]
  因此 \(q_1\) 是 13 次非剩余见证，状态被覆盖。

这说明 Rescue 在该实例上成立，但只是一个数据点，不是证明。

## 7. 需要补的定理

要把 Rescue 变成定理，至少需要证明以下之一：

**R1（Kummer support）**：若 \(A_\ell(x,P)=0\)，则 (2) 中的 Kummer 符号非平凡。

**R2（Polynomial Frobenius avoidance）**：若 \(\mathfrak a=(x-\zeta_\ell)\) 的所有本原素理想因子都在
\(L_P/K\) 中完全分裂，则某个 \(q\in W_\ell\) 给出辅助见证。

R2 直接就是 Rescue 的逆否命题，没有简化。R1 更像可计算的代数判据，但尚未建立。

## 8. 当前结论

- 联合覆盖的**条件定理**是严格的：Rescue 成立 ⇒ 19 分支残余候选全排除；
- Rescue 本身 OPEN；
- 小范围搜索支持 Rescue，但不能替代证明；
- 不能把 Rescue 或全称联合覆盖记为已证。

## 9. 复现

```bash
python scripts/s19_combined_witness.py --self-check
python scripts/s19_combined_witness.py --ells 7,11,13 --xmax 500 \
  --out data/s19_combined_witness.json
```
