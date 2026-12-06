# A000166 研究项目章程

日期：2026-12-03  
项目：Left to Solve 问题 `oeis-a000166`  
目标：以 AI 辅助方式推进，最终争取平台接受的子步骤或完整证明。

## 1. 项目目标

原题精确目标：

```lean
theorem main :
    numDerangements 4 = 3 ^ 2 ∧
      ∀ n : ℕ, 2 < n →
        (∃ a k : ℕ, 1 < a ∧ 1 < k ∧ numDerangements n = a ^ k) → n = 4
```

平台状态：公开未解猜想，难度 37/100。  
结论来源：孙彻伟 2025-01-09  conjectures that derangement numbers are perfect powers only at `n=4`.

项目不以“写出看起来正确的自然语言证明”为成功标准。成功标准只有：

1. Lean 4 + Mathlib 通过；
2. 平台 CI 接受；
3. 或发现明确反例并通过机器验证；
4. 或产出被平台接受的 notes / step / reduction。

## 2. 当前总体判断

这是公开研究级问题，不是一键可解的简单题。  
当前主线已经从“直接证明原题”调整为“拆成可验证子问题并逐步逼近”。

必须严格区分：

- 已由平台或 Mathlib 验证；
- 数学上已推导但未 Lean 验证；
- 文献已有；
- 数值实验；
- 猜想或开放问题。

所有结论状态记录在 `STATUS.md`。

分支的依赖关系、完成条件和每轮更新规则记录在 [ROADMAP.md](ROADMAP.md)。每轮研究结束后，将实际证明、有限计算或失败路径写入笔记和状态台账，再按证据调整后续任务。

## 3. 工作包

### WP0｜基础设施

- GitHub CLI 已安装；
- 账号 `huapple1` 已登录；
- 仍需确认是否 fork 仓库；
- 仍需确认是否安装 Lean/Mathlib（约 5–10 GB）。

命令：

```powershell
$env:GODEBUG='http2client=0'
gh auth status
gh repo fork lefttosolve2/open-math-agents --clone -- --filter=blob:none
```

### WP1｜证据 ledger

维护 `STATUS.md`，记录：

- 每条结论的状态；
- 数值实验参数；
- 文献出处；
- 反例或失败路径；
- 未决问题。

### WP2｜可形式化子引理

优先目标：

1. `numDerangements 4 = 9`；
2. 奇数索引 2 进赋值：
   \[
   (D_n)_{\{2\}}=(n-1)_{\{2\}};
   \]
3. 余因子恒等式：
   \[
   D_n=(n-1)(D_{n-1}+D_{n-2});
   \]
4. 条件定理：
   \[
   \left(\frac{\operatorname{sf}(D_n)}{p}\right)=-1
   \Rightarrow D_n\text{ 非平方}.
   \]

### WP3｜平方支

当前子族：

\[
n=3v^2+1,\quad v\text{ odd},\quad 3\nmid v.
\]

若 \(D_n\) 是平方，则推得：

\[
D_n=(3vw)^2,\qquad C=D_{n-1}+D_{n-2}=3w^2,
\]

\[
w^2-v^2=n(n-2)\frac{D_{n-3}}3.
\]

目标：

- 控制 \(g=\gcd(v,w)\)；
- 处理 \(g>1\)；
- 完成因子分配矛盾；
- 处理偏移 103 退化类。

### WP4｜P4 与二阶 Kurepa 问题

核心未证命题：

\[
p>3,\ K(p)\equiv1\pmod p
\Longrightarrow
K(p)\not\equiv1+p\pmod{p^2}.
\]

其中

\[
K(p)=\sum_{r=0}^{p-1}r!.
\]

注意：\(p=3\) 是例外，不能写入无条件命题。

P4 等价于排除坏素数的二阶高提升。当前不能证明，必须作为开放子问题处理。

### WP5｜奇素数指数支

需要处理：

- \(\ell\) 奇素数且 \(n\ge2^\ell\)；
- \(\ell\) 奇素数且 \(n<2^\ell\)。

这部分主要还是开放数论障碍。

## 4. 决策门

- 若找到 \(q=1\) 的 \(p>3\) 反例：P4 路线失败，转入 \(g>1\) 因子分配。
- 若找到 P4 文献证明：转入 Lean 形式化。
- 若 P4 无进展但平方条件有进展：优先路线 3。
- 若平方支长期无进展：转做奇素数指数子步骤或平台低难度题。
- 任何结果未通过 Lean/CI，不得提交为证明。

## 5. 平台约束

- 每题最多 3 个 reduction，根级已用满，不能提交新的四级 reduction；
- proof 文件只能包含单 import 与一个 `OMA.solution` 或 `OMA.disproof`；
- 禁止 `sorry`、`axiom`、`native_decide`、额外命令；
- public credit 跟随 GitHub PR 作者。

## 6. 角色分工

AI 负责：

- 文献检索；
- 同余推导；
- 计算实验；
- Lean 草稿；
- 失败路径记录。

人类负责：

- 方向选择；
- 外部审阅；
- 是否提交 PR；
- 是否投入大量算力安装与运行 Lean/Mathlib。

## 7. 当前禁止事项

- 禁止把数值验证写成证明；
- 禁止把未证二阶 Kurepa 命题当定理；
- 禁止提交带 `sorry` 的 proof；
- 禁止声称原题已解决。
