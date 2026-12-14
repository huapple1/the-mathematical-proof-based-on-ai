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

## 10. R1/R2 的直接尝试与失败点

本节记录对 R1/R2 的正面尝试。结论：**没证出来，而且能说清为什么现有材料不够。**

### 10.1 R1 的精确符号版本

令
\[
\mathfrak b=\prod_{\mathfrak p\ {\rm prim}}\mathfrak p^{v_\mathfrak p(x-\zeta_\ell)}
\]
为 \((x-\zeta_\ell)\) 的本原部分。R1 的最强可用形式是
\[
\left(\frac{\alpha_P}{\mathfrak b}\right)_\ell\ne1. \tag{R1'}
\]
若 (R1') 成立，则 \(\mathfrak b\) 中至少有一个素理想在 \(L_P/K\) 中不完全分裂，故 B=1，R2 成立。

### 10.2 互反律把 R1' 变成什么

Kummer 互反律给出（忽略一个只依赖 \(\ell,\alpha_P\) 的单位因子，固定后可并入符号）
\[
\left(\frac{\alpha_P}{\mathfrak b}\right)_\ell
=
\left(\frac{\mathfrak b}{\alpha_P}\right)_\ell.
\]
右边只取决于 \(x-\zeta_\ell\) 在 \(\alpha_P=D_{a_P}\) 上方的剩余类。

这正是卡点：辅助失效条件 \(A_\ell(x,P)=0\) 只控制 \(x\bmod q\)（\(q\in W_\ell\)），
而 R1' 需要控制 \(x\bmod\alpha_P\)。两者的模数没有已知包含关系。
所以从 \(A_\ell=0\) 推不出 (R1')。

### 10.3 为什么 Chebotarev 不能替代

Chebotarev 只说明在素数集合中，\(L_P/K\) 非分裂素数密度为正。
R2 需要的是：对某个**具体整数** \(\Phi_\ell(x)\)，其本原素因子中必有一个落在该正密度集合。
这是"多项式值的 Frobenius 支撑"问题，不是渐近分布问题。正密度不能推出单个值的好素因子存在。

### 10.4 已做的直接搜索

对 \(x\le20000\) 先筛出 \(A_\ell(x,P)=0\) 的候选，再尝试用好素数阶条件
\(\operatorname{ord}_q(x)=\ell\) 直接确认 R2：

| ℓ | A=0 候选 | 小 q 已救 | 未决 |
|---:|---:|---:|---:|
| 7 | 1 | 0 | 1（x=5307，偶分支） |
| 11 | 26 | 15 | 11 |
| 13 | 7 | 4 | 3（含 x=53，已由 q=3297113 直接救回） |

未决样例需要分解很大的 \(\Phi_\ell(x)\) 或判定大 \(q\) 的 Kummer 符号；这不改变理论缺口。

### 10.5 可行但尚未完成的路线

要把 R1/R2 变成定理，必须补以下之一：

1. **R1' 的直接计算**：对固定 \(\ell\) 计算 \(\alpha_P=D_{a_P}\) 在 \(K\) 中的分解，
   得到 \(L_P/K\) 的导子与 Artin 符号的有限模数 \(M_\ell\)。若能证明
   \(A_\ell=0\Rightarrow x-\zeta_\ell\) 在 \(M_\ell\) 上的 Artin 符号非平凡，则 R1' 成立。
   当前无法分解 \(\alpha_P\)，这条路线尚未打通。
2. **R2 的逆否形式**：假设 \(\mathfrak b\) 全分裂，推出某个 \(q\in W_\ell\) 见证。
   这要求把"全分裂"转成 \(x\bmod q\) 的限制，仍未做到。
3. **找到反例**：若存在 \(A_\ell=0\) 且所有本原素因子均完全分裂的 \(x\)，R2 为假，
   联合覆盖路线应放弃。小范围未找到，但不是证明。

**当前不能把 R1/R2 记为已证。** R1 的素数模数同余展开见
[S19_R1_CONGRUENCE.md](S19_R1_CONGRUENCE.md)。
