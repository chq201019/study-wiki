---
title: "I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收"
description: "为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spec→Plan→T（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收

面对「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与…」展开。本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D03-new-002）。

## 场景锚点与输入事实（D03-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D03-new-002 |
| 主题焦点 | 为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚/时序逐条附官方手册章节与版本，走通… · 记录 D03-new-002 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录 D03-new-002 · 记录 D03-new-002 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D03-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-002 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D03-new-002） · 记录 D03-new-002 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-002 |

## 场景拆解与适用边界（D03-new-002）

在标识 i2c-sensor-prd-adr 的记录中，我们围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的版本，再把为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR… 拆成最小步骤，最后用证据表判断通过还是驳回。

团队复用时，把 i2c-sensor-prd-adr 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-002），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上重复出现。

记录 D03-new-002 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 i2c-sensor-prd-adr。

## 关键结论（8 条）（D03-new-002）

1. **目标与边界。** 围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」，本页把「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 传感器读写驱动的规格、任务拆解、实现与验收证据（D03-new-002），不顺手改写无关模块。在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上执行前先固定版本与基线：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-new-002）。围绕 D03-new-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
2. **输入与上下文。** 为「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档为主来源，ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 作为核对字段与反例来源。长材料只保留与「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。在 D03-new-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
3. **事实与参数。** 本页涉及的事实字段包括 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-new-002）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-002。本页记录 D03-new-002 要求把「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 传感器读写驱动的规格、任务拆解、实现与验收证据（D03-new-002）」的原始目标重新拆分。本页记录 D03-new-002 要求把「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-002）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。本页记录 D03-new-002 要求把「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」中最容易踩的坑是地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-002）。本页记录 D03-new-002 要求把「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 PRD…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-new-002）。本页记录 D03-new-002 要求把「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-002）。本页结论只适用于已核验的 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-new-002）。对于 D03-new-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。

## 规格模板（D03-new-002）

```markdown
# PRD + ADR 规格包（记录 D03-new-002）
## 背景与目标
- 目标：I2C 传感器读写驱动 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不修改与「为 I2C 传感器读写驱动（ESP32-S3 /…」无关的模块
## 需求字段
- 引脚：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与…
- 寄存器：ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以…
- 手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址…
- 时序：100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复…
## ADR-001：方案选择（D03-new-002）
- 状态：提议/已接受（按评审记录）
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 地址左移右移混淆、无上拉或电平不匹配… 出现则回滚到基线提交
## 验收与证据
- 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-002）

| 阶段 | 「I2C 传感器读写驱动 PRD 与 ADR 规格包…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h… | 记录 D03-new-002 |
| Plan | 先核对 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-002 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-002 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-002 |
| Verify | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复…；人工复核地址左移右移混淆、无上拉或电平不匹配… | 记录 D03-new-002 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号（D03-new-002） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR/TXDR；RP2040…（D03-new-002） |
| 时序约束 | 100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲（D03-new-002） |
| 手册依据与版本 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节（D03-new-002） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-002） |

## 判定矩阵（D03-new-002）

| 检查维度 | 「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-002） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-002） |
| 风险样例 | 是否覆盖地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D03-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-002 |

## 反例与纠偏（D03-new-002）

1. **误区（D03-new-002）：** 在「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」中把「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 /…」当成口号，没有写成可执行验收标准（D03-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D03-new-002）：** 处理「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」时忽略地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复的触发条件，只按顺利路径测试（D03-new-002）；**纠正：** 为 D03-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-002）：** 撰写「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-new-002）；**纠正：** 回到 D03-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-002）：** 推进「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-002）；**纠正：** 对 D03-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-002）：** 交付「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-002）；**纠正：** 为 D03-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D03-new-002）

- [ ] 已写明「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-002）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-new-002）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-new-002）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-002）
- [ ] 已为地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复准备失败注入或反例检查（D03-new-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-002）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-002）

## 相关页面（D03-new-002）

- 配套深化页：[r03-deepen-002-i2c-sensor-prd-adr-evidence.md](r03-deepen-002-i2c-sensor-prd-adr-evidence.md)
- 同模块关联：[r03-029-can-fd-timing-prd-adr.md](r03-029-can-fd-timing-prd-adr.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-002）

## 来源与核验日期（D03-new-002）

以下来源用于「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」口径核对（记录 D03-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-002）

---

**上一篇**：[I2C 传感器读写驱动接口契约规格：总线驱动规格与验收](./r03-001-i2c-sensor-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 传感器读写驱动验收标准与任务拆解：总线驱动规格与验收](./r03-003-i2c-sensor-acceptance.md)
