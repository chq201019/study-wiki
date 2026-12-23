---
title: "STM32MP1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32MP157DAA1）"
description: "STM32MP1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射；适用 STM32MP157DAA1 与 OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157DAA1 / OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual Rev 7"
  - "ST RM0786 STM32MP135 Reference Manual Rev 1"
  - "ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32MP1 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射（STM32MP157DAA1）

> **适用型号/版本**：STM32MP1（代表型号：STM32MP157DAA1）｜ **SDK/工具链**：OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32MP157DAA1（STM32MP1）
- 芯片/内核：Cortex-A7 双核（Linux）+ Cortex-M4（实时）
- 存储/SDK 版本：外置 DDR3/DDR4 512 MB–1 GB；Flash 为 eMMC/SD/NAND；OpenSTLinux v5.1 / STM32CubeMP1 v1.6.0 / U-Boot 2023.x
- 文档版本：ST RM0436 STM32MP157 Reference Manual Rev 7
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设寄存器模型**：源（STM32F1）源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（STM32L4/L4+）目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
2. **DMA、缓存与内存** — STM32F1 侧：STM32F1 内存/存储：64–512 KB Flash，20–64 KB SRAM（按型号）；STM32L4/L4+ 侧：STM32L4/L4+ 内存/存储：64 KB–2 MB Flash，16–640 KB SRAM；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
3. **时钟与主频**：源（STM32F1）STM32F1：Cortex-M3 72 MHz；目标（STM32L4/L4+）STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz）；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
4. **安全/量产配置与回归归档** — STM32F1 侧：STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；STM32L4/L4+ 侧：STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
5. **启动配置与下载**：源（STM32F1）STM32F1 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；目标（STM32L4/L4+）STM32L4/L4+ 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
6. **ADC/PWM/定时器精度** — STM32F1 侧：STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；STM32L4/L4+ 侧：STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT）；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
7. **回归验证与验收**：源（STM32F1）源平台基线：STM32F1；目标（STM32L4/L4+）目标平台：STM32L4/L4+；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
8. **低功耗与唤醒** — STM32F1 侧：STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍，按 SDK 低功耗模式配置；STM32L4/L4+ 侧：STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT），按 SDK 低功耗模式配置；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
9. **工具链构建**：源（STM32F1）STM32F1：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；目标（STM32L4/L4+）STM32L4/L4+：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
10. **电气与逻辑电平** — STM32F1 侧：STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍；STM32L4/L4+ 侧：STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT）；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
11. **GPIO 与外设 API**：源（STM32F1）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；目标（STM32L4/L4+）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码。
12. **中断优先级与实时性** — STM32F1 侧：STM32F1 中断/RTOS：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容；STM32L4/L4+ 侧：STM32L4/L4+ 中断/RTOS：STM32CubeL4 v1.18.1 / HAL v1.18.x；从 STM32F1 迁到 STM32L4/L4+ 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。

## 对照表

| 迁移项 | 源平台：STM32F1 | 目标平台：STM32L4/L4+ | 迁移动作/验收 |
| --- | --- | --- | --- |
| 外设寄存器模型 | 源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |
| DMA、缓存与内存 | STM32F1 内存/存储：64–512 KB Flash，20–64 KB SRAM（按型号） | STM32L4/L4+ 内存/存储：64 KB–2 MB Flash，16–640 KB SRAM | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 时钟与主频 | STM32F1：Cortex-M3 72 MHz | STM32L4/L4+：Cortex-M4F 80 MHz（L4+ 120 MHz） | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| 安全/量产配置与回归归档 | STM32F1：STM32CubeF1 v1.8.6 / HAL v1.8.x / StdPeriph 兼容 | STM32L4/L4+：STM32CubeL4 v1.18.1 / HAL v1.18.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 启动配置与下载 | STM32F1 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK | STM32L4/L4+ 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |
| ADC/PWM/定时器精度 | STM32F1：2.0–3.6V；GPIO 多数 5V 容忍（FT），模拟引脚非 5V 容忍 | STM32L4/L4+：1.71–3.6V；GPIO 多数 5V 容忍（FT） | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |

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

本表用于 STM32MP1 的「从 STM32F1 迁到 STM32L4/L4+：GPIO 与引脚映射」核对：先确认供电/共地与 STM32MP157DAA1 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**外设寄存器模型**：源（STM32F1）源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPE。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32MP1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F1 迁到 STM32L4/L4+）

- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F1 迁到 STM32L4/L4+ 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual Rev 7
- ST RM0786 STM32MP135 Reference Manual Rev 1
- ST STM32MPU OpenSTLinux Developer Guide & Wiki（2026-12 核验）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-mp1-porting-002](./r01-stm32-mp1-porting-002.md)

---

**上一篇**：[STM32MP1 引脚映射速查表：串口/总线默认引脚（STM32MP1）（STM32MP157D](./r01-stm32-mp1-pinout-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32MP1 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM3](./r01-stm32-mp1-porting-002.md)
