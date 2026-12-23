---
title: "深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南"
description: "模板改写与迁移指南：围绕「PWM 死区项目多 Agent 协作与任务交接指南」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d09-mcp-agent-skills/r04-005-multi-agent-handoff.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南

面对「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「模板改写与迁移指南：围绕「PWM 死区项目多 Agent 协作与任务交接指南」补充 PWM…」展开。本页记录 D09-deepen-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：PWM 死区项目多 Agent…（D09-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D09-deepen-005 |
| 主题焦点 | 模板改写与迁移指南：围绕「PWM 死区项目多 Agent 协作与任务交接指南」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-005 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D09-deepen-005 · 记录 D09-deepen-005 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D09-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-deepen-005 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D09-deepen-005） · 记录 D09-deepen-005 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D09-deepen-005…；核验日期：2026-12-16 · 记录 D09-deepen-005 |

## 数据与来源事实（D09-deepen-005）

- **事实 1：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 2：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 3：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 4：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 5：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 6：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 7：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 8：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1387/4095、Vref 3300 mV 换算约 1117 mV；PWM 周期 2579 tick、占空比 868‰ 对应比较值 2239（D09-deepen-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）

## 场景拆解与适用边界：深化：PWM 死区项目多 Agent…（D09-deepen-005）

「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」的讨论对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

若要把本页 multi-agent-handoff-template 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D09-deepen-005）。

记录 D09-deepen-005 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及模板改写与迁移指南：围绕「PWM 死区项目多 Agent 协作与任务交接指南」补充 PWM… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 multi-agent-handoff-template。

## 方法要点（8 条）（D09-deepen-005）

1. **范围与完成定义。** 处理「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」时先把完成定义落成可执行条件：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；改动范围限定在 PWM 死区与互补输出的规格、实现、测试与验收证据（D09-deepen-005），不顺手重构无关模块。记录 D09-deepen-005 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D09-deepen-005）。
2. **输入证据与上下文。** 为「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 multi-agent-handoff-template，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D09-deepen-005：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与模板改写与迁移指南：围绕「PWM 死区项目多 Agent 协作与任务交接指南」补充 PWM… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D09-deepen-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」的验收把双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。通过标准（D09-deepen-005）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）。
6. **失败模式与纠偏。** 「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」的风险清单至少包含死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D09-deepen-005）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）。边界记录（D09-deepen-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）。复查安排（D09-deepen-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）。

### MCP 配置与最小授权（D09-deepen-005）

```json
{
  "mcpServers": {
    "r04-pwm-deadtime-005": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "pwm-deadtime"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-deepen-005"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-deepen-005） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-deepen-005 |

## 风险与证据矩阵：深化：PWM 死区项目多 Agent…（D09-deepen-005）

| 检查维度 | 「深化：PWM 死区项目多 Agent…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-deepen-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-deepen-005） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D09-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-deepen-005 |

## 常见误区（D09-deepen-005）

1. **误区（D09-deepen-005）：** 在「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板…」中把「模板改写与迁移指南：围绕「PWM 死区项目多 Agent…」当口号，没有写成可执行验收标准（D09-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D09-deepen-005）：** 处理「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板…」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D09-deepen-005）；**纠正：** 为 D09-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-deepen-005）：** 撰写「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-deepen-005）；**纠正：** 回到 D09-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-deepen-005）：** 推进「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板…」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-deepen-005）；**纠正：** 对 D09-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-deepen-005）：** 交付「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-deepen-005）；**纠正：** 为 D09-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D09-deepen-005）

- [ ] 已写明「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指…」的范围、禁止项与完成定义（D09-deepen-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）

## 关联阅读（D09-deepen-005）

- 基础页：[r04-005-multi-agent-handoff.md](r04-005-multi-agent-handoff.md)
- 同模块关联：[r04-deepen-004-sandbox-network-measured-note.md](r04-deepen-004-sandbox-network-measured-note.md)
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）

## 来源与核验日期（D09-deepen-005）

以下来源用于「深化：PWM 死区项目多 Agent 协作与任务交接指南——…」口径核对（记录 D09-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-005）（补充：见「深化：PWM 死区项目多 Agent 协作与任务交接指南——模板改写与迁移指南」）

---

**上一篇**：[专题：沙箱与网络隔离（DAC 波形）——实测数据与验证记录](./r04-deepen-004-sandbox-network-measured-note.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Skills 与规则文件组织：电量计均衡实战——检查清单与验收门禁](./r04-deepen-006-skills-rules-org-checklist.md)
