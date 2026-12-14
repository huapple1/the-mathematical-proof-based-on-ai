# 19 分支：本原素因子 + 辅助素数联合覆盖

日期：2026-12-14。脚本 `scripts/s19_combined_witness.py`，
数据 `data/s19_combined_witness.json`。

## 0. 结论

- 本原素因子路线单独失败（反例 ℓ=7, Y=44, q=127，见
  [S19_PRIMITIVE_WITNESS.md](S19_PRIMITIVE_WITNESS.md) §7）。
- 该反例被辅助见证集救回：对 x=2，ℓ=7，辅助集 {1429,2269,337,29} 全部可用。
- 对 \(x\le500\)、ℓ=7,11,13 做联合搜索，没有发现确定未被覆盖的状态
  （definite_uncovered=0）。这只是 COMP 搜索，不是证明。

## 1. 联合模型

残余形状按奇偶写成：

\[
\begin{aligned}
A=0\ (n\text{ 偶}):&\quad Y=11x,\quad n-1=(a_e-1)x^\ell,\quad x\text{ 奇},\\
A\ge1\ (n\text{ 奇}):&\quad Y=22x,\quad n-1=(a_o-1)x^\ell,
\end{aligned}
\]
其中
\[
a_e=9\cdot11^{\ell-1}+1,\qquad a_o=9\cdot2^\ell11^{\ell-1}+1.
\]

两类见证：

1. **本原素因子**：\(q\mid x^\ell-1\)，\(\operatorname{ord}_q(x)=\ell\)。它保证 \(q\nmid Y\)，
   见证状态由固定整数 \(D_{a_e}\) 或 \(D_{a_o}\) 的 ℓ 次幂剩余符号决定。
2. **辅助素数**：取 [S19_FINITE_STATE.md](S19_FINITE_STATE.md) 的见证集。它只在
   \(q\nmid Y\) 时可用；若 \(q\mid Y\)，该素数可被吸收进 \(G\) 而失效。

联合覆盖规则：状态 \((x,\text{parity})\) 被覆盖，当且仅当上述两类中至少有一个可用见证。

## 2. 反例被救回

ℓ=7、奇分支、\(x=Y/22=2\)：

- 本原素因子只有 \(q=127\)，且为失败素数；
- 四个辅助素数 1429、2269、337、29 都不整除 \(Y=44\)，且都给出非剩余见证。

所以“本原素因子失败”不等于“候选存活”。

## 3. 小范围搜索

参数：`--xmax 500`，辅助见证取 `data/s19_finite_state.json` 的对应切片；
本原素因子失败集取 `data/s19_galois_character.json`（\(q<10^5\)）。

| ℓ | 状态数 | 已覆盖 | 确定未覆盖 |
|---:|---:|---:|---:|
| 7 | 498 | 498 | 0 |
| 11 | 498 | 498 | 0 |
| 13 | 498 | 497 | 0 |

ℓ=13 有 1 个状态（\(x=53\)，奇分支）最初只由 \(q>10^5\) 的本原素因子潜在覆盖。
直接计算后，\(q_1=3\,297\,113\) 满足
\(D_{a_o}\equiv1\,872\,467\pmod{q_1}\) 且为 13 次非剩余，因此该状态实际被覆盖；
详见 [S19_RESCUE_LEMMA.md](S19_RESCUE_LEMMA.md) §6。

## 4. 边界

- 搜索只到 \(x\le500\)，不是全称证明。
- 大本原素因子 \(q>10^5\) 的见证状态未分类；脚本采取保守处理，不当作见证。
- 辅助见证集来自无 \(G\) 形状；含 \(G\) 时脚本逐项检查 \(q\mid Y\)，这部分是可靠的。
- 无 Lean 验证；原题仍未解决。

## 5. 下一步

全称覆盖目前只能写成条件定理，见
[S19_COMBINED_COVERAGE_PROOF.md](S19_COMBINED_COVERAGE_PROOF.md)。仍需解决：

1. 大 \(q\) 下固定整数 \(D_a\) 的 ℓ 次幂剩余符号快速判定；
2. 证明若所有辅助见证都被 \(Y\) 吸收，则本原素因子中必有可用见证；
3. 或找到联合覆盖的反例，从而放弃这条分支。

## 6. 复现

```bash
python scripts/s19_combined_witness.py --self-check
python scripts/s19_combined_witness.py --ells 7,11,13 --xmax 500 \
  --out data/s19_combined_witness.json
```
