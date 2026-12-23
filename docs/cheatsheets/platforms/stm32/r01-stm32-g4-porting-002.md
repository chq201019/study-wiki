---
title: "STM32G4 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32G474RET6）"
description: "STM32G4 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时；适用 STM32G474RET6 与 STM32CubeG4 v1.6.0 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G474RET6 / STM32CubeG4 v1.6.0 / HAL v1.6.x"
sources:
  - "ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7"
  - "ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32G4 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32G474RET6）

> **适用型号/版本**：STM32G4（代表型号：STM32G474RET6）｜ **SDK/工具链**：STM32CubeG4 v1.6.0 / HAL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G474RET6（STM32G4）
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/HRTIM）
- 存储/SDK 版本：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.0 / HAL v1.6.x
- 文档版本：ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **存储与配置迁移**：源（STM32F4）STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（RP2040）RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
2. **DMA 通道与缓存一致性** — STM32F4 侧：STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；RP2040 侧：RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；从 STM32F4 迁到 RP2040 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
3. **GPIO 上电默认态与输出驱动**：源（STM32F4）STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册；目标（RP2040）RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
4. **时钟与主频** — STM32F4 侧：STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；RP2040 侧：RP2040：双核 Cortex-M0+ 133 MHz；从 STM32F4 迁到 RP2040 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
5. **引脚/排针映射**：源（STM32F4）源 STM32F4 代表引脚：PA0、PA1、PA2；目标（RP2040）目标 RP2040 代表引脚：GP0、GP1、GP2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals 复核。
6. **串口与总线引脚** — STM32F4 侧：STM32F4：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；RP2040 侧：RP2040：I2C GP0（I2C0_SDA）/GP1（I2C0_SCL），SPI GP3（SPI0_TX）/GP2（SPI0_SCK），UART GP0（UART0_TX）/GP1（UART0_RX）；从 STM32F4 迁到 RP2040 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
7. **DMA、缓存与内存**：源（STM32F4）STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（RP2040）RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
8. **烧录与调试** — STM32F4 侧：STM32F4：`STM32CubeMX -q project.ioc`；RP2040 侧：RP2040：`git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init`；从 STM32F4 迁到 RP2040 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
9. **安全/量产配置与回归归档**：源（STM32F4）STM32F4：STM32CubeF4 v1.28.0 / HAL v1.28.x；目标（RP2040）RP2040：pico-sdk v2.1.x / MicroPython v1.24.x / arduino-pico 4.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
10. **外设寄存器模型** — STM32F4 侧：源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；RP2040 侧：目标外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；从 STM32F4 迁到 RP2040 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
11. **电气与逻辑电平**：源（STM32F4）STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；目标（RP2040）RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
12. **工具链构建** — STM32F4 侧：STM32F4：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；RP2040 侧：RP2040：`arm-none-eabi-gcc --version && cmake --version && ninja --version`；从 STM32F4 迁到 RP2040 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。

## 对照表

| 迁移项 | 源平台：STM32F4 | 目标平台：RP2040 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 存储与配置迁移 | STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| DMA 通道与缓存一致性 | STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| GPIO 上电默认态与输出驱动 | STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册 | RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 时钟与主频 | STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz） | RP2040：双核 Cortex-M0+ 133 MHz | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 引脚/排针映射 | 源 STM32F4 代表引脚：PA0、PA1、PA2 | 目标 RP2040 代表引脚：GP0、GP1、GP2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Raspberry Pi RP2040 Datasheet (2024 版), Chapter 2 Pinout / Chapter 3 PIO / Chapter 4 Peripherals 复核 |
| 串口与总线引脚 | STM32F4：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX） | RP2040：I2C GP0（I2C0_SDA）/GP1（I2C0_SCL），SPI GP3（SPI0_TX）/GP2（SPI0_SCK），UART GP0（UART0_TX）/GP1（UART0_RX） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：RP2040
# 主题：从 STM32F4 迁到 RP2040：时钟与延时
# 工具链检查（pico-sdk v2.1.x / GCC 13.x）
arm-none-eabi-gcc --version && cmake --version && ninja --version
# 获取 SDK/子模块（pico-sdk v2.1.x）
git clone https://github.com/raspberrypi/pico-sdk.git && cd pico-sdk && git submodule update --init
# CMake 配置（pico-sdk v2.1.x / CMake 3.25+）
cmake -B build -G Ninja -DPICO_BOARD=pico -DPICO_PLATFORM=rp2040
# 构建（pico-sdk v2.1.x）
cmake --build build -j
```

## 使用与核验建议

阅读顺序建议：先看 12 个核心要点建立 STM32G4「从 STM32F4 迁到 RP2040：时钟与延时」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 STM32G474RET6 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：**存储与配置迁移**：源（STM32F4）STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（RP2040）RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：迁移分区表/链接脚本/EEPROM/N。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G4 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F4 迁到 RP2040）

- 从 STM32F4 迁到 RP2040 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F4 迁到 RP2040 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F4 迁到 RP2040 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F4 迁到 RP2040 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F4 迁到 RP2040 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0440 STM32G43x/44x/47x/48x/49x Reference Manual Rev 7
- ST DS12295 STM32G431x6/x8/xB Datasheet Rev 5, Pin Definitions
- ST STM32CubeG4 v1.6.0 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-g4-porting-003](./r01-stm32-g4-porting-003.md)

---

**上一篇**：[STM32G4 移植/验证速查表：从 STM32F4 迁到 STM32G4：GPIO 与引脚映射](./r01-stm32-g4-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G4 移植/验证速查表：从 STM32F4 迁到 STM32G4：UART/I2C/S](./r01-stm32-g4-porting-003.md)
