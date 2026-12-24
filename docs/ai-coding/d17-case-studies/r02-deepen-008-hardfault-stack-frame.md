---
title: "深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录"
description: "实测案例 D17-18 的深化记录：HardFault / 栈帧；补充失败注入、边界用例、复现步骤与费用口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d17", "实测案例库", "实测案例", "host-model"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
case_env: "case18 · Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · gcc (Debian 8.3.0-6) 8.3.0 · Python 3.7.3 · Node v24.14.1"
measured_at: 2026-12-16
sources:
  - "ARMv7-M Architecture Reference Manual · https://developer.arm.com/documentation/ddi0403/latest/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
measurement_kind: host-model
host_model_reviewed_at: 2026-12-16
reviewed_in:
---

# 深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录

面对「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」，更可靠的做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「实测案例 D17-18 的深化记录：HardFault / 栈帧；补充失败注入、边界用例…」展开。本页锚点：命令 python3 test_frame.py；diff +2/-0，33 行文件；验收以 `python3 test_frame.py` 与「3/3 测试通过且命令可复现」为准（核验日期 2026-12-16）。

## 输入与约束锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | HardFault / 栈帧（HardFault 异常栈帧重建与 Thumb 位校验） · 记录 D17-deepen-008 |
| 主题焦点 | 实测案例 D17-18 的深化记录：HardFault / 栈帧；补充失败注入、边界用例、复现步骤与费用口径 · 记录 D17-deepen-008 |
| 关键参数/锚点 | 命令 python3 test_frame.py；diff +2/-0，33 行文件 · 记录 D17-deepen-008 |
| 寄存器/事实/环境 | 环境：gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；OS Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12 · 记录 D17-deepen-008 |
| 主验证命令 | `python3 test_frame.py` · 记录 D17-deepen-008 |
| 验收指标 | 3/3 测试通过且命令可复现 · 记录 D17-deepen-008 |
| 适用版本/核验日期 | 实测日期 2026-12-16；gcc (Debian 8.3.0-6) 8.3.0；核验日期：2026-12-16 · 记录 D17-deepen-008 |

## 核心结论

1. **目标与边界。** 处理「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」时先把「实测案例 D17-18 的深化记录：HardFault / 栈帧…」的完成定义写清：3/3 测试通过且命令可复现；范围之外的优化另开任务。在 HardFault / 栈帧（HardFault 异常栈帧重建与… 上执行前先固定版本与基线：命令 python3 test_frame.py；diff +2/-0，33 行文件，并在任务卡写明退出条件与回滚方式。若过程涉及首版未检查异常返回栈帧 PC 的 Thumb 位… 或只记录成功而不记录失败尝试与修复证据，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 输入先准备 ARMv7-M Architecture Reference Manual 的版本/章节或访问记录，以及环境：gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空。与本页无关的内容如与本例无关的整份编译日志与历史会话应裁剪或摘要成带路径的索引；长材料只保留与「实测案例 D17-18 的深化记录：HardFault / 栈帧…」直接相关的片段。这些输入共同服务于 HardFault / 栈帧（HardFault…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准。
3. **事实与参数。** 本页涉及的事实字段包括命令 python3 test_frame.py；diff +2/-0，33 行文件与环境：gcc (Debian 8.3.0-6) 8.3.0；Python…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本实测日期 2026-12-16；gcc (Debian… 与复查日期，不把某一时点信息当永久结论（记录 D17-deepen-008）。把「实测案例 D17-18 的深化记录：HardFault /…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 执行按小步推进：先用 `python3 test_frame.py` 建立基线，再完成「实测案例 D17-18 的深化记录：HardFault / 栈帧…」的最小改动，每一步运行 `python3 test_frame.py` 并保存退出码与输出摘要。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「HardFault / 栈帧的最小可复现实验与验收…」的原始目标重新拆分，而不是继续扩大修改面。
5. **验证与证据。** 对「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的验收要把 PASS 3/3 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入命令输出、diff 摘要、测试计数与耗时 92.22…。复验时对照修复后 3/3 通过，耗时 92.22 ms；改动 +2/-0 行；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查首版未检查异常返回栈帧 PC 的 Thumb 位，非法栈帧被接受，3… 与只记录成功而不记录失败尝试与修复证据：前者影响功能正确性，后者影响可追溯性与验收有效性。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「实测案例 D17-18 的深化记录：HardFault…」补一条回归用例。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「实测案例 D17-18 的深化记录…」所需的文件与端点，其他网络与外发默认拒绝。数据侧注意：实测代码与日志保留在本地临时目录，不含密钥与客户数据；案例可脱敏后复用；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D17-deepen-008）。成本口径同步记录：token 估算输入 97、输出 150，折算 \$0.000209（口径见页内）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D17-deepen-008）。
8. **复盘与迁移。** 复盘「实测案例 D17-18 的深化记录：HardFault…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `python3 test_frame.py` 与关键样例，对比修复后 3/3 通过，耗时 92.22 ms；改动 +2/-0 行是否退化，再决定是否迁移并更新来源日期。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「HardFault / 栈帧的最小可复现实验与验收…」时直接复用而不是重新摸索。

## 实测记录与可复现数据

| 实测字段 | 本次数值/内容 |
| --- | --- |
| 任务对象与任务书 | HardFault 异常栈帧重建与 Thumb 位校验；HardFault / 栈帧；目标：加入 pc&0x1 校验抛 ValueError 后 3/3 通过；异常栈帧顺序 r0/r1/r2/r3/r12/lr/pc/xpsr 按 AAPCS。· D17-18 |
| 环境与工具/模型版本 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；opencode 工作区会话（DeepSeek V4.1 Flash） · D17-18 |
| 完整命令与关键 diff | `python3 test_frame.py`；diff 变更 +2/-0 行（hunks=1），涉及文件行数 33 · D17-18 |
| 改动行数与文件 | 新增 2 行、删除 0 行；前置 7 行→后置 9 行 · D17-18 |
| 测试/编译结果 | 修复前 2/3 通过（rc=1）；修复后 3/3 通过（rc=0）；输出：PASS 3/3 · D17-18 |
| 耗时 | 修复前 46.07 ms；修复后 46.15 ms；合计 92.22 ms（本机实测） · D17-18 |
| Token/费用口径 | 输入估算 97 token、输出估算 150 token，折算 \$0.000209；口径：输入按提示字符/4、输出按生成字符/4 估算 token；费用按示例单价 0.30/1.20 美元每百万 token 折算，仅作口径对比，不代表实际账单 · D17-18 |
| 失败与修复过程 | 失败：首版未检查异常返回栈帧 PC 的 Thumb 位，非法栈帧被接受，3 项用例通过 2 项。修复：加入 pc&0x1 校验抛 ValueError 后 3/3 通过；异常栈帧顺序 r0/r1/r2/r3/r12/lr/pc/xpsr 按 AAPCS。· D17-18 |
| 适用边界 | 本机复现数据可重跑；硬件相关项仅为主机模型/静态检查验证，未声明已上真实目标板 · D17-18 |

## 实战示例

```bash
#  示例（深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录）
python3 test_frame.py
python3 test_frame.py
```

- 以上命令/模板针对 HardFault / 栈帧（HardFault 异常栈帧重建与…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D17-deepen-008）。
- 执行顺序建议（记录 D17-deepen-008）：先核对 ARMv7-M Architecture Reference Manual 的版本/章节，再运行 `python3 test_frame.py` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D17-deepen-008）。

## 记录与判定表

| 检查维度 | 「深化实测：HardFault 异常栈帧重建与 Thumb…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 ARMv7-M Architecture Reference Manual 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `python3 test_frame.py` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖首版未检查异常返回栈帧 PC 的 Thumb… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 误区对照

1. **误区：** 在「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」中把「实测案例 D17-18 的深化记录…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `python3 test_frame.py` 并通过 3/3 测试通过且命令可复现”，同时留档输出与未覆盖边界。
2. **误区：** 处理「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」时忽略首版未检查异常返回栈帧 PC 的 Thumb 位… 的触发条件，只按顺利路径测试；**纠正：** 为「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」时引用未标版本的二手资料或模型自造参数，替代 ARMv7-M Architecture Reference Manual；**纠正：** 回到「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 HardFault / 栈帧（HardFault…）；**纠正：** 为「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单

- [ ] 已写明「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的范围、禁止项与完成定义
- [ ] 已核对「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」所用 ARMv7-M Architecture Reference Manual 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」关键参数命令 python3 test_frame.py… 与 HardFault / 栈帧（HardFault 异常栈帧重建与 Thumb 位校验） 实际版本一致
- [ ] 已运行「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的 `python3 test_frame.py` 并保存输出、退出码或波形/日志证据
- [ ] 已为「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的首版未检查异常返回栈帧 PC 的 Thumb… 准备失败注入或反例检查
- [ ] 已确认「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「深化实测：HardFault 异常栈帧重建与 Thumb 位校验——失败注入与复现记录」与相关页面互链并在团队模板/记录中归档

## 延伸阅读

- 基础页：[r02-009-hardfault-cfsr-hfsr.md](r02-009-hardfault-cfsr-hfsr.md)
- 同模块关联：[r02-deepen-007-ring-buffer-boundary.md](r02-deepen-007-ring-buffer-boundary.md)
- 跨模块阅读 D19：[r02-001-evalset-design.md](../d19-evaluation-improvement/r02-001-evalset-design.md)（记录 D17-deepen-008）
- 专栏入口：[index.mdx](../index.mdx)（记录 D17-deepen-008）

## 来源

以下来源用于「深化实测：HardFault 异常栈帧重建与 Thumb…」口径核对（记录 D17-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ARMv7-M Architecture Reference Manual：[https://developer.arm.com/documentation/ddi0403/latest/](https://developer.arm.com/documentation/ddi0403/latest/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D17-deepen-008）

---

## 主机模型实测复核记录（D17-18，r02-deepen-008-hardfault-stack-frame.md）

> **主机模型实测（host-model，非开发板实测）**：本页全部数据来自本机主机模型实验（`case18` / `D17-18`），不是 ESP32-S3、STM32 或其他目标板上板实测；不得将本页结果当作上板波形、寄存器读回或电气验证结论。

| 复核字段 | 复核结果（2026-12-16） |
| --- | --- |
| 记录编号与页面 | D17-18 · `d17-case-studies/r02-deepen-008-hardfault-stack-frame.md` · 实验目录 `/tmp/opencode/ai_r02_cases/case18`（原始记录 `/tmp/opencode/ai_r02/cases_measured.json`） |
| measurement_kind | `host-model`（本轮补写至 frontmatter，并加 `host-model` 标签） |
| 环境补全 | Linux-4.19.0-20-cloud-amd64-x86_64-with-debian-10.12；CPU：Intel(R) Xeon(R) CPU E5-2673 v4 @ 2.30GHz；RAM：8172352 kB；gcc：gcc (Debian 8.3.0-6) 8.3.0；Python 3.7.3；Node v24.14.1；Git git version 2.20.1；模型会话：opencode 工作区（DeepSeek V4.1 Flash） |
| 原始字段完整性（r02-deepen-008-hardfault-stack-frame.md） | case_env=有；measured_at=有；命令=有；diff=有；测试=有；耗时=有；token/费用口径=有；失败与修复=有（全部齐全） |
| 记录一致性核对 | 修复后测试：页内 3/3，原始记录 3/3（一致）；diff：页内 +2/-0，原始记录 +2/-0（一致）；耗时：页内 92.22 ms，原始记录 92.22 ms（一致） |
| 可复现性 | 命令：`python3 test_frame.py`；在 `/tmp/opencode/ai_r02_cases/case18` 可重跑；失败现象：首版未检查异常返回栈帧 PC 的 Thumb 位，非法栈帧被接受，3 项用例通过 2 项。；修复：加入 pc&0x1 校验抛 ValueError 后 3/3 通过；异常栈帧顺序 r0/r1/r2/r3/r12/lr/pc/xpsr 按 AAPCS。|
| 结论 | 该页保留原始实测数值与 URL，仅补全 `measurement_kind: host-model`、环境（CPU/RAM/模型会话）与复核记录；不得冒充嵌入式上板实测。|

> 复核页标识：r02-deepen-008-hardfault-stack-frame.md（D17-18）；如后续升级模型/工具或更换主机，请重跑 `python3 test_frame.py` 并更新本页日期与数值。

---

**上一篇**：[深化实测：环形缓冲边界等价类测试生成——失败注入与复现记录](./r02-deepen-007-ring-buffer-boundary.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[深化实测：最小复现日志裁剪器——失败注入与复现记录](./r02-deepen-009-minimal-log-repro.md)
