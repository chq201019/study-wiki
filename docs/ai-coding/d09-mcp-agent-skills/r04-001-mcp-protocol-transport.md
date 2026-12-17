---
title: "MCP 协议与传输层：上电时序 R04 实战"
description: "理解初始化、能力协商、工具调用、资源读取与传输选择；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r04", "MCP/工具调用/Agent/Skills", "新写", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全最佳实践（2025-06-18） · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# MCP 协议与传输层：上电时序 R04 实战

「MCP 协议与传输层：上电时序 R04 实战」面向需要交付结果的读者：读完应能说清对象 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…、关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与如何证明结果正确。 本页记录 D09-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：MCP 协议与传输层：上电时序…（D09-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D09-new-001 |
| 主题焦点 | 理解初始化、能力协商、工具调用、资源读取与传输选择；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板… · 记录 D09-new-001 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D09-new-001 · 记录 D09-new-001 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D09-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-001 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D09-new-001） · 记录 D09-new-001 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-001 |

## 数据与来源事实（D09-new-001）

- **事实 1：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 3：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 4：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 6：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 7：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 8：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 986/4095、Vref 3300 mV 换算约 794 mV；PWM 周期 2178 tick、占空比 467‰ 对应比较值 1017（D09-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）

## 场景拆解与适用边界：MCP 协议与传输层：上电时序…（D09-new-001）

用「MCP 协议与传输层：上电时序 R04 实战」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理 理解初始化、能力协商、工具调用、资源读取与传输选择；结合 上电时序与低功耗唤醒…。若出现 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒，停止叠加补丁，回到最小复现并对照官方来源修正（mcp-protocol-transport）。

记录 D09-new-001 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 理解初始化、能力协商、工具调用、资源读取与传输选择；结合 上电时序与低功耗唤醒… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 mcp-protocol-transport。

## 方法要点（8 条）（D09-new-001）

1. **范围与完成定义。** 在「MCP 协议与传输层：上电时序 R04 实战」开始前固定范围：对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收以「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」为唯一完成定义，超出部分记录到后续清单。 记录 D09-new-001 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D09-new-001）。
2. **输入证据与上下文。** 为「MCP 协议与传输层：上电时序 R04 实战」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 mcp-protocol-transport，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；寄存器/配置项按 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。 核验口径 D09-new-001：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 理解初始化、能力协商、工具调用、资源读取与传输选择；结合 上电时序与低功耗唤醒… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D09-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。 通过标准（D09-new-001）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 做一次故障注入，确认失败可复现且修复真实生效（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。 反例记录（D09-new-001）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。 边界记录（D09-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。
8. **归档复查与迁移。** 交付后写清「MCP 协议与传输层：上电时序 R04 实战」的适用边界、理解初始化、能力协商、工具调用、资源读取与传输选择；结合 上电时序与低功耗唤醒… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D09-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「MCP 协议与传输层：上电时序 R04 实战」）。

### MCP 配置与最小授权（D09-new-001）

```json
{
  "mcpServers": {
    "r04-power-bringup-001": {
      "command": "python3",
      "args": ["mcp_hw_server.py", "--read-only", "--domain", "power-bringup"]
    }
  },
  "toolPolicy": {
    "allow": ["bus.read", "regs.get", "adc.status", "pwm.read"],
    "deny": ["regs.write", "flash.erase", "reset.hard", "motor.enable"],
    "require_approval": ["waveform.capture"]
  },
  "verify": "idf.py set-target esp32s3 && idf.py build",
  "record": "D09-new-001"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-001） |
| --- | --- | --- | --- |
| regs.get | 只读 | domain, base, offset, width | 越界地址拒绝并记录 |
| adc.status | 只读 | channel, sample_count | 超量程返回 E_RANGE |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-001 |

## 风险与证据矩阵：MCP 协议与传输层：上电时序…（D09-new-001）

| 检查维度 | 「MCP 协议与传输层：上电时序 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-001） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D09-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-001 |

## 反模式提醒（D09-new-001）

1. **误区（D09-new-001）：** 在「MCP 协议与传输层：上电时序 R04 实战」中把「理解初始化、能力协商、工具调用、资源读取与传输选择；结合…」当口号，没有写成可执行验收标准（D09-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D09-new-001）：** 处理「MCP 协议与传输层：上电时序 R04 实战」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D09-new-001）；**纠正：** 为 D09-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-001）：** 撰写「MCP 协议与传输层：上电时序 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D09-new-001）；**纠正：** 回到 D09-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D09-new-001）：** 推进「MCP 协议与传输层：上电时序 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-001）；**纠正：** 对 D09-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-001）：** 交付「MCP 协议与传输层：上电时序 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-001）；**纠正：** 为 D09-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D09-new-001）

- [ ] 已写明「MCP 协议与传输层：上电时序 R04 实战」的范围、禁止项与完成定义（D09-new-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）

## 关联阅读（D09-new-001）

- R04 配套深化页：[r04-deepen-001-mcp-protocol-transport-failure.md](r04-deepen-001-mcp-protocol-transport-failure.md)
- R04 原位补强原页：[r01-002-tools.md](r01-002-tools.md)
- 同模块关联：[r04-006-skills-rules-org.md](r04-006-skills-rules-org.md)（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- 跨模块阅读 D12：[r04-001-token-budget-cap.md](../d12-cost-quota/r04-001-token-budget-cap.md)（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「MCP 协议与传输层：上电时序 R04 实战」）

## 来源与核验日期（D09-new-001）

以下来源用于「MCP 协议与传输层：上电时序 R04 实战」口径核对（记录 D09-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
- MCP 安全最佳实践（2025-06-18）：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-001）（补充：见「MCP 协议与传输层：上电时序 R04 实战」）
