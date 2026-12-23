---
title: "STM32F2 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F205RET6）"
description: "STM32F2 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射；适用 STM32F205RET6 与 STM32CubeF2 v1.9.0 / HAL v1.9.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RET6 / STM32CubeF2 v1.9.0 / HAL v1.9.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9"
  - "ST DS6329 STM32F205xx/207xx Datasheet Rev 12, Pin Definitions"
  - "ST STM32CubeF2 v1.9.0 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32F2 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32F205RET6）

> **适用型号/版本**：STM32F2（代表型号：STM32F205RET6）｜ **SDK/工具链**：STM32CubeF2 v1.9.0 / HAL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F205RET6（STM32F2）
- 芯片/内核：Cortex-M3 120 MHz
- 存储/SDK 版本：128–1024 KB Flash，64–128 KB SRAM；STM32CubeF2 v1.9.0 / HAL v1.9.x
- 文档版本：ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual Rev 9
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **启动配置与下载**：源（STM32F1）STM32F1 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；目标（STM32L4/L4+）STM32L4/L4+ 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
2. **引脚/排针映射** — STM32F1 侧：源 STM32F1 代表引脚：PA0、PA1、PA2；STM32L4/L4+ 侧：目标 STM32L4/L4+ 代表引脚：PA0、PA1、PA2；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0351 STM32L4x5/x6 Reference Manual Rev 9 复核。
3. **存储与配置迁移**：源（STM32F1）STM32F1：64–512 KB Flash，20–64 KB SRAM（按型号）；目标（STM32L4/L4+）STM32L4/L4+：64 KB–2 MB Flash，16–640 KB SRAM；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
4. **引脚复用表与原理图核对** — STM32F1 侧：STM32F1 引脚示例：PA0、PA1、PA2；STM32L4/L4+ 侧：STM32L4/L4+ 引脚示例：PA0、PA1、PA2；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
5. **量产与恢复路径**：源（STM32F1）源平台：STM32F1；目标（STM32L4/L4+）目标平台：STM32L4/L4+；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
6. **安全/量产配置与回归归档** — STM32F1 侧：STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；STM32L4/L4+ 侧：STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
7. **时钟与主频**：源（STM32F1）STM32F1：Cortex-M3 72 MHz；目标（STM32L4/L4+）STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz）；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
8. **回归验证与验收** — STM32F1 侧：源平台基线：STM32F1；STM32L4/L4+ 侧：目标平台：STM32L4/L4+；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
9. **UART/I2C/SPI 外设参数**：源（STM32F1）STM32F1 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（STM32L4/L4+）STM32L4/L4+ 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
10. **DMA 通道与缓存一致性** — STM32F1 侧：STM32F1 存储/DMA：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32L4/L4+ 侧：STM32L4/L4+ 存储/DMA：64 KB–2 MB Flash，16–640 KB SRAM；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
11. **串口与总线引脚**：源（STM32F1）STM32F1：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；目标（STM32L4/L4+）STM32L4/L4+：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
12. **外设寄存器模型** — STM32F1 侧：源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；STM32L4/L4+ 侧：目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。

## 对照表

| 迁移项 | 源平台：STM32F1 | 目标平台：STM32L4/L4+ | 迁移动作/验收 |
| --- | --- | --- | --- |
| 启动配置与下载 | STM32F1 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK | STM32L4/L4+ 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| 引脚/排针映射 | 源 STM32F1 代表引脚：PA0、PA1、PA2 | 目标 STM32L4/L4+ 代表引脚：PA0、PA1、PA2 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0351 STM32L4x5/x6 Reference Manual Rev 9 复核 |
| 存储与配置迁移 | STM32F1：64–512 KB Flash，20–64 KB SRAM（按型号） | STM32L4/L4+：64 KB–2 MB Flash，16–640 KB SRAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 引脚复用表与原理图核对 | STM32F1 引脚示例：PA0、PA1、PA2 | STM32L4/L4+ 引脚示例：PA0、PA1、PA2 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 量产与恢复路径 | 源平台：STM32F1 | 目标平台：STM32L4/L4+ | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| 安全/量产配置与回归归档 | STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 | STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32L4/L4+
# 主题：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射
# 工具链版本（GNU Arm Embedded 13.x / STM32CubeIDE 1.19.x）
arm-none-eabi-gcc --version && arm-none-eabi-size --version
# STM32CubeMX 生成（STM32CubeMX v6.14.x）
STM32CubeMX -q project.ioc
# CubeIDE 无头构建（STM32CubeIDE v1.19.x）
stm32cubeide --launcher.suppressErrors -nosplash -application org.eclipse.cdt.managedbuilder.core.headlessbuild -data ws -import . -build MyProject/Debug
# CMake 配置构建（CMake 3.25+ / Ninja 1.11+）
cmake -B build -G Ninja -DCMAKE_TOOLCHAIN_FILE=cmake/arm-none-eabi.cmake && cmake --build build -j
```

## 使用与核验建议

在 STM32F205RET6 上落实「从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**启动配置与下载**：源（STM32F1）STM32F1 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；目标（STM32L4/L4+）STM32L4/L4+ 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；迁移动。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32F2 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F1 迁到 STM32L4/L4+）

- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-stm32-f2-porting-002](./r01-stm32-f2-porting-002.md)

---

**上一篇**：[STM32F2 引脚映射速查表：PB12–PB15（STM32F207ZGT6](./r01-stm32-f2-pinout-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32F2 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32](./r01-stm32-f2-porting-002.md)
