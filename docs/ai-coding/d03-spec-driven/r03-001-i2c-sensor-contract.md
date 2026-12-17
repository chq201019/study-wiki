---
title: "I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收"
description: "为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spec→Plan→Tas（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r03", "规格驱动开发", "新写"]
category: AI 辅助开发
round: R03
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

# I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收

围绕「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 接口契约规格…」。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D03-new-001）。

## 输入与约束锚点（D03-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D03-new-001 |
| 主题焦点 | 为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本，走通… · 记录 D03-new-001 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录 D03-new-001 · 记录 D03-new-001 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D03-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-001 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D03-new-001） · 记录 D03-new-001 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-001 |

## 场景拆解与适用边界（D03-new-001）

本页标识 i2c-sensor-contract（记录 D03-new-001）对应的工程场景是：I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收。它的价值不在于堆叠术语，而在于把 为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写 接口契约规格… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上的适用版本与边界。

团队复用时，把 i2c-sensor-contract 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-001），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上重复出现。

场景补充（i2c-sensor-contract）：对象为 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），当前核验的版本与日期是 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D03-new-001） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-001）。

## 核心结论（D03-new-001）

1. **目标与边界。** 处理「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」时先把「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写…」的完成定义写清：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……；范围之外的优化另开任务并保留基线。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），先对照 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-new-001）。 本页记录 D03-new-001 要求把「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档 的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-001）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」的每次判断都能回溯到原始证据。 对于 D03-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-001）。
3. **事实与参数。** 参数侧先记录 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-new-001）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-001。 对于 D03-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-001）。
4. **执行与步骤。** 落地「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-001）。 本页记录 D03-new-001 要求把「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」的验收要把 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-new-001）。 在 D03-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-001）。
6. **风险与反例。** 在「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」中最容易踩的坑是 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-001）。 在 D03-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-001）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-new-001）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D03-new-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-001）。 跨工具或跨版本迁移前，把「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）编写…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 在 D03-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-001）。

## 规格模板（D03-new-001）

```yaml
# R03 接口契约（记录 D03-new-001）：I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收
spec_id: R03-D03-001
interface:
  chip: "ESP32-S3 / STM32G4 / RP2040"
  pins: "SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…"
  registers: "ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5…"
  manual_ref: "ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000…"
  timing: "100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-330
    given: "目标板、SDK 与手册版本已记录在 D03-new-001"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…"
  - id: AC-331
    given: "注入 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-001）

| 阶段 | 「I2C 传感器读写驱动 接口契约规格：R03…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h… | 记录 D03-new-001 |
| Plan | 先核对 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-001 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-001 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-001 |
| Verify | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复…；人工复核 地址左移右移混淆、无上拉或电平不匹配… | 记录 D03-new-001 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号（D03-new-001） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR/TXDR；RP2040…（D03-new-001） |
| 时序约束 | 100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲（D03-new-001） |
| 手册依据与版本 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节（D03-new-001） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-001） |

## 记录与判定表（D03-new-001）

| 检查维度 | 「I2C 传感器读写驱动 接口契约规格：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-001） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D03-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-001 |

## 误区对照（D03-new-001）

1. **误区（D03-new-001）：** 在「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」中把「为 I2C 传感器读写驱动（ESP32-S3 / STM32G4 /…」当成口号，没有写成可执行验收标准（D03-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D03-new-001）：** 处理「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D03-new-001）；**纠正：** 为 D03-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-001）：** 撰写「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-new-001）；**纠正：** 回到 D03-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-001）：** 推进「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-001）；**纠正：** 对 D03-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-001）：** 交付「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-001）；**纠正：** 为 D03-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D03-new-001）

- [ ] 已写明「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-001）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-new-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-001）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D03-new-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-001）

## 延伸阅读（D03-new-001）

- R03 配套深化页：[r03-deepen-001-i2c-sensor-contract-change.md](r03-deepen-001-i2c-sensor-contract-change.md)
- 同模块关联：[r03-026-can-filter-prd-adr.md](r03-026-can-filter-prd-adr.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-001）

## 来源（D03-new-001）

以下来源用于「I2C 传感器读写驱动 接口契约规格：R03 总线驱动规格与验收」口径核对（记录 D03-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-001）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-001）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-001）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-001）
