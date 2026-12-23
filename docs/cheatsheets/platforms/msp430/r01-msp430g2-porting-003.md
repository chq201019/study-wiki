---
title: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：UART/I2C/SPI 外设（MSP430G2231）"
description: "MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：UART/I2C/SPI 外设；适用 MSP430G2231 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430G2 LaunchPad / MSP430G2231 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23"
sources:
  - "TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI"
  - "TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad 迁到 STM32L0：UART/I2C/SPI 外设（MSP430G2231）

> **适用型号/版本**：MSP430G2 LaunchPad（代表型号：MSP430G2231）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2231（MSP430G2 LaunchPad）
- 芯片/内核：16-bit RISC 16 MHz（MSP430G2553）
- 存储/SDK 版本：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23
- 文档版本：TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **安全/量产配置与回归归档**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；目标（STM32L0）STM32L0：STM32CubeL0 v1.13.0 / HAL v1.13.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
2. **存储与配置迁移** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；STM32L0 侧：STM32L0：16–192 KB Flash，2–20 KB SRAM；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
3. **时钟与主频**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553）；目标（STM32L0）STM32L0：Cortex-M0+ 32 MHz（超低功耗）；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
4. **错误码与诊断** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 示例：mspdebug: could not open device / no FET / Failed to connect to target；STM32L0 侧：STM32L0 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
5. **外设寄存器模型**：源（MSP430G2 LaunchPad）源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（STM32L0）目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
6. **UART/I2C/SPI 外设参数** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；STM32L0 侧：STM32L0 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
7. **GPIO 上电默认态与输出驱动**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad 上电默认：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑；输出能力见数据手册；目标（STM32L0）STM32L0 上电默认：1.65–3.6V；GPIO 多数 5V 容忍（FT）；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
8. **低功耗与唤醒** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad：1.8–3.6V（目标）；LaunchPad 5V USB 经稳压；GPIO 3.3V 逻辑，按 SDK 低功耗模式配置；STM32L0 侧：STM32L0：1.65–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
9. **量产与恢复路径**：源（MSP430G2 LaunchPad）源平台：MSP430G2 LaunchPad；目标（STM32L0）目标平台：STM32L0；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
10. **DMA 通道与缓存一致性** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 存储/DMA：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；STM32L0 侧：STM32L0 存储/DMA：16–192 KB Flash，2–20 KB SRAM；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
11. **中断与定时器**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553） 的中断/定时器体系；目标（STM32L0）STM32L0：Cortex-M0+ 32 MHz（超低功耗） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
12. **DMA、缓存与内存** — MSP430G2 LaunchPad 侧：MSP430G2 LaunchPad 内存/存储：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452）；STM32L0 侧：STM32L0 内存/存储：16–192 KB Flash，2–20 KB SRAM；从 MSP430G2 LaunchPad 迁到 STM32L0 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。

## 对照表

| 迁移项 | 源平台：MSP430G2 LaunchPad | 目标平台：STM32L0 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 安全/量产配置与回归归档 | MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23 | STM32L0：STM32CubeL0 v1.13.0 / HAL v1.13.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 存储与配置迁移 | MSP430G2 LaunchPad：16 KB Flash / 512 B RAM（G2553）；8 KB / 256 B（G2452） | STM32L0：16–192 KB Flash，2–20 KB SRAM | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 时钟与主频 | MSP430G2 LaunchPad：16-bit RISC 16 MHz（MSP430G2553） | STM32L0：Cortex-M0+ 32 MHz（超低功耗） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 错误码与诊断 | MSP430G2 LaunchPad 示例：mspdebug: could not open device / no FET / Failed to connect to target | STM32L0 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 外设寄存器模型 | 源外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | 目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| UART/I2C/SPI 外设参数 | MSP430G2 LaunchPad 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ） | STM32L0 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32L0
# 主题：从 MSP430G2 LaunchPad 迁到 STM32L0：UART/I2C/SPI 外设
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

阅读顺序建议：先看 12 个核心要点建立 MSP430G2 LaunchPad「从 MSP430G2 LaunchPad 迁到 STM32L0：UART/I2C/SPI 外设」边界，再查对照表定位引脚/寄存器/命令，最后按命令片段在 MSP430G2231 上小步验证并记录版本与日期。

## 易错点与边界条件

- 易错点：**安全/量产配置与回归归档**：源（MSP430G2 LaunchPad）MSP430G2 LaunchPad：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia 1.8.10E23；目标（STM32L0）STM32L0：STM32CubeL0 v1.13.0 / HAL v1.。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430G2 LaunchPad 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430G2 LaunchPad 迁到 STM32L0）

- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430G2 LaunchPad 迁到 STM32L0 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430G2x53 Datasheet SLAS735J, Pin Functions / ADC10 / Timer_A / USCI
- TI MSP430x2xx Family User's Guide SLAU144J, P1/P2 Registers & Clock System
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430g2-porting-005](./r01-msp430g2-porting-005.md)

---

**上一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430F5529 迁到 MSP](./r01-msp430g2-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430G2 LaunchPad 移植/验证速查表：从 MSP430G2 LaunchPad](./r01-msp430g2-porting-004.md)
