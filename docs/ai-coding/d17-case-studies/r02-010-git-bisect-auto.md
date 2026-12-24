---
title: "git bisect 自动定位回归提交"
description: "实测案例 D17-10：git bisect / 排错；任务书、环境、命令、diff、测试、耗时、成本口径与失败修复（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "case10 · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1"
measured_at: 2026-12-16
sources:
  - "Git bisect 文档 · https://git-scm.com/docs/git-bisect · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
measurement_kind: host-model
host_model_reviewed_at: 2026-12-16
reviewed_in:
---

# git bisect 自动定位回归提交

把「git bisect 自动定位回归提交」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：命令 git bisect reset; git bisect start; git bisect good…；验收以 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 与「1/16 测试通过且命令可复现」为准（核验日期 2026-12-16）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | git bisect / 排错（git bisect 自动定位回归提交） · 记录 D17-new-010 |
| 主题焦点 | 实测案例 D17-10：git bisect / 排错；任务书、环境、命令、diff、测试、耗时、成本口径与失败修复 · 记录 D17-new-010 |
| 关键参数/锚点 | 命令 git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py；diff +1/-1，6 行文件 · 记录 D17-new-010 |
| 寄存器/事实/环境 | 环境：gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；OS Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · 记录 D17-new-010 |
| 主验证命令 | `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` · 记录 D17-new-010 |
| 验收指标 | 1/16 测试通过且命令可复现 · 记录 D17-new-010 |
| 适用版本/核验日期 | 实测日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；核验日期：2026-12-16 · 记录 D17-new-010 |

## 方法要点（8 条）

1. **目标与边界。** 处理「git bisect 自动定位回归提交」时先把「实测案例 D17-10：git bisect / 排错；任务书、环境、命令…」的完成定义写清：1/16 测试通过且命令可复现；范围之外的优化另开任务。在 git bisect / 排错（git bisect… 上执行前先固定版本与基线：命令 git bisect reset; git bisect start; git…，并在任务卡写明退出条件与回滚方式。若过程涉及 HEAD 期望 32 实得 39，缺陷注入在 16… 或只记录成功而不记录失败尝试与修复证据，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 Git bisect 文档的版本/章节或访问记录，以及环境：gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。与本页无关的内容如与本例无关的整份编译日志与历史会话应裁剪或摘要成带路径的索引；长材料只保留与「实测案例 D17-10：git bisect / 排错；任务书…」直接相关的片段。这些输入共同服务于 git bisect / 排错（git bisect…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准。
3. **事实与参数。** 本页涉及的事实字段包括命令 git bisect reset; git bisect start; git… 与环境：gcc (Debian 8.3.0-6) 8.3.0；Python…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本实测日期 2026-12-16；gcc (Debian… 与复查日期，不把某一时点信息当永久结论（记录 D17-new-010）。把「实测案例 D17-10：git bisect / 排错…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 建立基线，再完成「实测案例 D17-10：git bisect / 排错；任务书、环境…」的最小改动，每一步运行 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「git bisect 自动定位回归提交」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「git bisect / 排错的最小可复现实验与验…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「git bisect 自动定位回归提交」的验收要把 :100644 100644 542c47eb9065a447f7bbfa77e50fad3… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入命令输出、diff 摘要、测试计数与耗时 409.98…。复验时对照修复后 1/16 通过，耗时 409.98 ms；改动 +1/-1 行；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「git bisect 自动定位回归提交」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 HEAD 期望 32 实得 39，缺陷注入在 16 个提交中的… 与只记录成功而不记录失败尝试与修复证据：前者影响功能正确性，后者影响可追溯性与验收有效性。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「实测案例 D17-10：git bisect / 排错…」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「git bisect 自动定位回归提交」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「实测案例 D17-10：git bisect /…」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：实测代码与日志保留在本地临时目录，不含密钥与客户数据；案例可脱敏后复用；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D17-new-010）。成本口径同步记录：token 估算输入 89、输出 150，折算 \$0.000207（口径见页内）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D17-new-010）。
8. **复盘与迁移。** 复盘「实测案例 D17-10：git bisect / 排错…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 与关键样例，对比修复后 1/16 通过，耗时 409.98 ms；改动 +1/-1… 是否退化，再决定是否迁移并更新来源日期。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「git bisect / 排错的最小可复现实验与验…」时直接复用而不是重新摸索。

## 实测记录与可复现数据

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | git bisect 自动定位回归提交；git bisect / 排错；目标：自动 bisect 以 HEAD~15 为 good、HEAD 为 bad 运行，4 步内锁定首个 bad commit 为 commit 11，较线性减少 12 次测试运行。· D17-10 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；opencode 工作区会话（DeepSeek V4.1 Flash） · D17-10 |
| 完整命令与关键 diff | `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py`；diff 变更 +1/-1 行（hunks=1），涉及文件行数 6 · D17-10 |
| 改动行数与文件 | 新增 1 行、删除 1 行；前置 1 行→后置 1 行 · D17-10 |
| 测试/编译结果 | 修复前 0/16 通过（rc=1）；修复后 1/16 通过（rc=0）；输出：bisect run success · D17-10 |
| 耗时 | 修复前 26.25 ms；修复后 383.73 ms；合计 409.98 ms（本机实测） · D17-10 |
| Token/费用口径 | 输入估算 89 token、输出估算 150 token，折算 \$0.000207；口径：输入按提示字符/4、输出按生成字符/4 估算 token；费用按示例单价 0.30/1.20 美元每百万 token 折算，仅作口径对比，不代表实际账单 · D17-10 |
| 失败与修复过程 | 失败：HEAD 期望 32 实得 39，缺陷注入在 16 个提交中的 commit 11；肉眼线性比对需最多 16 次运行。修复：自动 bisect 以 HEAD~15 为 good、HEAD 为 bad 运行，4 步内锁定首个 bad commit 为 commit 11，较线性减少 12 次测试运行。· D17-10 |
| 适用边界 | 本机复现数据可重跑；硬件相关项仅为主机模型/静态检查验证，未声明已上真实目标板 · D17-10 |

## 落地模板

```bash
#  示例（git bisect 自动定位回归提交）
git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py
git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py
```

- 以上命令/模板针对 git bisect / 排错（git bisect…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D17-new-010）。
- 执行顺序建议（记录 D17-new-010）：先核对 Git bisect 文档的版本/章节，再运行 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D17-new-010）。

## 风险与证据矩阵

| 检查维度 | 「git bisect 自动定位回归提交」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 Git bisect 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 HEAD 期望 32 实得 39，缺陷注入在… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「git bisect 自动定位回归提交」中把「实测案例 D17-10：git bisect /…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 并通过 1/16 测试通过且命令可复现”，同时留档输出与未覆盖边界。
2. **误区：** 处理「git bisect 自动定位回归提交」时忽略 HEAD 期望 32 实得 39，缺陷注入在 16… 的触发条件，只按顺利路径测试；**纠正：** 为「git bisect 自动定位回归提交」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「git bisect 自动定位回归提交」时引用未标版本的二手资料或模型自造参数，替代 Git bisect 文档；**纠正：** 回到「git bisect 自动定位回归提交」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「git bisect 自动定位回归提交」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「git bisect 自动定位回归提交」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「git bisect 自动定位回归提交」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 git bisect / 排错（git bisect…）；**纠正：** 为「git bisect 自动定位回归提交」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「git bisect 自动定位回归提交」的范围、禁止项与完成定义
- [ ] 已核对「git bisect 自动定位回归提交」所用 Git bisect 文档的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「git bisect 自动定位回归提交」关键参数命令 git bisect reset; git… 与 git bisect / 排错（git bisect 自动定位回归提交） 实际版本一致
- [ ] 已运行「git bisect 自动定位回归提交」的 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 并保存输出、退出码或波形/日志证据
- [ ] 已为「git bisect 自动定位回归提交」的 HEAD 期望 32 实得 39，缺陷注入在… 准备失败注入或反例检查
- [ ] 已确认「git bisect 自动定位回归提交」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「git bisect 自动定位回归提交」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「git bisect 自动定位回归提交」与相关页面互链并在团队模板/记录中归档

## 关联阅读

- 配套深化页：[r02-deepen-009-minimal-log-repro.md](r02-deepen-009-minimal-log-repro.md)
- 同模块关联：[r02-001-esp32-gpio-debounce.md](r02-001-esp32-gpio-debounce.md)（记录 D17-new-010）
- 跨模块阅读 D19：[r02-001-evalset-design.md](../d19-evaluation-improvement/r02-001-evalset-design.md)（记录 D17-new-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-new-010）

## 资料来源

以下来源用于「git bisect 自动定位回归提交」口径核对（记录 D17-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- Git bisect 文档：[https://git-scm.com/docs/git-bisect](https://git-scm.com/docs/git-bisect)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-new-010）

---

## 主机模型实测复核记录（D17-10，r02-010-git-bisect-auto.md）

> **主机模型实测（host-model，非开发板实测）**：本页全部数据来自本机主机模型实验（`case10` / `D17-10`），不是 ESP32-S3、STM32 或其他目标板上板实测；不得将本页结果当作上板波形、寄存器读回或电气验证结论。

| 复核字段 | 复核结果（2026-12-16） |
| --- | --- |
| 记录编号与页面 | D17-10 · `d17-case-studies/r02-010-git-bisect-auto.md` · 实验目录 `/tmp/opencode/ai_r02_cases/case10`（原始记录 `/tmp/opencode/ai_r02/cases_measured.json`） |
| measurement_kind | `host-model`（本轮补写至 frontmatter，并加 `host-model` 标签） |
| 环境补全 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU：Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM：8172352 kB；gcc：gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型会话：opencode 工作区（DeepSeek V4.1 Flash） |
| 原始字段完整性（r02-010-git-bisect-auto.md） | case_env=有；measured_at=有；命令=有；diff=有；测试=有；耗时=有；token/费用口径=有；失败与修复=有（全部齐全） |
| 记录一致性核对 | 修复后测试：页内 1/16，原始记录 1/16（一致）；diff：页内 +1/-1，原始记录 +1/-1（一致）；耗时：页内 409.98 ms，原始记录 409.98 ms（一致） |
| 可复现性 | 命令：`git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py`；在 `/tmp/opencode/ai_r02_cases/case10` 可重跑；失败现象：HEAD 期望 32 实得 39，缺陷注入在 16 个提交中的 commit 11；肉眼线性比对需最多 16 次运行。；修复：自动 bisect 以 HEAD~15 为 good、HEAD 为 bad 运行，4 步内锁定首个 bad commit 为 commit 11，较线性减少 12 次测试运行。|
| 结论 | 该页保留原始实测数值与 URL，仅补全 `measurement_kind: host-model`、环境（CPU/RAM/模型会话）与复核记录；不得冒充嵌入式上板实测。|

> 复核页标识：r02-010-git-bisect-auto.md（D17-10）；如后续升级模型/工具或更换主机，请重跑 `git bisect reset; git bisect start; git bisect good HEAD~15; git bisect bad HEAD; git bisect run python3 check.py` 并更新本页日期与数值。

---

**上一篇**：[Cortex-M HardFault CFSR/HFSR 解码](./r02-009-hardfault-cfsr-hfsr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化实测：ESP32-S3 I2C 传感器写重试状态机——失败注入与复现记录](./r02-deepen-001-esp32-i2c-retry.md)
