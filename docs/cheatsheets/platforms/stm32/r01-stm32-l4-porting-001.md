---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：GPIO 与引脚映射（STM32L432KC）"
description: "STM32L4/L4+ 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：GPIO 与引脚映射；适用 STM32L432KC 与 STM32CubeL4 v1.18.1 / HAL v1.18.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L432KC / STM32CubeL4 v1.18.1 / HAL v1.18.x"
sources:
  - "ST RM0351 STM32L4x5/x6 Reference Manual Rev 9"
  - "ST DS10198 STM32L476xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeL4 v1.18.1 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5：GPIO 与引脚映射（STM32L432KC）

> **适用型号/版本**：STM32L4/L4+（代表型号：STM32L432KC）｜ **SDK/工具链**：STM32CubeL4 v1.18.1 / HAL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32L432KC（STM32L4/L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz）
- 存储/SDK 版本：64 KB–2 MB Flash，16–640 KB SRAM；STM32CubeL4 v1.18.1 / HAL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 Reference Manual Rev 9
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **低功耗与唤醒**：源（STM32L4/L4+）STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；目标（STM32U0/U5）STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
2. **ADC/PWM/定时器精度** — STM32L4/L4+ 侧：STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT）；STM32U0/U5 侧：STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT）；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
3. **外设寄存器模型**：源（STM32L4/L4+）源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（STM32U0/U5）目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
4. **DMA、缓存与内存** — STM32L4/L4+ 侧：STM32L4/L4+ 内存/存储：64 KB–2 MB Flash，16–640 KB SRAM；STM32U0/U5 侧：STM32U0/U5 内存/存储：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
5. **引脚复用表与原理图核对**：源（STM32L4/L4+）STM32L4/L4+ 引脚示例：PA0、PA1、PA2；目标（STM32U0/U5）STM32U0/U5 引脚示例：PA0、PA1、PA2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
6. **中断优先级与实时性** — STM32L4/L4+ 侧：STM32L4/L4+ 中断/RTOS：STM32CubeL4 v1.18.1 / HAL v1.18.x；STM32U0/U5 侧：STM32U0/U5 中断/RTOS：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
7. **串口日志与可观测性**：源（STM32L4/L4+）STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x；目标（STM32U0/U5）STM32U0/U5：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
8. **中断与定时器** — STM32L4/L4+ 侧：STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz） 的中断/定时器体系；STM32U0/U5 侧：STM32U0/U5：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz 的中断/定时器体系；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
9. **存储与配置迁移**：源（STM32L4/L4+）STM32L4/L4+：64 KB–2 MB Flash，16–640 KB SRAM；目标（STM32U0/U5）STM32U0/U5：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
10. **启动配置与下载** — STM32L4/L4+ 侧：STM32L4/L4+ 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；STM32U0/U5 侧：STM32U0/U5 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
11. **时钟与主频**：源（STM32L4/L4+）STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz）；目标（STM32U0/U5）STM32U0/U5：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
12. **DMA 通道与缓存一致性** — STM32L4/L4+ 侧：STM32L4/L4+ 存储/DMA：64 KB–2 MB Flash，16–640 KB SRAM；STM32U0/U5 侧：STM32U0/U5 存储/DMA：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；从 STM32L4/L4+ 迁到 STM32U0/U5 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。

## 对照表

| 迁移项 | 源平台：STM32L4/L4+ | 目标平台：STM32U0/U5 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 低功耗与唤醒 | STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置 | STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| ADC/PWM/定时器精度 | STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT） | STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT） | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| 外设寄存器模型 | 源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| DMA、缓存与内存 | STM32L4/L4+ 内存/存储：64 KB–2 MB Flash，16–640 KB SRAM | STM32U0/U5 内存/存储：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号） | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 引脚复用表与原理图核对 | STM32L4/L4+ 引脚示例：PA0、PA1、PA2 | STM32U0/U5 引脚示例：PA0、PA1、PA2 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 中断优先级与实时性 | STM32L4/L4+ 中断/RTOS：STM32CubeL4 v1.18.1 / HAL v1.18.x | STM32U0/U5 中断/RTOS：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32U0/U5
# 主题：从 STM32L4/L4+ 迁到 STM32U0/U5：GPIO 与引脚映射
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

在 STM32L432KC 上落实「从 STM32L4/L4+ 迁到 STM32U0/U5：GPIO 与引脚映射」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**低功耗与唤醒**：源（STM32L4/L4+）STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；目标（STM32U0/U5）STM32U0/U5：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；迁移动作/验收：列出 Sle。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L4/L4+ 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32L4/L4+ 迁到 STM32U0/U5）

- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32L4/L4+ 迁到 STM32U0/U5 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0351 STM32L4x5/x6 Reference Manual Rev 9
- ST DS10198 STM32L476xx Datasheet Rev 9, Pin Definitions
- ST STM32CubeL4 v1.18.1 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-l4-porting-002](./r01-stm32-l4-porting-002.md)

---

**上一篇**：[STM32L4/L4+ 引脚映射速查表：PA12（STM32L432KC）](./r01-stm32-l4-pinout-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（S](./r01-stm32-l4-porting-002.md)
