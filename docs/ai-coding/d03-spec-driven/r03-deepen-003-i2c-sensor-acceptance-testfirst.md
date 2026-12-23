---
title: "深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录"
description: "测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-003-i2c-sensor-acceptance.md"
manual_ref: "ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录

本页从工程落地角度处理「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」，重点是把「测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动）。本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D03-deepen-003）。

## 场景锚点与输入事实（D03-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D03-deepen-003 |
| 主题焦点 | 测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-003 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D03-deepen-003 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D03-deepen-003 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-003 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D03-deepen-003） · 记录 D03-deepen-003 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-003 |

## 场景拆解与适用边界（D03-deepen-003）

在标识 i2c-sensor-acceptance-testfirst 的记录中，我们围绕「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的版本，再把测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：总线驱动规格与验收」补规格变更… 拆成最小步骤，最后用证据表判断通过还是驳回。

本页 i2c-sensor-acceptance-testfirst 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：总线驱动规格与验收」补规格变更… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档核对并标注验证方式（记录 D03-deepen-003）。

记录 D03-deepen-003 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：总线驱动规格与验收」补规格变更… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 i2c-sensor-acceptance-testfirst。

## 关键结论（8 条）（D03-deepen-003）

1. **目标与边界。** 处理「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」时先把「测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：…」的完成定义写清：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……；范围之外的优化另开任务并保留基线。在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上执行前先固定版本与基线：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-deepen-003）。在 D03-deepen-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-003）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-deepen-003）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：…」直接相关的片段。在 D03-deepen-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-003）。
3. **事实与参数。** 参数侧先记录 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-deepen-003）。在本页场景下，先确认 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000… 与硬件/仓库实际版本一致，再引用 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-deepen-003）。在 D03-deepen-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-003）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 传感器读写驱动的规格、任务拆解、实现与验收证据（D03-deepen-003）」的原始目标重新拆分。对于 D03-deepen-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-003）。
5. **验证与证据。** 对「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」的验收要把抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」的遗留清单中跟踪到关闭；证据存放位置统一。在 D03-deepen-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-003）。
6. **风险与反例。** 在「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」中最容易踩的坑是地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-deepen-003）。对于 D03-deepen-003，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-003）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-003）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。本页记录 D03-deepen-003 要求把「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-deepen-003）。在 D03-deepen-003 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-003）。

## 规格模板（D03-deepen-003）

```gherkin
Feature: 深化：I2C 传感器读写驱动 验收标准与任务拆解——测试先行与红绿记录（记录 D03-deepen-003）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / RP2040 已按 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 I2C 传感器读写驱动 场景
    Then 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…
    And 保存命令输出、退出码与证据文件到记录 D03-deepen-003 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-003→AC-003→TEST-003→提交哈希→证据文件（D03-deepen-003）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-003）

| 阶段 | 「深化：I2C 传感器读写驱动验收标准与任务拆解——测试…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h… | 记录 D03-deepen-003 |
| Plan | 先核对 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-003 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-003 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-003 |
| Verify | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复…；人工复核地址左移右移混淆、无上拉或电平不匹配… | 记录 D03-deepen-003 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号（D03-deepen-003） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR/TXDR；RP2040…（D03-deepen-003） |
| 时序约束 | 100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲（D03-deepen-003） |
| 手册依据与版本 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节（D03-deepen-003） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-003） |

## 判定矩阵（D03-deepen-003）

| 检查维度 | 「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-003） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-003） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-003） |
| 风险样例 | 是否覆盖地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D03-deepen-003 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-003 |

## 反例与纠偏（D03-deepen-003）

1. **误区（D03-deepen-003）：** 在「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记…」中把「测试先行与红绿记录：围绕「I2C 传感器读写驱动验收标准与任务拆解：…」当成口号，没有写成可执行验收标准（D03-deepen-003）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D03-deepen-003）：** 处理「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记…」时忽略地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复的触发条件，只按顺利路径测试（D03-deepen-003）；**纠正：** 为 D03-deepen-003 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-003）：** 撰写「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-deepen-003）；**纠正：** 回到 D03-deepen-003 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-003）：** 推进「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-003）；**纠正：** 对 D03-deepen-003 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-003）：** 交付「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-003）；**纠正：** 为 D03-deepen-003 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D03-deepen-003）

- [ ] 已写明「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录」的范围、禁止项与完成定义（D03-deepen-003）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-003）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-deepen-003）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-003）
- [ ] 已为地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复准备失败注入或反例检查（D03-deepen-003）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-003）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-003）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-003）

## 相关页面（D03-deepen-003）

- 基础页：[r03-003-i2c-sensor-acceptance.md](r03-003-i2c-sensor-acceptance.md)
- 同模块关联：[r03-deepen-007-i2c-recovery-contract-dualreview.md](r03-deepen-007-i2c-recovery-contract-dualreview.md)（记录 D03-deepen-003）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-003）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-003）

## 来源与核验日期（D03-deepen-003）

以下来源用于「深化：I2C 传感器读写驱动验收标准与任务拆解——测试先行与红…」口径核对（记录 D03-deepen-003），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-003）

---

**上一篇**：[I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵](./r03-deepen-002-i2c-sensor-prd-adr-evidence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化](./r03-deepen-004-i2c-mux-contract-errorcontract.md)
