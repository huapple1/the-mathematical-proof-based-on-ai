# R1 的素数模数同余形式

日期：2026-12-14。本文把 [S19_RESCUE_LEMMA.md](S19_RESCUE_LEMMA.md) 中抽象的
Kummer 符号 R1 改写成有限域上的幂剩余同余。

## 1. R1 的抽象形式

固定 \(\ell\ge7\) 与分支 \(P\)，令
\[
K=\mathbb Q(\zeta_\ell),\qquad \alpha=D_{a_P},\qquad L=K(\alpha^{1/\ell}).
\]
设 \(\mathfrak b\) 是 \((x-\zeta_\ell)\subset\mathcal O_K\) 的本原部分。R1 的一个充分形式是
\[
\left(\frac{\alpha}{\mathfrak b}\right)_\ell\ne1. \tag{1}
\]

## 2. 展开为素数同余

把 \(\alpha\in\mathbb Z\) 分解为
\[
\alpha=\prod_r r^{e_r}.
\]
由 ℓ 次幂剩余符号的乘法性，
\[
\left(\frac{\alpha}{\mathfrak b}\right)_\ell
=
\prod_{r\mid\alpha}
\left(\frac{r}{\mathfrak b}\right)_\ell^{e_r}. \tag{2}
\]

对 \(r\neq\ell\)，设 \(f_r=\operatorname{ord}_\ell(r)\)，即 \(r\) 在 \(K=\mathbb Q(\zeta_\ell)\) 中的剩余次数，
取 \(K\) 中 \(r\) 上方的素理想 \(\mathfrak r\)，则
\[
\mathcal O_K/\mathfrak r\simeq \mathbb F_{r^{f_r}},
\qquad
\zeta_\ell\bmod\mathfrak r=\eta_{\mathfrak r},
\]
其中 \(\eta_{\mathfrak r}\) 是 \(\mathbb F_{r^{f_r}}\) 中的本原 \(\ell\) 次单位根。

在本原部分 \((x-\zeta_\ell)\) 中，素理想上方的局部数据由
\[
x-\eta_{\mathfrak r}\in\mathbb F_{r^{f_r}}
\]
给出。因此每个局部因子可写成有限域幂剩余符号
\[
\chi_{r,\mathfrak r}(x)
:=
\left(x-\eta_{\mathfrak r}\right)^{(r^{f_r}-1)/\ell}
\in\mu_\ell\subset\mathbb F_{r^{f_r}}^\times. \tag{3}
\]

忽略非本原部分 \((x-1)\) 与 \(\ell\) 的可控修正后，(1)(2) 可写成

\[
\boxed{
\prod_{r\mid\alpha}
\prod_{\mathfrak r\mid r}
\chi_{r,\mathfrak r}(x)^{e_r}
\ne1
} \tag{R1-cong}
\]

这就是 R1 的素数模数同余形式。

当 \(r\equiv1\pmod\ell\) 且 \(r\) 在 \(K\) 中完全分裂时，\(f_r=1\)，\(\eta_{\mathfrak r}\in\mathbb F_r\)
就是模 \(r\) 的普通本原 \(\ell\) 次单位根，(3) 退化为
\[
\chi_{r,\eta}(x)=(x-\eta)^{(r-1)/\ell}\bmod r. \tag{4}
\]
此时 R1-cong 完全是一组模素数 \(r\) 的幂剩余判定。

## 3. 需要注意的修正项

严格证明需要处理：

1. \(r=\ell\) 的分歧部分；
2. 非本原素因子 \((x-1)\) 对 \((x-\zeta_\ell)\) 的贡献；
3. ℓ 次互反律中的单位因子（只依赖 \(\ell,\alpha\)，可固定后并入乘积）。

这些都不改变"有限域幂剩余符号"的本质。本文先给出同余形式，完整证明必须把修正项写进乘积。

## 4. ℓ=11 的具体同余数据

对 \(\ell=11\)，偶/奇分支的 \(\alpha=D_{a_P}\) 都有小素因子
\[
r=727,\qquad 727\equiv1\pmod{11},\qquad v_{727}(\alpha)=1.
\]
所以 \(r=727\) 在 \(K=\mathbb Q(\zeta_{11})\) 中完全分裂，模 727 有 10 个本原 11 次单位根。
记
\[
C_{727}(x)=1
\iff
\exists\,\eta\in\mathbb F_{727},\ \eta^{11}=1,\ \eta\ne1,\ 
(x-\eta)^{66}\not\equiv1\pmod{727}.
\]
即 \(x-\eta\) 是模 727 的 11 次非剩余。

对 \(x\le20000\) 中所有辅助见证全失效的候选检查：

| 分支 | A=0 候选数 | 满足 \(C_{727}(x)\) |
|---|---:|---:|
| 偶 \(A=0\) | 7 | 7 |
| 奇 \(A\ge1\) | 19 | 19 |

这说明在 ℓ=11 的这些候选上，727 这个局部因子确实非平凡；
若其它 \(r\mid\alpha\) 的贡献不同时抵消，R1 就成立。

## 5. 这离证明还差什么

R1-cong 是乘积判定。即使某个 \(r=727\) 的因子非平凡，别的 \(r\mid\alpha\) 也可能抵消。
要把同余形式变成完整 R1，必须：

1. 完成 \(\alpha=D_{a_P}\) 的素因子分解（或至少模 \(\ell\) 的赋值向量）；
2. 计算单位修正与非本原部分贡献；
3. 证明乘积整体非平凡，而不仅是某一个局部因子非平凡。

此外，\(A_\ell(x,P)=0\) 给出的是 \(x\bmod W_\ell\)，要推出 R1-cong 还需要把
\(x\bmod W_\ell\) 与 \(x\bmod r\) 的有限域条件连接起来。

## 6. 复现

```bash
python scripts/s19_galois_character.py --self-check
python scripts/s19_combined_witness.py --self-check
```
