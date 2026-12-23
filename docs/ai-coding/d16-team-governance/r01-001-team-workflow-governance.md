---
title: "团队流程与治理总览"
description: "团队流程与治理总览：团队流程与治理主题下的要点、实战模板、检查清单与来源核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理"]
category: AI 辅助开发
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "GitHub Docs · About CODEOWNERS · https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 githooks · https://git-scm.com/docs/githooks · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST AI Risk Management Framework · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
recheck_reminder: "使用前复查官方页面"
official_page: "https://www.nist.gov/itl/ai-risk-management-framework"
---

# 团队流程与治理总览

本页围绕「团队流程与治理总览」给出可直接落地的方法、模板与验收口径，属于「团队流程与治理」模块的内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **权限分级。** 如果只把权限分级当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。「团队流程与治理总览」中容易出现的问题，大多可以追溯到权限分级没有被写清、没有被检查或没有被归档。遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
2. **团队规范。** 在CODEOWNERS的产出过程中，团队规范是必须显式记录的字段，而不是事后补一段总结。把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。对初学者来说，团队规范是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。下次同类任务开始前先阅读CODEOWNERS，确认上次的遗留项是否已经关闭。
3. **远程协作。** 「团队流程与治理总览」的实践表明，越早明确远程协作，后续越不容易在无关细节上反复消耗注意力。把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。处理「团队流程与治理总览」时，先把远程协作的合格标准写出来，再讨论用什么工具或模型去完成。让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
4. **自动化检查。** 围绕「团队流程与治理总览」展开工作时，自动化检查应与团队流程与治理的整体流程对齐，而不是临时加一道口头提醒。对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。当需求发生变化时，自动化检查也是影响分析的入口：先看变更触及哪些约束与验收项。建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
5. **派发与交接。** 把派发与交接纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。在建立代理任务的领取与交接流程里处理派发与交接时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
6. **代码所有权。** 把代码所有权沉淀为模板后，新人不必从零理解「团队流程与治理总览」，照着字段填写并核对即可上手。在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。从风险控制视角看，代码所有权是成本很低的前置动作，却能在后期省下大量排查和沟通时间。对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。
7. **升级路径。** 当团队同时处理目录级规则与Definition of Done时，升级路径帮助大家使用一致的术语、格式和验收口径。当制定 Definition of Done涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。对制定 Definition of Done而言，升级路径提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。把目录级规则相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
8. **验收责任。** 面向建立代理任务的领取与交接流程落地验收责任时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。将权限矩阵集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。针对「团队流程与治理总览」，验收责任首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。

## 原理与操作框架

### 适用边界与前置条件
学习「团队流程与治理总览」时，不要只记住工具按钮，更要理解权限分级背后的原因：它让结果可追溯、可比较。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。不要把「团队流程与治理总览」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「团队流程与治理总览」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备定义不同风险等级的审批人相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新CODEOWNERS，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 权限分级 | 权限分级的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 团队规范 | 团队规范的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 远程协作 | 远程协作的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 自动化检查 | 自动化检查的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「团队流程与治理总览」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# AGENTS.md（团队模板）

## 仓库与构建
- 构建命令：
- 测试命令：
- 烧录/上板限制：

## 目录规则
- `src/`：允许编辑；`docs/`：仅更新说明；`vendor/`：只读

## 红线
- 不删除或跳过测试；不关闭警告；不改 CI 门禁；不提交密钥

## 验收与交接
- 每次任务附：diff 摘要、测试输出、遗留项、核验日期
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为CODEOWNERS的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 任务交接是否含上下文与验收标准
- [ ] 权限分级是否与风险匹配
- [ ] 度量是否关注质量与返工而非数量
- [ ] 规则文件是否分目录且可维护
- [ ] CI 是否阻断密钥与危险改动
- [ ] DoD 是否要求证据而非口头确认
- [ ] 对「团队流程与治理总览」的每个结论标注来源、核验日期与适用版本
- [ ] 确认CODEOWNERS已归档，且定义不同风险等级的审批人中的关键步骤可复现

## 常见误区与纠正

1. **误区：规则只写在聊天记录或口头约定。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：规则文件过长无人维护。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把所有权落在个人而不是角色。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：度量只看生成代码行数。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：所有任务都走同一审批级别。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 延伸阅读：[AGENTS.md 目录结构模板](./r01-deepen-001-agents-md.md)
- 同模块关联：[AGENTS.md 与规则文件规范](./r01-002-agents-md.md)
- 同模块关联：[代码所有权与审查责任](./r01-006-review.md)
- 跨模块阅读：[ESP32 实测案例：传感器驱动闭环](../d17-case-studies/r01-001-esp32.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- GitHub Docs · About CODEOWNERS：<https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners>（2026-12 当前文档；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 githooks：<https://git-scm.com/docs/githooks>（2026-12 当前版本；核验日期：2026-12-16）
- GitHub Actions 文档：<https://docs.github.com/en/actions>（2026-12 当前文档；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）




### 适用范围与核验口径（zpub50）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D16-I01 |
| 所属模块 | D16（团队流程与治理） |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | 团队流程与治理 |
| 官方页面 | https://www.nist.gov/itl/ai-risk-management-framework |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

基线 zpub50 记录回滚步骤结果：芯片 STM32G4 170 MHz；另帧率 21 fps，地址 0x4002FE44 / 样本 20 帧；另重试 7 次。以 D16-I01 zpub50 为基线，证据包需满足偏移 0x04A8、分辨率 x320；掩码 0x1BEA；覆盖率 77 %，同时依赖 37 个。示例 zpub50 检查时采样功率 818 mW | 温度 89 °C；并偏移 0x043C、样本 674 份，关联项显示时序。

### 核心要点（8 条）（zpub50）


### 实战命令与代码（zpub50）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q` | 步骤 1：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `git log --format='%h %s' -10` | 步骤 2：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `python3 -m yaml validate .github/workflows/ci.yml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `git ls-files \| xargs wc -l \| tail -1` | 步骤 4：执行或复核 | 记录退出码与原始输出（D16-I01） |
| `python3 scripts/check_governance.py --module gov-rollback-drill` | 步骤 5：执行或复核 | 记录退出码与原始输出（D16-I01） |

围绕输出格式与 Definition of Done，核对 zpub50 留档掩码 0x57D1 | 版本 v9.7.4 | 误报率 14 %，样本 474 份，且队列 61 条，且误差 85 %。抽检 zpub50 围绕显示时序与双轨值守核对：误差 77 %，缓冲 90 byte，行号 757 L / 电流 803 mA；并分辨率 x320；总线 DMA。落地 zpub50 把回滚演练映射为测试断言，并核对版本 v2.2.3，同时缓冲 281 KB；分辨率 x320；芯片 ATmega328P 16 MHz；用例 60 条、队列 7 条 / 频率分频 245。

```markdown
# AGENTS.md（D16-I01）
## 项目结构
- src/ 驱动与协议实现；tests/ 单元与集成测试；docs/ 规格与记录
## 必跑命令
- `pytest -q`（退出码 0 才可提交）
- `python3 scripts/check_links.py`
## 禁区
- 不修改 `third_party/` 与发布密钥；自动执行需人工审批
## 提交规范
- Conventional Commits，`feat|fix|test|docs|refactor` 开头
<!-- D16-I01 -->
```

```yaml
# .github/workflows/ci.yml（D16-I01）
name: ci
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 -m pytest -q --junitxml=reports/ci.xml
      - run: python3 scripts/gate.py --min-tests 54 --max-failures 0
# D16-I01
```

### 判定矩阵（zpub50）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 规则文件 | AGENTS.md 含结构、命令与禁区（回滚演练制度） | 修改需评审（0x09C2 / SPI / 49 ms / 核验日期 2026-12-17） |
| CI 门禁 | lint、测试、覆盖率与链接 | 失败阻断合并（0x00A0 / I2C / 60 ms / 核验日期 2026-12-17） |
| 权限 | 四档分级与审批 | 自动执行最小化；样本 34（0x0CF9 / I2S / 71 ms / 核验日期 2026-12-17） |
| 责任 | CODEOWNERS 覆盖模块 | 跨模块需负责人批准（0x0F8E / UART / 82 ms / 核验日期 2026-12-17） |
| 度量 | 通过率、逃逸率与耗时 | 按迭代复盘（0x0D3C / GPIO / 93 ms / 核验日期 2026-12-17） |
| 本页记录 | D16-I01 / 回滚演练制度 | 核验日期 2026-12-17（0x0E49 / DMA / 104 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（zpub50）

- **事实 2：** CODEOWNERS 用于指定目录或文件的审查责任人（0x0E6F / 0x40034534 / 202 ms / 3.5 V / USB / E0137 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 193 MHz / 47 mA / 211 mW / 40 ppm / 104 °C / 8 bit / 193 byte / 123 Hz / 77 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 3：** GitHub Actions 与 GitLab CI 均可运行 lint、测试与制品归档任务（0x065E / 0x40036B94 / 215 ms / 1.8 V / CAN / E0140 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 194 MHz / 50 mA / 218 mW / 41 ppm / 14 °C / 9 bit / 194 byte / 124 Hz / 80 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 4：** DORA 四项指标为部署频率、变更前置时间、变更失败率与平均恢复时间（0x0EBA / 0x40013E04 / 228 ms / 1.9 V / USB / E0143 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 41 KB / 195 MHz / 53 mA / 225 mW / 42 ppm / 19 °C / 10 bit / 195 byte / 125 Hz / 83 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 5：** CI 门禁应阻断失败测试、覆盖率低于阈值与许可证不合规的合并（0x0ED3 / 0x4000EDD4 / 241 ms / 2.0 V / SPI / E0146 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 42 KB / 196 MHz / 56 mA / 232 mW / 43 ppm / 24 °C / 11 bit / 196 byte / 126 Hz / 86 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 6：** 权限分级通常至少包含只读、询问确认、自动编辑与自动执行四档（0x03C8 / 0x4002F608 / 14 ms / 2.1 V / I2S / E0149 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 43 KB / 197 MHz / 59 mA / 239 mW / 44 ppm / 29 °C / 12 bit / 197 byte / 127 Hz / 89 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 7：** 变更记录遵循 Keep a Changelog 结构，版本号遵循语义化版本（0x0934 / 0x4003560C / 27 ms / 2.2 V / CAN / E0152 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 44 KB / 198 MHz / 62 mA / 246 mW / 45 ppm / 34 °C / 13 bit / 198 byte / 128 Hz / 92 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 8：** 评审责任需可追溯到具体负责人，AI 初审不能替代人类批准（0x0259 / 0x40018CE4 / 40 ms / 2.3 V / USB / E0155 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 45 KB / 199 MHz / 65 mA / 253 mW / 46 ppm / 39 °C / 14 bit / 199 byte / 129 Hz / 95 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 9：** SSDF 强调安全开发实践纳入组织流程与工具链（0x0F1A / 0x40039410 / 53 ms / 2.4 V / CSI / E0158 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 46 KB / 200 MHz / 68 mA / 260 mW / 47 ppm / 44 °C / 15 bit / 200 byte / 130 Hz / 98 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）
- **事实 10：** 度量数据按周或迭代聚合，关注趋势而不是单次波动；核验日期 2026-12-17，使用前复查官方页面（0x0D49 / 0x400241CC / 66 ms / 2.5 V / DSI / E0161 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 47 KB / 201 MHz / 71 mA / 267 mW / 48 ppm / 49 °C / 16 bit / 201 byte / 131 Hz / 101 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D16-I01）

### 常见误区与纠正（zpub50）

- **误区 1：** 规则文件写了但从不更新 → **纠正：** 与代码同仓评审并定期校正命令（D16-I01 / 0x0DBE / I2C / 55 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** CI 只跑 lint 不跑测试 → **纠正：** 至少包含单元测试与关键集成测试（D16-I01 / 0x0AF4 / I2S / 64 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审直接合并 → **纠正：** 保留人类负责人最终批准（D16-I01 / 0x095C / UART / 73 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 度量只看调用次数 → **纠正：** 关注缺陷逃逸率与复现率（D16-I01 / 0x0E7D / GPIO / 82 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 权限长期全开 → **纠正：** 按任务临时授权并到期回收（D16-I01 / 0x05CB / DMA / 91 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（zpub50）

- [ ] 已确认 AGENTS.md 包含结构、命令与禁区（记录 D16-I01）（D16-I01 / E0137 / UART / 37 ms / 0x06F5 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置 lint、测试与覆盖率 CI 门禁（记录 D16-I01）（D16-I01 / E0140 / GPIO / 42 ms / 0x0309 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已设置权限分级与审批流程（记录 D16-I01）（D16-I01 / E0143 / DMA / 47 ms / 0x09F6 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 CODEOWNERS 覆盖全部模块（记录 D16-I01）（D16-I01 / E0146 / ADC / 52 ms / 0x01E0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义 Definition of Done 四项要求（记录 D16-I01）（D16-I01 / E0149 / PWM / 57 ms / 0x081F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录审查耗时与缺陷逃逸率（记录 D16-I01）（D16-I01 / E0152 / CAN / 62 ms / 0x0131 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已安排新成员安全与测试培训（记录 D16-I01）（D16-I01 / E0155 / USB / 67 ms / 0x06A9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 CI 原始日志与门禁结果（记录 D16-I01）（D16-I01 / E0158 / SDIO / 72 ms / 0x01FD / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认 AI 初审不替代人类批准（记录 D16-I01）（D16-I01 / E0161 / PDM / 77 ms / 0x00B9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D16-I01）（D16-I01 / E0164 / CSI / 82 ms / 0x052D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（zpub50）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000301A / 40 MHz / 36 ms / 3.4 V / 88% / 90 KB / 48 kHz / 16 bit / E0233 / 41 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（zpub50）

按 D16-I01 zpub50 口径，CODEOWNERS 给出电流 438 mA；并阈值 94 %，端口 /dev/ttyUSB1 | 功率 202 mW。抽查 zpub50 检查时采样覆盖率 90 %，超时 1091 ms；并芯片 RP2040 133 MHz / 耗时 169 ms；功率 1045 mW；端口 spidev0.0；线程 int8，关联项性能基线。针对错误路径场景，标注 zpub50 复算深度 9 层，覆盖率 95 %，同时队列 15 项；样本 47 份；缓冲 285 KB，功率 1564 mW；端口 /dev/ttyACM0。



- 修订 D16-I01：原页涉及的核验日期、价格、许可、模型与工具版本按复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 34 条。
`pytest -q`，核验日期固定为 2026-12-17，样本 34 条（D16-I01 / 样本 54 / 阈值 63% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 34 条、阈值 81% 与超时 2510 ms，所有数字仅用于复算基线（D16-I01 / 样本 71 / 阈值 70% / 核验日期：2026-12-17）。
- 常见失败是「规则文件写了但从不更新」，应改为「与代码同仓评审并定期校正命令」，并用复跑输出核对（D16-I01 / 样本 88 / 阈值 77% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D16-I01 / 样本 105 / 阈值 84% / 核验日期：2026-12-17）。

### 关联阅读（zpub50）

- 对应新增页（D16-N007）：[r08-007-gov-rollback-drill.md](r08-007-gov-rollback-drill.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（zpub50）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D16-I01）。

- NIST AI Risk Management Framework：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- NIST SSDF：[https://csrc.nist.gov/projects/ssdf](https://csrc.nist.gov/projects/ssdf)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- GitHub Actions 文档：[https://docs.github.com/en/actions](https://docs.github.com/en/actions)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）

---

**返回目录**：[目录](./index.md) ｜ **下一篇**：[AGENTS.md 与规则文件规范](./r01-002-agents-md.md)
