---
title: "R04 专题：JSON-RPC 消息与错误码（电池充电）"
description: "核对请求 id、方法名、参数与标准错误码；结合 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r04", "MCP/工具调用/Agent/Skills", "新写", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：JSON-RPC 消息与错误码（电池充电）

「R04 专题：JSON-RPC 消息与错误码（电池充电）」不假设读者已记住手册细节，因此把对象 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D09-new-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：R04 专题：JSON-RPC…（D09-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D09-new-009 |
| 主题焦点 | 核对请求 id、方法名、参数与标准错误码；结合 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据 · 记录 D09-new-009 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D09-new-009 · 记录 D09-new-009 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D09-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-009 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D09-new-009） · 记录 D09-new-009 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-009 |

## 数据与来源事实（D09-new-009）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1762/4095、Vref 3300 mV 换算约 1419 mV；PWM 周期 2954 tick、占空比 442‰ 对应比较值 1306（D09-new-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）

## 场景拆解与适用边界：R04 专题：JSON-RPC…（D09-new-009）

本页从工程落地角度拆解「R04 专题：JSON-RPC 消息与错误码（电池充电）」，把「核对请求 id、方法名、参数与标准错误码；结合 锂电池充电与保护（STM32G4 ADC…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 ADC/I2C / ESP32-S3 ADC /…。

从风险控制看，充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。

场景补充（jsonrpc-errors）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D09-new-009） 记录（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。

## 方法要点（8 条）（D09-new-009）

1. **范围与完成定义。** 「R04 专题：JSON-RPC 消息与错误码（电池充电）」的第一项约束是写清目标与禁止项：只围绕 核对请求 id、方法名、参数与标准错误码；结合 锂电池充电与保护（STM32G4 ADC… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D09-new-009 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D09-new-009）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。 本页输入标识 jsonrpc-errors，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「R04 专题：JSON-RPC 消息与错误码（电池充电）」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D09-new-009：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「R04 专题：JSON-RPC 消息与错误码（电池充电）」时先把 核对请求 id、方法名、参数与标准错误码；结合 锂电池充电与保护（STM32G4 ADC… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D09-new-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。 通过标准（D09-new-009）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。
6. **失败模式与纠偏。** 最常见失误是把 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 当成小问题跳过，结果在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。 反例记录（D09-new-009）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。 边界记录（D09-new-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /… 未退化后再切换并保留回滚路径（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。 复查安排（D09-new-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）。

### MCP 配置与最小授权（D09-new-009）

```json
{
  "mcpServers": {
    "r04-battery-charge-009": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "battery-charge"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-new-009"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-009） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-009 |

## 风险与证据矩阵：R04 专题：JSON-RPC…（D09-new-009）

| 检查维度 | 「R04 专题：JSON-RPC 消息与错误码（电池充电）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-009） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D09-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-009 |

## 常见误区（D09-new-009）

1. **误区（D09-new-009）：** 在「R04 专题：JSON-RPC 消息与错误码（电池充电）」中把「核对请求 id、方法名、参数与标准错误码；结合 锂电池充电与保护…」当口号，没有写成可执行验收标准（D09-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D09-new-009）：** 处理「R04 专题：JSON-RPC 消息与错误码（电池充电）」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D09-new-009）；**纠正：** 为 D09-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-009）：** 撰写「R04 专题：JSON-RPC 消息与错误码（电池充电）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-new-009）；**纠正：** 回到 D09-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-new-009）：** 推进「R04 专题：JSON-RPC 消息与错误码（电池充电）」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-009）；**纠正：** 对 D09-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-009）：** 交付「R04 专题：JSON-RPC 消息与错误码（电池充电）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-009）；**纠正：** 为 D09-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D09-new-009）

- [ ] 已写明「R04 专题：JSON-RPC 消息与错误码（电池充电）」的范围、禁止项与完成定义（D09-new-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）

## 关联阅读（D09-new-009）

- R04 配套深化页：[r04-deepen-009-jsonrpc-errors-version.md](r04-deepen-009-jsonrpc-errors-version.md)
- 同模块关联：[r04-005-multi-agent-handoff.md](r04-005-multi-agent-handoff.md)（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）

## 来源与核验日期（D09-new-009）

以下来源用于「R04 专题：JSON-RPC 消息与错误码（电池充电）」口径核对（记录 D09-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-009）（补充：见「R04 专题：JSON-RPC 消息与错误码（电池充电）」）
