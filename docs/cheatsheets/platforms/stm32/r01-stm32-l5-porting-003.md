---
title: "STM32L5 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（Nucleo-L552ZE-Q）"
description: "STM32L5 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设；适用 Nucleo-L552ZE-Q 与 STM32CubeL5 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / Nucleo-L552ZE-Q / STM32CubeL5 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0432 STM32L552xx/562xx Reference Manual Rev 8"
  - "ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32L5 移植/验证速查表：从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设（Nucleo-L552ZE-Q）

> **适用型号/版本**：STM32L5（代表型号：Nucleo-L552ZE-Q）｜ **SDK/工具链**：STM32CubeL5 v1.6.0 / HAL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L552ZE-Q（STM32L5）
- 芯片/内核：Cortex-M33 110 MHz（TrustZone）
- 存储/SDK 版本：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断优先级与实时性**：源（STM32F4）STM32F4 中断/RTOS：STM32CubeF4 v1.28.0 / HAL v1.28.x；目标（ESP32-S3）ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
2. **串口与总线引脚** — STM32F4 侧：STM32F4：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；ESP32-S3 侧：ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18；从 STM32F4 迁到 ESP32-S3 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
3. **电气与逻辑电平**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；目标（ESP32-S3）ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
4. **安全/量产配置与回归归档** — STM32F4 侧：STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；ESP32-S3 侧：ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x；从 STM32F4 迁到 ESP32-S3 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **存储与配置迁移**：源（STM32F4）STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（ESP32-S3）ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
6. **烧录与调试** — STM32F4 侧：STM32F4：`STM32CubeMX -q project.ioc`；ESP32-S3 侧：ESP32-S3：`idf.py set-target esp32s3`；从 STM32F4 迁到 ESP32-S3 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
7. **UART/I2C/SPI 外设参数**：源（STM32F4）STM32F4 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（ESP32-S3）ESP32-S3 外设示例：GPIO / IO_MUX（GPIO_OUT_REG / GPIO_ENABLE_REG / IO_MUX_GPIOn_REG / GPIO_PINn_REG）；RTC_GPIO（RTC_GPIO_OUT_REG / RTC_GPIO_ENABLE_REG / RTC_GPIO_PAD_REG）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
8. **时钟与主频** — STM32F4 侧：STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；ESP32-S3 侧：ESP32-S3：Xtensa LX7 双核 240 MHz，向量指令 PIE；从 STM32F4 迁到 ESP32-S3 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
9. **ADC/PWM/定时器精度**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；目标（ESP32-S3）ESP32-S3：12-bit SAR ADC1(10 通道)/ADC2(10 通道)，无 DAC；USB OTG 1.1；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
10. **回归验证与验收** — STM32F4 侧：源平台基线：STM32F4；ESP32-S3 侧：目标平台：ESP32-S3；从 STM32F4 迁到 ESP32-S3 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
11. **DMA、缓存与内存**：源（STM32F4）STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（ESP32-S3）ESP32-S3 内存/存储：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
12. **DMA 通道与缓存一致性** — STM32F4 侧：STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP32-S3 侧：ESP32-S3 存储/DMA：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM；从 STM32F4 迁到 ESP32-S3 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。

## 对照表

| 迁移项 | 源平台：STM32F4 | 目标平台：ESP32-S3 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 中断优先级与实时性 | STM32F4 中断/RTOS：STM32CubeF4 v1.28.0 / HAL v1.28.x | ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 串口与总线引脚 | STM32F4：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX） | ESP32-S3：I2C GPIO8/GPIO9，SPI GPIO11/GPIO12，UART GPIO17/GPIO18 | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 电气与逻辑电平 | STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍 | ESP32-S3：3.3V 逻辑，GPIO 非 5V 容忍；VDD33 3.0–3.6V；USB D-/D+ 为 GPIO19/GPIO20 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 安全/量产配置与回归归档 | STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x | ESP32-S3：ESP-IDF v5.5.x / arduino-esp32 3.3.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 存储与配置迁移 | STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | ESP32-S3：8 MB Flash / 8 MB Octal PSRAM（N16R8）；N8R2 为 8 MB Flash / 2 MB Quad PSRAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 烧录与调试 | STM32F4：'STM32CubeMX -q project.ioc' | ESP32-S3：'idf.py set-target esp32s3' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |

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

排查 STM32L5 的「从 STM32F4 迁到 ESP32-S3：UART/I2C/SPI 外设」问题时，先对照本表确认 Nucleo-L552ZE-Q 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**中断优先级与实时性**：源（STM32F4）STM32F4 中断/RTOS：STM32CubeF4 v1.28.0 / HAL v1.28.x；目标（ESP32-S3）ESP32-S3 中断/RTOS：ESP-IDF v5.5.x / arduino-esp32 3.3.x；迁移动作/验收：重排中断优先级/向量表/。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F4 迁到 ESP32-S3）

- 从 STM32F4 迁到 ESP32-S3 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F4 迁到 ESP32-S3 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F4 迁到 ESP32-S3 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F4 迁到 ESP32-S3 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F4 迁到 ESP32-S3 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0432 STM32L552xx/562xx Reference Manual Rev 8
- ST DS12915 STM32L552xx Datasheet Rev 5, Pin Definitions
- ST STM32CubeL5 v1.6.0 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-l5-porting-001](./r01-stm32-l5-porting-001.md)

---

**上一篇**：[STM32L5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32](./r01-stm32-l5-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L5 工具链命令速查表：GDB 调试（STM32L552ZET6）](./r01-stm32-l5-toolchain-001.md)
