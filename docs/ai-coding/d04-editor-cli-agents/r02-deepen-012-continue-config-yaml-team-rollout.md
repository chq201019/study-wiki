---
title: "深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单"
description: "团队落地与评审清单：围绕「Continue config.yaml 多模型角色与 MCP」补充失败证据、对比维度、团队清单或实测记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Claude Code 文档 · https://docs.anthropic.com/en/docs/claude-code/overview · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "opencode 文档 · https://opencode.ai/docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Continue config.yaml 多模型角色与 MCP——团队落地与评审清单

把「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：三相 PWM 接栅极驱动器、母线采样电阻、霍尔/编码器输入、故障比较器输出；PWM 20 kHz，死区 500…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「限流源下测试三相换向、注入 BRK 故障、过流阈值保护…」为准（核验日期 2026-12-16）（记录 D04-deepen-012）。

## 对象、参数与验收锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 高级定时器 / ESP32-S3 MCPWM / RP2040 PWM（无刷电机 PWM 与故障保护） · 记录 D04-deepen-012 |
| 主题焦点 | 团队落地与评审清单：围绕「Continue config.yaml 多模型角色与 MCP」补充失败证据、对比维度、团队清单或实测记录 · 记录 D04-deepen-012 |
| 关键参数/锚点 | 三相 PWM 接栅极驱动器、母线采样电阻、霍尔/编码器输入、故障比较器输出；PWM 20 kHz，死区 500 ns，过流到封波 ≤ 2 µs，堵转检测 100 ms… · 记录 D04-deepen-012 |
| 寄存器/事实/环境 | TIM1_BDTR/MOE/CCER、比较寄存器、BRK 故障输入与 ADC 过流采样 · 记录 D04-deepen-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D04-deepen-012 |
| 验收指标 | 限流源下测试三相换向、注入 BRK 故障、过流阈值保护，检查上下管死区与相序可重复执行且输出/证据归档 · 记录 D04-deepen-012 |
| 适用版本/核验日期 | 官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价格或许可时以官网为准）；核验日期：2026-12-16 · 记录 D04-deepen-012 |

## 方法要点（8 条）

1. **目标与边界。** 「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的目标不是堆更多技巧，而是让「团队落地与评审清单：围绕「Continue config.yaml 多模型角色与…」变成可检查、可复现、可交付的流程，范围限定在深化的落地流程、证据与本页主题「团队落地与评审清单…。本页的适用对象为 STM32G4 TIM1 高级定时器 / ESP32-S3…，先对照官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉及工具价… 确认前提，再决定采用哪条命令或模板（记录 D04-deepen-012）。若过程涉及上下管直通、死区不足、故障未锁存、ADC 采样窗口与… 或团队落地与评审清单：围绕「Continue…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救。
2. **输入与上下文。** 为「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」收集证据时优先给路径、章节号与版本：STM32G4 参考手册 RM0440 为主来源，TIM1_BDTR/MOE/CCER、比较寄存器、BRK… 作为核对字段。与本页无关的内容如无关的整仓粘贴、未裁剪长日志与历史会话寒暄应裁剪或摘要成带路径的索引；长材料只保留与「团队落地与评审清单：围绕「Continue…」直接相关的片段。这些输入共同服务于 STM32G4 TIM1 高级定时器 / ESP32-S3…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D04-deepen-012）。
3. **事实与参数。** 关键事实以三相 PWM 接栅极驱动器、母线采样电阻、霍尔/编码器输入、故障比较器输出；PWM 20 kHz… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D04-deepen-012）。在本页场景下，先确认官方文档/SDK 当前稳定版；核验日期 2026-12-16（涉… 与硬件/仓库实际版本一致，再引用三相 PWM 接栅极驱动器、母线采样电阻、霍尔/编码器输入… 的数字或条款（记录 D04-deepen-012）。把「团队落地与评审清单：围绕「Continue…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「深化的落地流程、证据与本页主题「团队落地与评审清单…」的原始目标重新拆分，而不是继续扩大修改面（记录 D04-deepen-012）。
5. **验证与证据。** 验收证据必须覆盖限流源下测试三相换向、注入 BRK 故障、过流阈值保护，检查上下管死区与相序…：限流源下测试三相换向、注入 BRK 故障、过流阈值保护，检查上下管死区与相序；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D04-deepen-012）。复验时对照限流源下测试三相换向、注入 BRK 故障、过流阈值保护，检查上下管死区与相序…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D04-deepen-012）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」中最容易踩的坑是上下管直通、死区不足、故障未锁存、ADC 采样窗口与 PWM…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把团队落地与评审清单：围绕「Continue… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：密钥、客户数据与未授权仓库不进入上下文；工具按最小授权运行，写入与命令执行留审批记录；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D04-deepen-012）。成本口径同步记录：上下文 token、模型调用次数与人工验收工时（按任务记录口径）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D04-deepen-012）。
8. **复盘与迁移。** 将本页的 diff、命令输出、测试结果/日志与来源记录（无… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D04-deepen-012）。跨工具或跨版本迁移前，把「团队落地与评审清单：围绕「Continue…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「深化的落地流程、证据与本页主题「团队落地与评审清单…」时直接复用而不是重新摸索（记录 D04-deepen-012）。

## 落地模板

```bash
# 深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单（ D04-012）
# 1) 先只读查看环境与规则文件
pwd && git status --short && ls -la .gitignore AGENTS.md 2>/dev/null
# 2) 限定工作目录与只读基线，再启动代理（示例：按实际工具替换命令）
export AGENT_WORKDIR="$(pwd)"
git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 执行主验证并保存证据
idf.py set-target esp32s3 && idf.py build | tee /tmp/r02_d04_012.log
# 4) 审查 diff，确认未越界、未输出密钥
git diff --stat && git diff --check
```

- 以上命令/模板针对 STM32G4 TIM1 高级定时器 / ESP32-S3…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D04-deepen-012）。
- 执行顺序建议（记录 D04-deepen-012）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D04-deepen-012）。

## 风险与证据矩阵

| 检查维度 | 「深化：Continue config.yaml 多模型角色与…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖上下管直通、死区不足、故障未锁存、ADC… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 常见误区

1. **误区：** 在「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」中把「团队落地与评审清单：围绕「Continue…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过限流源下测试三相换向、注入 BRK 故障、过流阈值保护…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」时忽略上下管直通、死区不足、故障未锁存、ADC 采样窗口与… 的触发条件，只按顺利路径测试；**纠正：** 为「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 TIM1 高级定时器 /…）；**纠正：** 为「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单

- [ ] 已写明「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的范围、禁止项与完成定义
- [ ] 已核对「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」关键参数三相 PWM 接栅极驱动器、母线采样电阻、霍尔… 与 STM32G4 TIM1 高级定时器 / ESP32-S3 MCPWM / RP2040 PWM（无刷电机 PWM 与故障保护） 实际版本一致
- [ ] 已运行「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的上下管直通、死区不足、故障未锁存、ADC… 准备失败注入或反例检查
- [ ] 已确认「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「深化：Continue config.yaml 多模型角色与 MCP——团队落地与评审清单」与相关页面互链并在团队模板/记录中归档

## 关联阅读

- 基础页：[r02-012-continue-config-yaml.md](r02-012-continue-config-yaml.md)
- 同模块关联：[r02-deepen-014-jetbrains-junie-guidelines-template.md](r02-deepen-014-jetbrains-junie-guidelines-template.md)
- 跨模块阅读 D06：[r02-001-unit-integration.md](../d06-ai-testing/r02-001-unit-integration.md)（记录 D04-deepen-012）
- 专栏入口：[index.mdx](../index.mdx)（记录 D04-deepen-012）

## 资料来源

以下来源用于「深化：Continue config.yaml 多模型角色与…」口径核对（记录 D04-deepen-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）
- Claude Code 文档：[https://docs.anthropic.com/en/docs/claude-code/overview](https://docs.anthropic.com/en/docs/claude-code/overview)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）
- opencode 文档：[https://opencode.ai/docs/](https://opencode.ai/docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-012）

---

**上一篇**：[Roo Code Custom Modes 与工具组隔离——跨工具对比](./r02-deepen-011-roo-modes-tools-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[VS Code + Copilot Chat 任务编排——实测数据与验证记录](./r02-deepen-013-vscode-copilot-tasks-measured.md)
