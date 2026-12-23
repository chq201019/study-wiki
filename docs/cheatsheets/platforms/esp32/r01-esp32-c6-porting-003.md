---
title: "ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：UART/I2C/SPI 外设（ESP32-C6-DevKitM-1）"
description: "ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：UART/I2C/SPI 外设；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power"
  - "ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions"
  - "ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6：UART/I2C/SPI 外设（ESP32-C6-DevKitM-1）

> **适用型号/版本**：ESP32-C6（代表型号：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1（ESP32-C6）
- 芯片/内核：RISC-V 高性能核 160 MHz + 低功耗核 20 MHz
- 存储/SDK 版本：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- 表型/平台组：移植/验证（esp32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚复用表与原理图核对**：源（ESP32-S3）ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2；目标（ESP32-C6）ESP32-C6 引脚示例：GPIO0、GPIO1、GPIO2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
2. **启动配置与下载** — ESP32-S3 侧：ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG）；ESP32-C6 侧：ESP32-C6 启动/调试：GPIO9、GPIO12/13（USB Serial/JTAG）；从 ESP32-S3 迁到 ESP32-C6 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
3. **回归验证与验收**：源（ESP32-S3）源平台基线：ESP32-S3；目标（ESP32-C6）目标平台：ESP32-C6；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
4. **串口日志与可观测性** — ESP32-S3 侧：ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；ESP32-C6 侧：ESP32-C6：ESP-IDF v5.5.x / arduino-esp32 3.3.x；从 ESP32-S3 迁到 ESP32-C6 时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
5. **DMA 通道与缓存一致性**：源（ESP32-S3）ESP32-S3 存储/DMA：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；目标（ESP32-C6）ESP32-C6 存储/DMA：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
6. **错误码与诊断** — ESP32-S3 侧：ESP32-S3 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received；ESP32-C6 侧：ESP32-C6 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received；从 ESP32-S3 迁到 ESP32-C6 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
7. **GPIO 上电默认态与输出驱动**：源（ESP32-S3）ESP32-S3 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；输出能力见数据手册；目标（ESP32-C6）ESP32-C6 上电默认：3.3V 逻辑，GPIO 非 5V 容忍；LP GPIO0–GPIO7；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
8. **存储与配置迁移** — ESP32-S3 侧：ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；ESP32-C6 侧：ESP32-C6：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组）；从 ESP32-S3 迁到 ESP32-C6 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
9. **引脚/排针映射**：源（ESP32-S3）源 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；目标（ESP32-C6）目标 ESP32-C6 代表引脚：GPIO0、GPIO1、GPIO2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power 复核。
10. **GPIO 与外设 API** — ESP32-S3 侧：Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；ESP32-C6 侧：Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 ESP32-S3 迁到 ESP32-C6 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino-ESP32 实现；保留统一超时/错误码。
11. **UART/I2C/SPI 外设参数**：源（ESP32-S3）ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；目标（ESP32-C6）ESP32-C6 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
12. **量产与恢复路径** — ESP32-S3 侧：源平台：ESP32-S3；ESP32-C6 侧：目标平台：ESP32-C6；从 ESP32-S3 迁到 ESP32-C6 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。

## 对照表

| 迁移项 | 源平台：ESP32-S3 | 目标平台：ESP32-C6 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚复用表与原理图核对 | ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2 | ESP32-C6 引脚示例：GPIO0、GPIO1、GPIO2 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 启动配置与下载 | ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG） | ESP32-C6 启动/调试：GPIO9、GPIO12/13（USB Serial/JTAG） | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 回归验证与验收 | 源平台基线：ESP32-S3 | 目标平台：ESP32-C6 | 按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号 |
| 串口日志与可观测性 | ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x | ESP32-C6：ESP-IDF v5.5.x / arduino-esp32 3.3.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| DMA 通道与缓存一致性 | ESP32-S3 存储/DMA：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | ESP32-C6 存储/DMA：4/8 MB SPI Flash 可选；512 KB SRAM；支持外部 PSRAM（按模组） | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 错误码与诊断 | ESP32-S3 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received | ESP32-C6 示例：A fatal error occurred: Failed to connect to ESP32: No serial data received | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ESP32-C6
# 主题：从 ESP32-S3 迁到 ESP32-C6：UART/I2C/SPI 外设
# 安装/版本检查（ESP-IDF v5.5.x）
idf.py --version && python3 --version
# 设置目标芯片（ESP-IDF v5.5.x）
idf.py set-target esp32c6
# 工程配置（ESP-IDF v5.5.x）
idf.py menuconfig
# 配置另存/对比（ESP-IDF v5.5.x）
idf.py save-defconfig && idf.py menuconfig
```

## 使用与核验建议

把本表当作 ESP32-C6 的「从 ESP32-S3 迁到 ESP32-C6：UART/I2C/SPI 外设」检查单：硬件上先查 ESP32-C6-DevKitM-1 的引脚复用/电平与去耦，软件上再核对时钟、初始化顺序与错误处理，最后用逻辑分析仪或示波器复测。

## 易错点与边界条件

- 易错点：**引脚复用表与原理图核对**：源（ESP32-S3）ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2；目标（ESP32-C6）ESP32-C6 引脚示例：GPIO0、GPIO1、GPIO2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 ESP32-C6 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 ESP32-S3 迁到 ESP32-C6）

- 从 ESP32-S3 迁到 ESP32-C6 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 ESP32-S3 迁到 ESP32-C6 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 ESP32-S3 迁到 ESP32-C6 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 ESP32-S3 迁到 ESP32-C6 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 ESP32-S3 迁到 ESP32-C6 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.0, Ch.4 GPIO / Ch.5 Low Power
- ESP32-C6 Series Datasheet v1.2 (2024), Pin Definitions
- ESP-IDF v5.5 ESP-IDF Programming Guide, 802.15.4 / Thread / Wi-Fi 6
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-esp32-c6-porting-001](./r01-esp32-c6-porting-001.md)

---

**上一篇**：[ESP32-C6 移植/验证速查表：从 ESP32 classic 迁到 RP2040：时钟与延](./r01-esp32-c6-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 移植/验证速查表：从 ESP32-C2/C5/C61/H2/P4 迁到 ESP](./r01-esp32-c6-porting-004.md)
