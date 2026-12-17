---
title: "深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁"
description: "检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r03", "嵌入式与硬件开发场景", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d15-embedded-hardware/r03-006-uart.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 reg_base.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁

「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动）、关键参数与如何证明结果正确。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D15-deepen-006）。

## 对象、参数与验收锚点（D15-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D15-deepen-006 |
| 主题焦点 | 检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-006 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D15-deepen-006 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D15-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-006 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D15-deepen-006） · 记录 D15-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-deepen-006 |

## 场景拆解与适用边界（D15-deepen-006）

uart-checklist 页面（D15-deepen-006）回答的核心问题是：如何把「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动）、准备 ESP-IDF ESP32-S3 I2C 文档 章节、记录命令与 diff，以及把 检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据、对比维度… 纳入清单。

从风险控制看，地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 是必须前置检查的项；同时要防止 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D15-deepen-006）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D15-deepen-006）。

记录 D15-deepen-006 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据、对比维度… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 uart-checklist。

## 方法要点（8 条）（D15-deepen-006）

1. **目标与边界。** 「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的目标不是堆叠术语，而是把「检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据…」变成可复跑的动作、参数与证据，默认只改允许目录。 对象是 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），所有结论都要落到 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D15-deepen-006）。 在 D15-deepen-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D15-deepen-006）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档 的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D15-deepen-006）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的每次判断都能回溯到原始证据。 本页记录 D15-deepen-006 要求把「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D15-deepen-006）。 在本页场景下，先确认 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000… 与硬件/仓库实际版本一致，再引用 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D15-deepen-006）。 本页记录 D15-deepen-006 要求把「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D15-deepen-006）。 围绕 D15-deepen-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D15-deepen-006）。
5. **验证与证据。** 对「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的验收要把 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的遗留清单中跟踪到关闭；证据存放位置统一。 围绕 D15-deepen-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D15-deepen-006）。
6. **风险与反例。** 最常见失误是把 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D15-deepen-006）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D15-deepen-006）。 在 D15-deepen-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D15-deepen-006）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-006）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D15-deepen-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D15-deepen-006）。
8. **复盘与迁移。** 交付后在记录中写清「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的适用边界、检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 本页记录 D15-deepen-006 要求把「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收门禁」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 数据手册协作任务书与总线核对（D15-deepen-006）

```markdown
# R03 嵌入式任务书（记录 D15-deepen-006）
- 芯片/封装/版本：ESP32-S3 / STM32G4 / RP2040（实际型号与板卡 revision 在记录中填写具体值）
- 一手来源：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节…
- 引脚与复用：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号
- 寄存器/地址/位域：ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4…
- 时序/电气约束：100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲
- 任务：检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03 总线场景实战」补充失败证据、对比维度…
- 验收证据：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-006） |
| --- | --- | --- | --- |
| 引脚/复用 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h… | 原理图+寄存器读回 | 记录 D15-deepen-006 |
| 寄存器/位域 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例与故障注入 | 记录 D15-deepen-006 |

## 风险与证据矩阵（D15-deepen-006）

| 检查维度 | 「深化：UART 收发、DMA 与错误标志：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-006） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D15-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-006 |

## 常见误区（D15-deepen-006）

1. **误区（D15-deepen-006）：** 在「深化：UART 收发、DMA 与错误标志：R03…」中把「检查清单与验收门禁：围绕「UART 收发、DMA 与错误标志：R03…」当成口号，没有写成可执行验收标准（D15-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D15-deepen-006）：** 处理「深化：UART 收发、DMA 与错误标志：R03…」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D15-deepen-006）；**纠正：** 为 D15-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-006）：** 撰写「深化：UART 收发、DMA 与错误标志：R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D15-deepen-006）；**纠正：** 回到 D15-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D15-deepen-006）：** 推进「深化：UART 收发、DMA 与错误标志：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-006）；**纠正：** 对 D15-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-006）：** 交付「深化：UART 收发、DMA 与错误标志：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-006）；**纠正：** 为 D15-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D15-deepen-006）

- [ ] 已写明「深化：UART 收发、DMA 与错误标志：R03 总线场景实战——检查清单与验收…」的范围、禁止项与完成定义（D15-deepen-006）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D15-deepen-006）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D15-deepen-006）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-006）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D15-deepen-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-006）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-006）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D15-deepen-006）

## 关联阅读（D15-deepen-006）

- R03 基础页：[r03-006-uart.md](r03-006-uart.md)
- 同模块关联：[r03-deepen-002-datasheet-cross-tool.md](r03-deepen-002-datasheet-cross-tool.md)
- 跨模块阅读 D18：[r03-001-task-brief.md](../d18-checklists-templates/r03-001-task-brief.md)（记录 D15-deepen-006）
- 专栏入口：[index.mdx](../index.mdx)（记录 D15-deepen-006）

## 资料来源（D15-deepen-006）

以下来源用于「深化：UART 收发、DMA 与错误标志：R03…」口径核对（记录 D15-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
- ESP-IDF v5.5 ESP32-S3 reg_base.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-006）
