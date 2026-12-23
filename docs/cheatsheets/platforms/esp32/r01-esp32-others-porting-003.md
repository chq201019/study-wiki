---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：UART/I2C/SPI 外设（ESP32-C61）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：UART/I2C/SPI 外设；适用 ESP32-C61 与 ESP-IDF v5.5.x（按型号支持矩阵）。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C61 / ESP-IDF v5.5.x（按型号支持矩阵）"
sources:
  - "Espressif ESP32-C2 Technical Reference Manual v1.x"
  - "Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet"
  - "Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：UART/I2C/SPI 外设（ESP32-C61）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表型号：ESP32-C61）｜ **SDK/工具链**：ESP-IDF v5.5.x（按型号支持矩阵） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C61（ESP32-C2/C5/C61/H2/P4）
- 芯片/内核：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）
- 存储/SDK 版本：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP-IDF v5.5.x（按型号支持矩阵）
- 文档版本：Espressif ESP32-C2 Technical Reference Manual v1.x
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **RTC/低功耗时钟**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
2. **引脚/排针映射** — ESP32-C2/C5/C61/H2/P4 侧：源 ESP32-C2/C5/C61/H2/P4 代表引脚：GPIO0、GPIO1、GPIO2；ESP32-S3 侧：目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核。
3. **低功耗与唤醒**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍，按 SDK 低功耗模式配置；目标（ESP32-S3）ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
4. **UART/I2C/SPI 外设参数** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；ESP32-S3 侧：ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
5. **回归验证与验收**：源（ESP32-C2/C5/C61/H2/P4）源平台基线：ESP32-C2/C5/C61/H2/P4；目标（ESP32-S3）目标平台：ESP32-S3；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
6. **电气与逻辑电平** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍；ESP32-S3 侧：ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
7. **DMA、缓存与内存**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4 内存/存储：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；目标（ESP32-S3）ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
8. **量产与恢复路径** — ESP32-C2/C5/C61/H2/P4 侧：源平台：ESP32-C2/C5/C61/H2/P4；ESP32-S3 侧：目标平台：ESP32-S3；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
9. **串口与总线引脚**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：I2C GPIO4/GPIO5，SPI GPIO6/GPIO2，UART GPIO16/GPIO17；目标（ESP32-S3）ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
10. **存储与配置迁移** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP32-S3 侧：ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
11. **外设寄存器模型**：源（ESP32-C2/C5/C61/H2/P4）源外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（ESP32-S3）目标外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
12. **DMA 通道与缓存一致性** — ESP32-C2/C5/C61/H2/P4 侧：ESP32-C2/C5/C61/H2/P4 存储/DMA：Flash/PSRAM 容量按具体模组型号；P4 支持大容量 PSRAM 与 MIPI-DSI/CSI；ESP32-S3 侧：ESP32-S3 存储/DMA：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。

## 对照表

| 迁移项 | 源平台：ESP32-C2/C5/C61/H2/P4 | 目标平台：ESP32-S3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| RTC/低功耗时钟 | ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号） | ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| 引脚/排针映射 | 源 ESP32-C2/C5/C61/H2/P4 代表引脚：GPIO0、GPIO1、GPIO2 | 目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核 |
| 低功耗与唤醒 | ESP32-C2/C5/C61/H2/P4：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍，按 SDK 低功耗模式配置 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| UART/I2C/SPI 外设参数 | ESP32-C2/C5/C61/H2/P4 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG） | ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 回归验证与验收 | 源平台基线：ESP32-C2/C5/C61/H2/P4 | 目标平台：ESP32-S3 | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 电气与逻辑电平 | ESP32-C2/C5/C61/H2/P4：3.3V 逻辑；P4 为高性能应用处理器，GPIO 非 5V 容忍 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ESP32-S3
# 主题：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：UART/I2C/SPI 外设
# 安装/版本检查（ESP-IDF v5.5.x）
idf.py --version && python3 --version
# 设置目标芯片（ESP-IDF v5.5.x）
idf.py set-target esp32s3
# 工程配置（ESP-IDF v5.5.x）
idf.py menuconfig
# 配置另存/对比（ESP-IDF v5.5.x）
idf.py save-defconfig && idf.py menuconfig
```

## 使用与核验建议

排查 ESP32-C2/C5/C61/H2/P4 的「从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3：UART/I2C/SPI 外设」问题时，先对照本表确认 ESP32-C61 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**RTC/低功耗时钟**：源（ESP32-C2/C5/C61/H2/P4）ESP32-C2/C5/C61/H2/P4：RISC-V 单核/多核（C2/C5/C61/H2/P4 按型号）；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：迁移 32.。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C2/C5/C61/H2/P4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3）

- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-C2/C5/C61/H2/P4 迁到 ESP32-S3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Espressif ESP32-C2 Technical Reference Manual v1.x
- Espressif ESP32-C5 Technical Reference Manual v0.5+ / Datasheet
- Espressif ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（2026-12 核验）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-esp32-others-porting-001](./r01-esp32-others-porting-001.md)

---

**上一篇**：[ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁](./r01-esp32-others-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C2/C5/C61](./r01-esp32-others-porting-004.md)
