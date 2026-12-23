---
title: "STM32F2 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32F217ZGT6）"
description: "STM32F2 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设；适用 STM32F217ZGT6 与 STM32CubeF2 v1.9.0 / HAL v1.9.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F217ZGT6 / STM32CubeF2 v1.9.0 / HAL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9"
  - "ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32F2 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（STM32F217ZGT6）

> **适用型号/版本**：STM32F2（代表型号：STM32F217ZGT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.0 / HAL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F217ZGT6（STM32F2）
- 芯片/内核：Cortex-M3 120 MHz
- 存储/SDK 版本：128–1024 KB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.0 / HAL v1.9.x
- 文档版本：ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **电气与逻辑电平**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；目标（ESP32-S3）ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
2. **中断优先级与实时性** — STM32F4 侧：STM32F4 中断/RTOS：STM32CubeF4 v1.28.0 / HAL v1.28.x；ESP32-S3 侧：ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x；从 STM32F4 迁到 ESP32-S3 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
3. **引脚复用表与原理图核对**：源（STM32F4）STM32F4 引脚示例：PA0、PA1、PA2；目标（ESP32-S3）ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
4. **引脚/排针映射** — STM32F4 侧：源 STM32F4 代表引脚：PA0、PA1、PA2；ESP32-S3 侧：目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2；从 STM32F4 迁到 ESP32-S3 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核。
5. **存储与配置迁移**：源（STM32F4）STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（ESP32-S3）ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
6. **启动配置与下载** — STM32F4 侧：STM32F4 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；ESP32-S3 侧：ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG）；从 STM32F4 迁到 ESP32-S3 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
7. **RTC/低功耗时钟**：源（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
8. **GPIO 与外设 API** — STM32F4 侧：STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；ESP32-S3 侧：Arduino-ESP32：Arduino: pinMode(pin, OUTPUT); digitalWrite(pin, HIGH)；从 STM32F4 迁到 ESP32-S3 时执行并验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Arduino-ESP32 实现；保留统一超时/错误码。
9. **安全/量产配置与回归归档**：源（STM32F4）STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；目标（ESP32-S3）ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
10. **UART/I2C/SPI 外设参数** — STM32F4 侧：STM32F4 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；ESP32-S3 侧：ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；从 STM32F4 迁到 ESP32-S3 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
11. **时钟与主频**：源（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；目标（ESP32-S3）ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
12. **量产与恢复路径** — STM32F4 侧：源平台：STM32F4；ESP32-S3 侧：目标平台：ESP32-S3；从 STM32F4 迁到 ESP32-S3 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。

## 对照表

| 迁移项 | 源平台：STM32F4 | 目标平台：ESP32-S3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 电气与逻辑电平 | STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 中断优先级与实时性 | STM32F4 中断/RTOS：STM32CubeF4 v1.28.0 / HAL v1.28.x | ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 引脚复用表与原理图核对 | STM32F4 引脚示例：PA0、PA1、PA2 | ESP32-S3 引脚示例：GPIO0、GPIO1、GPIO2 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 引脚/排针映射 | 源 STM32F4 代表引脚：PA0、PA1、PA2 | 目标 ESP32-S3 代表引脚：GPIO0、GPIO1、GPIO2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Espressif ESP32-S3 Technical Reference Manual v1.8, Ch.4 GPIO / Ch.5 LEDC / Ch.7 RMT 复核 |
| 存储与配置迁移 | STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 启动配置与下载 | STM32F4 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK | ESP32-S3 启动/调试：GPIO0、GPIO39–42（JTAG） | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：ESP32-S3
# 主题：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设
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

用于 STM32F2 项目评审时，可按「从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 STM32F217ZGT6 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：**电气与逻辑电平**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；目标（ESP32-S3）ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；迁移动作/验。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F4 迁到 ESP32-S3）

- 从 STM32F4 迁到 ESP32-S3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F4 迁到 ESP32-S3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F4 迁到 ESP32-S3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F4 迁到 ESP32-S3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F4 迁到 ESP32-S3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions
- ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-f2-porting-001](./r01-stm32-f2-porting-001.md)

---

**上一篇**：[STM32F2 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32](./r01-stm32-f2-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 工具链命令速查表：OpenOCD 连接诊断（STM32F205RET6 · R0](./r01-stm32-f2-toolchain-001.md)
