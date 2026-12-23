---
title: "深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析"
description: "规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-001-i2c-sensor-contract.md"
manual_ref: "ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 传感器读写驱动接口契约规格——规格变更与影响分析

把「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D03-deepen-001）。

## 事实锚点（D03-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D03-deepen-001 |
| 主题焦点 | 规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-001 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D03-deepen-001 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D03-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-001 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D03-deepen-001） · 记录 D03-deepen-001 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-001 |

## 场景拆解与适用边界（D03-deepen-001）

这条页面的唯一标识是 i2c-sensor-contract-change，主题为「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」。它强调先写清范围与禁止项，再用规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：总线驱动规格与验收」补规格变更… 驱动实现，避免把 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的未验证假设写成既成事实。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：总线驱动规格与验收」补规格变更…。若出现地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复，停止叠加补丁，回到最小复现并对照官方来源修正（编号 i2c-sensor-contract-change）。

场景补充（i2c-sensor-contract-change）：对象为 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），当前核验的版本与日期是 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-001） 记录，超过上限先缩小任务或压缩上下文（记录 D03-deepen-001）。

## 实践要点速览（D03-deepen-001）

1. **目标与边界。** 处理「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」时先把「规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：…」的完成定义写清：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……；范围之外的优化另开任务并保留基线。对象是 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），所有结论都要落到 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-deepen-001）。本页记录 D03-deepen-001 要求把「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-deepen-001）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：…」直接相关的片段。在 D03-deepen-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-001）。
3. **事实与参数。** 关键事实以 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-deepen-001）。在本页场景下，先确认 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000… 与硬件/仓库实际版本一致，再引用 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-deepen-001）。围绕 D03-deepen-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
4. **执行与步骤。** 落地「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」的结果。在 D03-deepen-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-001）。
5. **验证与证据。** 对「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」的验收要把抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动）。复验时对照验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-deepen-001）。在 D03-deepen-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-001）。
6. **风险与反例。** 风险侧重点检查地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-deepen-001）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-deepen-001）。本页记录 D03-deepen-001 要求把「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-deepen-001）。本页记录 D03-deepen-001 要求把「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」的适用边界、规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。在 D03-deepen-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-001）。

## 规格模板（D03-deepen-001）

```yaml
#  接口契约（记录 D03-deepen-001）：深化：I2C 传感器读写驱动 接口契约规格——规格变更与影响分析
spec_id: 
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
  - id: AC-360
    given: "目标板、SDK 与手册版本已记录在 D03-deepen-001"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…"
  - id: AC-361
    given: "注入 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-001）

| 阶段 | 「深化：I2C 传感器读写驱动接口契约规格——规格变更与…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h… | 记录 D03-deepen-001 |
| Plan | 先核对 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-001 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-001 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-001 |
| Verify | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复…；人工复核地址左移右移混淆、无上拉或电平不匹配… | 记录 D03-deepen-001 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号（D03-deepen-001） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR/TXDR；RP2040…（D03-deepen-001） |
| 时序约束 | 100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲（D03-deepen-001） |
| 手册依据与版本 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节（D03-deepen-001） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-001） |

## 核验对照表（D03-deepen-001）

| 检查维度 | 「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-001） |
| 风险样例 | 是否覆盖地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D03-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-001 |

## 典型失败与纠正（D03-deepen-001）

1. **误区（D03-deepen-001）：** 在「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」中把「规格变更与影响分析：围绕「I2C 传感器读写驱动接口契约规格：…」当成口号，没有写成可执行验收标准（D03-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D03-deepen-001）：** 处理「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」时忽略地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复的触发条件，只按顺利路径测试（D03-deepen-001）；**纠正：** 为 D03-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-001）：** 撰写「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-deepen-001）；**纠正：** 回到 D03-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-001）：** 推进「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-001）；**纠正：** 对 D03-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-001）：** 交付「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-001）；**纠正：** 为 D03-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D03-deepen-001）

- [ ] 已写明「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」的范围、禁止项与完成定义（D03-deepen-001）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-001）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-deepen-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-001）
- [ ] 已为地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复准备失败注入或反例检查（D03-deepen-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-001）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-001）

## 延伸与互链（D03-deepen-001）

- 基础页：[r03-001-i2c-sensor-contract.md](r03-001-i2c-sensor-contract.md)
- 同模块关联：[r03-deepen-024-uart-rs485-acceptance-rollback.md](r03-deepen-024-uart-rs485-acceptance-rollback.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-001）

## 参考来源（D03-deepen-001）

以下来源用于「深化：I2C 传感器读写驱动接口契约规格——规格变更与影响分析」口径核对（记录 D03-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-001）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-001）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-001）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-001）

---

**上一篇**：[CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收](./r03-030-can-fd-timing-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵](./r03-deepen-002-i2c-sensor-prd-adr-evidence.md)
