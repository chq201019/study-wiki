---
title: "深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵"
description: "验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-002-i2c-sensor-prd-adr.md"
manual_ref: "ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵

本页解决「深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵」中的具体环节——「验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D03-deepen-002）。

## 场景锚点与输入事实（D03-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D03-deepen-002 |
| 主题焦点 | 验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-002 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D03-deepen-002 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D03-deepen-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-002 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D03-deepen-002） · 记录 D03-deepen-002 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-002 |

## 场景拆解与适用边界（D03-deepen-002）

在标识 i2c-sensor-prd-adr-evidence 的记录中，我们围绕「深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 的版本，再把验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：… 拆成最小步骤，最后用证据表判断通过还是驳回。

若要把本页 i2c-sensor-prd-adr-evidence 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（记录 D03-deepen-002）。

对 i2c-sensor-prd-adr-evidence 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档的版本更新与条款变化，定期检查地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D03-deepen-002）。

## 关键结论（8 条）（D03-deepen-002）

1. **目标与边界。** 处理「深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵」时先把「验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」的完成定义写清：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……；范围之外的优化另开任务并保留基线。对象是 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），所有结论都要落到 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-deepen-002）。围绕 D03-deepen-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-002）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-deepen-002）。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵」的每次判断都能回溯到原始证据。对于 D03-deepen-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-002）。
3. **事实与参数。** 参数侧先记录 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-deepen-002）。在本页场景下，先确认 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000… 与硬件/仓库实际版本一致，再引用 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-deepen-002）。对于 D03-deepen-002，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-002）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 传感器读写驱动的规格、任务拆解、实现与验收证据（D03-deepen-002）」的原始目标重新拆分。围绕 D03-deepen-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-002）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-deepen-002）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-deepen-002）。围绕 D03-deepen-002 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-002）。
6. **风险与反例。** 风险侧重点检查地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-deepen-002）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-deepen-002）。在 D03-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-002）。
7. **权限、合规与成本。** 执行「验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-deepen-002）。本页记录 D03-deepen-002 要求把「深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵」的适用边界、验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包：…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。在 D03-deepen-002 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-002）。

## 规格模板（D03-deepen-002）

```markdown
# PRD + ADR 规格包（记录 D03-deepen-002）
## 背景与目标
- 目标：I2C 传感器读写驱动 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不修改与「验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD…」无关的模块
## 需求字段
- 引脚：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与…
- 寄存器：ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以…
- 手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址…
- 时序：100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复…
## ADR-001：方案选择（D03-deepen-002）
- 状态：验收证据链与追踪矩阵
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 地址左移右移混淆、无上拉或电平不匹配… 出现则回滚到基线提交
## 验收与证据
- 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-002）

| 阶段 | 「深化：I2C 传感器读写驱动 PRD 与 ADR…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h… | 记录 D03-deepen-002 |
| Plan | 先核对 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-002 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-002 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-002 |
| Verify | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复…；人工复核地址左移右移混淆、无上拉或电平不匹配… | 记录 D03-deepen-002 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号（D03-deepen-002） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR/TXDR；RP2040…（D03-deepen-002） |
| 时序约束 | 100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲（D03-deepen-002） |
| 手册依据与版本 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4 RM0440 I2C 章节（ST 官网当前版）；RP2040 数据手册 I2C 章节（D03-deepen-002） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-002） |

## 判定矩阵（D03-deepen-002）

| 检查维度 | 「深化：I2C 传感器读写驱动 PRD 与 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-002） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-002） |
| 风险样例 | 是否覆盖地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D03-deepen-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-002 |

## 反例与纠偏（D03-deepen-002）

1. **误区（D03-deepen-002）：** 在「深化：I2C 传感器读写驱动 PRD 与 ADR…」中把「验收证据链与追踪矩阵：围绕「I2C 传感器读写驱动 PRD 与 ADR 规格包…」当成口号，没有写成可执行验收标准（D03-deepen-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D03-deepen-002）：** 处理「深化：I2C 传感器读写驱动 PRD 与 ADR…」时忽略地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复的触发条件，只按顺利路径测试（D03-deepen-002）；**纠正：** 为 D03-deepen-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-002）：** 撰写「深化：I2C 传感器读写驱动 PRD 与 ADR…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-deepen-002）；**纠正：** 回到 D03-deepen-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-002）：** 推进「深化：I2C 传感器读写驱动 PRD 与 ADR…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-002）；**纠正：** 对 D03-deepen-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-002）：** 交付「深化：I2C 传感器读写驱动 PRD 与 ADR…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-002）；**纠正：** 为 D03-deepen-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D03-deepen-002）

- [ ] 已写明「深化：I2C 传感器读写驱动 PRD 与 ADR 规格包——验收证据链与追踪矩阵」的范围、禁止项与完成定义（D03-deepen-002）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-002）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-deepen-002）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-002）
- [ ] 已为地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复准备失败注入或反例检查（D03-deepen-002）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-002）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-002）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-002）

## 相关页面（D03-deepen-002）

- 基础页：[r03-002-i2c-sensor-prd-adr.md](r03-002-i2c-sensor-prd-adr.md)
- 同模块关联：[r03-deepen-004-i2c-mux-contract-errorcontract.md](r03-deepen-004-i2c-mux-contract-errorcontract.md)（记录 D03-deepen-002）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-002）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-002）

## 来源与核验日期（D03-deepen-002）

以下来源用于「深化：I2C 传感器读写驱动 PRD 与 ADR…」口径核对（记录 D03-deepen-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-002）

---

**上一篇**：[I2C 传感器读写驱动接口契约规格——规格变更与影响分析](./r03-deepen-001-i2c-sensor-contract-change.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录](./r03-deepen-003-i2c-sensor-acceptance-testfirst.md)
