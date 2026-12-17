---
title: "多 Agent 协作与任务交接：R03 总线场景实战"
description: "拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r03", "MCP/工具调用/Agent/Skills", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "MCP 安全指南 · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 多 Agent 协作与任务交接：R03 总线场景实战

本页从工程落地角度处理「多 Agent 协作与任务交接：R03 总线场景实战」，重点是把「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换）。 本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D09-new-005）。

## 本页事实速查（D09-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D09-new-005 |
| 主题焦点 | 拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）给出步骤、模板、反例与验收证据 · 记录 D09-new-005 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D09-new-005 · 记录 D09-new-005 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D09-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-new-005 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D09-new-005） · 记录 D09-new-005 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-new-005 |

## 场景拆解与适用边界（D09-new-005）

multi-agent 页面（D09-new-005）回答的核心问题是：如何把「多 Agent 协作与任务交接：R03 总线场景实战」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换）、准备 ESP-IDF ESP32-S3 I2C 文档 章节、记录命令与 diff，以及把 拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /… 纳入清单。

若要把本页 multi-agent 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D09-new-005）。

记录 D09-new-005 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 multi-agent。

## 关键要点与操作口径（D09-new-005）

1. **目标与边界。** 围绕「多 Agent 协作与任务交接：R03 总线场景实战」，本页把「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 多路复用器通道切换 的规格、任务拆解、实现与验收证据（D09-new-005），不顺手改写无关模块。 本页的适用对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），先对照 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对… 确认前提，再决定采用哪条命令、模板或规格（记录 D09-new-005）。 围绕 D09-new-005 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D09-new-005）。
2. **输入与上下文。** 为「多 Agent 协作与任务交接：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档 为主来源，ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」直接相关的片段。 本页记录 D09-new-005 要求把「多 Agent 协作与任务交接：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D09-new-005）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D09-new-005。 在 D09-new-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D09-new-005）。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D09-new-005）。 围绕 D09-new-005 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D09-new-005）。
5. **验证与证据。** 对「多 Agent 协作与任务交接：R03 总线场景实战」的验收要把 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D09-new-005）。 本页记录 D09-new-005 要求把「多 Agent 协作与任务交接：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D09-new-005）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D09-new-005）。 对于 D09-new-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D09-new-005）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「多 Agent 协作与任务交接：R03 总线场景实战」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D09-new-005）。 本页记录 D09-new-005 要求把「多 Agent 协作与任务交接：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D09-new-005）。 跨工具或跨版本迁移前，把「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 对于 D09-new-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D09-new-005）。

## MCP 配置与最小授权（D09-new-005）

```json
{
  "mcpServers": {
    "r03-bus-inspect-005": {
      "command": "python3",
      "args": ["mcp_bus_server.py", "--read-only", "--chip", "ESP32-S3 / STM32G4 /…"],
      "env": {"BUS_READONLY": "1"}
    }
  },
  "toolPolicy": {"allow": ["bus.read", "regs.get", "status.check"], "deny": ["regs.write", "flash.erase", "reset.hard"]},
  "verify": "idf.py set-target esp32s3 && idf.py build", "record": "D09-new-005"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-new-005） |
| --- | --- | --- | --- |
| bus.read | 只读 | chip, bus, address(7-bit) | 非法地址返回 E_INVALID_ARG |
| regs.get | 只读 | base, offset, width | 越界地址拒绝并记录 |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-new-005 |

## 检查维度对照表（D09-new-005）

| 检查维度 | 「多 Agent 协作与任务交接：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D09-new-005） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D09-new-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D09-new-005） |
| 风险样例 | 是否覆盖 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D09-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D09-new-005 |

## 反模式与修正（D09-new-005）

1. **误区（D09-new-005）：** 在「多 Agent 协作与任务交接：R03 总线场景实战」中把「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换…」当成口号，没有写成可执行验收标准（D09-new-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D09-new-005）：** 处理「多 Agent 协作与任务交接：R03 总线场景实战」时忽略 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D09-new-005）；**纠正：** 为 D09-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-new-005）：** 撰写「多 Agent 协作与任务交接：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D09-new-005）；**纠正：** 回到 D09-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D09-new-005）：** 推进「多 Agent 协作与任务交接：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-new-005）；**纠正：** 对 D09-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-new-005）：** 交付「多 Agent 协作与任务交接：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-new-005）；**纠正：** 为 D09-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D09-new-005）

- [ ] 已写明「多 Agent 协作与任务交接：R03 总线场景实战」的范围、禁止项与完成定义（D09-new-005）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D09-new-005）
- [ ] 已确认关键参数 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D09-new-005）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-new-005）
- [ ] 已为 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D09-new-005）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-new-005）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-new-005）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D09-new-005）

## 相关页面与深化（D09-new-005）

- R03 配套深化页：[r03-deepen-005-multi-agent-template.md](r03-deepen-005-multi-agent-template.md)
- R03 原位补强原页：[r01-001-tools-tool-calling-mcp.md](r01-001-tools-tool-calling-mcp.md)
- 同模块关联：[r03-002-tool-design.md](r03-002-tool-design.md)（记录 D09-new-005）
- 跨模块阅读 D12：[r03-001-token-budget.md](../d12-cost-quota/r03-001-token-budget.md)（记录 D09-new-005）
- 专栏入口：[index.mdx](../index.mdx)（记录 D09-new-005）

## 来源核验（D09-new-005）

以下来源用于「多 Agent 协作与任务交接：R03 总线场景实战」口径核对（记录 D09-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-005）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-005）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-005）
- MCP 安全指南：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-005）
