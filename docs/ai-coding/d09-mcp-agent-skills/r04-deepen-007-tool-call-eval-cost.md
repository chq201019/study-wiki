---
title: "深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘"
description: "成本与配额复盘：围绕「过流/过温保护状态机场景下的工具调用评测与回归」补充过流/过温保护状态机场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d09-mcp-agent-skills/r04-007-tool-call-eval.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘

本页从工程落地角度拆解「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」，把「成本与配额复盘：围绕「过流/过温保护状态机场景下的工具调用评测与回归」补充过流/过温保护状态机…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault…。本页记录 D09-deepen-007：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：过流/过温保护状态机场景下的工…（D09-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D09-deepen-007 |
| 主题焦点 | 成本与配额复盘：围绕「过流/过温保护状态机场景下的工具调用评测与回归」补充过流/过温保护状态机场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D09-deepen-007 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D09-deepen-007 · 记录 D09-deepen-007 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D09-deepen-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-deepen-007 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D09-deepen-007） · 记录 D09-deepen-007 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-deepen-007 |

## 事实与参数记录（D09-deepen-007）

- **事实 1：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 2：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 3：** 过流阈值示例 5 A 对应 10 mΩ 分流电阻压降 50 mV，需按 ADC/比较器量程核算（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 4：** 过温阈值示例 85 °C，并设置 5 °C 迟滞或人工确认后才允许恢复（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 5：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 6：** 保护动作应记录故障码、发生时间与关键寄存器快照，禁止只清标志继续运行（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 7：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x MCPWM 文档与 nRF52840 PS（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 8：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1581/4095、Vref 3300 mV 换算约 1274 mV；PWM 周期 2773 tick、占空比 261‰ 对应比较值 724（D09-deepen-007）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）

## 场景拆解与适用边界：深化：过流/过温保护状态机场景下的工…（D09-deepen-007）

围绕「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「成本与配额复盘：围绕「过流/过温保护状态机场景下的工具调用评测与回归」补充过流…」。

从风险控制看，仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。

若本页 tool-call-eval-cost 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D09-deepen-007 中写明旧结论、新结论与复查日期。

## 操作要点（8 条）（D09-deepen-007）

1. **范围与完成定义。** 在「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」开始前固定范围：对象是 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，验收以「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」为唯一完成定义，超出部分记录到后续清单。记录 D09-deepen-007 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为过流/过温保护状态机的规格、实现、测试与验收证据（D09-deepen-007）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与成本与配额复盘：围绕「过流/过温保护状态机场景下的工具调用评测与回归」补充过流… 直接相关的行号窗口。本页输入标识 tool-call-eval-cost，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」涉及的核心事实包括分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D09-deepen-007：参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 落地「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D09-deepen-007：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」的验收把注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）。通过标准（D09-deepen-007）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。
6. **失败模式与纠偏。** 重点检查仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。反例记录（D09-deepen-007）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D09-deepen-007）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机） 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。复查安排（D09-deepen-007）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）。

### MCP 配置与最小授权（D09-deepen-007）

```json
{
  "mcpServers": {
    "r04-power-protect-007": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "power-protect"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-deepen-007"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-deepen-007） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-deepen-007 |

## 记录与判定表：深化：过流/过温保护状态机场景下的工…（D09-deepen-007）

| 检查维度 | 「深化：过流/过温保护状态机场景下的工具调用评测与回归——…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-deepen-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-deepen-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-deepen-007） |
| 风险样例 | 是否覆盖仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D09-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-deepen-007 |

## 误区与纠正（D09-deepen-007）

1. **误区（D09-deepen-007）：** 在「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配…」中把「成本与配额复盘：围绕「过流/过温保护状态机场景下的工具调用评测与回归」补充…」当口号，没有写成可执行验收标准（D09-deepen-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D09-deepen-007）：** 处理「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配…」时忽略仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D09-deepen-007）；**纠正：** 为 D09-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-deepen-007）：** 撰写「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-deepen-007）；**纠正：** 回到 D09-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-deepen-007）：** 推进「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配…」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-deepen-007）；**纠正：** 对 D09-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-deepen-007）：** 交付「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-deepen-007）；**纠正：** 为 D09-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D09-deepen-007）

- [ ] 已写明「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」的范围、禁止项与完成定义（D09-deepen-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- [ ] 已确认关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- [ ] 已为仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）

## 相关条目（D09-deepen-007）

- 基础页：[r04-007-tool-call-eval.md](r04-007-tool-call-eval.md)
- 同模块关联：[r04-deepen-011-instrument-mcp-boundary.md](r04-deepen-011-instrument-mcp-boundary.md)
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）

## 来源与核验日期（D09-deepen-007）

以下来源用于「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本…」口径核对（记录 D09-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-deepen-007）（补充：见「深化：过流/过温保护状态机场景下的工具调用评测与回归——成本与配额复盘」）

---

**上一篇**：[Skills 与规则文件组织：电量计均衡实战——检查清单与验收门禁](./r04-deepen-006-skills-rules-org-checklist.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MCP 故障排查与超时——面向ADC 采样校准的操作与验收——安全与权限边界](./r04-deepen-008-mcp-failure-timeout-security.md)
