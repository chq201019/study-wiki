---
title: "STM32U0/U5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：UART/I2C/SPI 外设（STM32U575ZIT6）"
description: "STM32U0/U5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：UART/I2C/SPI 外设；适用 STM32U575ZIT6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32U0/U5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：UART/I2C/SPI 外设（STM32U575ZIT6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U575ZIT6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设寄存器模型**：源（STM32L4/L4+）源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（STM32U0/U5）目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
2. **错误码与诊断** — STM32L4/L4+ 侧：STM32L4/L4+ 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；STM32U0/U5 侧：STM32U0/U5 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
3. **DMA 通道与缓存一致性**：源（STM32L4/L4+）STM32L4/L4+ 存储/DMA：64 KB–2 MB Flash，16–640 KB SRAM；目标（STM32U0/U5）STM32U0/U5 存储/DMA：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
4. **串口与总线引脚** — STM32L4/L4+ 侧：STM32L4/L4+：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；STM32U0/U5 侧：STM32U0/U5：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
5. **烧录与调试**：源（STM32L4/L4+）STM32L4/L4+：`STM32CubeMX -q project.ioc`；目标（STM32U0/U5）STM32U0/U5：`STM32CubeMX -q project.ioc`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
6. **ADC/PWM/定时器精度** — STM32L4/L4+ 侧：STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT）；STM32U0/U5 侧：STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT）；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
7. **引脚/排针映射**：源（STM32L4/L4+）源 STM32L4/L4+ 代表引脚：PA0、PA1、PA2；目标（STM32U0/U5）目标 STM32U0/U5 代表引脚：PA0、PA1、PA2；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 ST RM0456 STM32U575/585 Reference Manual Rev 5 复核。
8. **工具链构建** — STM32L4/L4+ 侧：STM32L4/L4+：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；STM32U0/U5 侧：STM32U0/U5：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
9. **电气与逻辑电平**：源（STM32L4/L4+）STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT）；目标（STM32U0/U5）STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT）；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
10. **量产与恢复路径** — STM32L4/L4+ 侧：源平台：STM32L4/L4+；STM32U0/U5 侧：目标平台：STM32U0/U5；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
11. **引脚复用表与原理图核对**：源（STM32L4/L4+）STM32L4/L4+ 引脚示例：PA0、PA1、PA2；目标（STM32U0/U5）STM32U0/U5 引脚示例：PA0、PA1、PA2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
12. **时钟与主频** — STM32L4/L4+ 侧：STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz）；STM32U0/U5 侧：STM32U0/U5：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。

## 对照表

| 迁移项 | 源平台：STM32L4/L4+ | 目标平台：STM32U0/U5 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 外设寄存器模型 | 源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| 错误码与诊断 | STM32L4/L4+ 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | STM32U0/U5 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| DMA 通道与缓存一致性 | STM32L4/L4+ 存储/DMA：64 KB–2 MB Flash，16–640 KB SRAM | STM32U0/U5 存储/DMA：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号） | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 串口与总线引脚 | STM32L4/L4+：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX） | STM32U0/U5：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 烧录与调试 | STM32L4/L4+：'STM32CubeMX -q project.ioc' | STM32U0/U5：'STM32CubeMX -q project.ioc' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| ADC/PWM/定时器精度 | STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT） | STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT） | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32U0/U5
# 主题：从 STM32L4/L4+ 迁到 STM32U0/U5：UART/I2C/SPI 外设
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

本表用于 STM32U0/U5 的「从 STM32L4/L4+ 迁到 STM32U0/U5：UART/I2C/SPI 外设」核对：先确认供电/共地与 STM32U575ZIT6 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**外设寄存器模型**：源（STM32L4/L4+）源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER /。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32L4/L4+ 迁到 STM32U0/U5）

- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0456 STM32U575/585 Reference Manual Rev 5
- ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet
- ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-u0-u5-porting-001](./r01-stm32-u0-u5-porting-001.md)

---

**上一篇**：[STM32U0/U5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（ST](./r01-stm32-u0-u5-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 工具链命令速查表：probe-rs 烧录（STM32U031C8T6](./r01-stm32-u0-u5-toolchain-001.md)
