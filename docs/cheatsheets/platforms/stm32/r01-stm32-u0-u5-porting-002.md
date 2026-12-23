---
title: "STM32U0/U5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32U083RCT6）"
description: "STM32U0/U5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时；适用 STM32U083RCT6 与 STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U083RCT6 / STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0"
sources:
  - "ST RM0456 STM32U575/585 Reference Manual Rev 5"
  - "ST RM0503 STM32U031 Reference Manual Rev 1 / Datasheet"
  - "ST STM32CubeU5 v1.7.0 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32U0/U5 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32U083RCT6）

> **适用型号/版本**：STM32U0/U5（代表型号：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32U083RCT6（STM32U0/U5）
- 芯片/内核：Cortex-M0+（U0）/ Cortex-M33（U5）160 MHz
- 存储/SDK 版本：32 KB–4 MB Flash，8–2.5 MB SRAM（按型号）；STM32CubeU5 v1.7.0 / STM32CubeU0 v1.1.0
- 文档版本：ST RM0456 STM32U575/585 Reference Manual Rev 5
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **DMA 通道与缓存一致性**：源（STM32F4）STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（RP2040）RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
2. **低功耗与唤醒** — STM32F4 侧：STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍，按 SDK 低功耗模式配置；RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置；从 STM32F4 迁到 RP2040 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
3. **GPIO 上电默认态与输出驱动**：源（STM32F4）STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册；目标（RP2040）RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
4. **ADC/PWM/定时器精度** — STM32F4 侧：STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；RP2040 侧：RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；从 STM32F4 迁到 RP2040 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
5. **UART/I2C/SPI 外设参数**：源（STM32F4）STM32F4 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；目标（RP2040）RP2040 外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
6. **启动配置与下载** — STM32F4 侧：STM32F4 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；RP2040 侧：RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针）；从 STM32F4 迁到 RP2040 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
7. **回归验证与验收**：源（STM32F4）源平台基线：STM32F4；目标（RP2040）目标平台：RP2040；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
8. **量产与恢复路径** — STM32F4 侧：源平台：STM32F4；RP2040 侧：目标平台：RP2040；从 STM32F4 迁到 RP2040 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
9. **时钟与主频**：源（STM32F4）STM32F4：Cortex-M4F 84–180 MHz（F407 168 MHz）；目标（RP2040）RP2040：双核 Cortex-M0+ 133 MHz；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
10. **外设寄存器模型** — STM32F4 侧：源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；RP2040 侧：目标外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ）；从 STM32F4 迁到 RP2040 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
11. **DMA、缓存与内存**：源（STM32F4）STM32F4 内存/存储：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（RP2040）RP2040 内存/存储：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
12. **存储与配置迁移** — STM32F4 侧：STM32F4：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；RP2040 侧：RP2040：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；从 STM32F4 迁到 RP2040 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。

## 对照表

| 迁移项 | 源平台：STM32F4 | 目标平台：RP2040 | 迁移动作/验收 |
| --- | --- | --- | --- |
| DMA 通道与缓存一致性 | STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） | RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 低功耗与唤醒 | STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍，按 SDK 低功耗模式配置 | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| GPIO 上电默认态与输出驱动 | STM32F4 上电默认：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍；输出能力见数据手册 | RP2040 上电默认：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| ADC/PWM/定时器精度 | STM32F4：1.8–3.6V；GPIO 多数 5V 容忍（FT），ADC 引脚非 5V 容忍 | RP2040：3.3V 逻辑（GPIO 非 5V 容忍）；VSYS 1.8–5.5V | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| UART/I2C/SPI 外设参数 | STM32F4 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | RP2040 外设示例：PIO 状态机（PIO_CTRL / PIO_TXF0–3 / PIO_RXF0–3 / PIO_INSTR_MEM0–31 / SMx_CLKDIV / SMx_EXECCTRL / SMx_SHIFTCTRL / SMx_PINCTRL）；GPIO 控制（GPIOx_CTRL（0x40014000+8*n）/ GPIO_OUT / GPIO_OE / GPIO_IN / GPIO_IRQ） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 启动配置与下载 | STM32F4 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK | RP2040 启动/调试：BOOTSEL、SWDIO/SWCLK（调试排针） | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |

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

把本表与相邻的引脚映射/外设/错误码表配合使用：STM32U0/U5 的「从 STM32F4 迁到 RP2040：时钟与延时」往往牵涉时钟、复用与电平三处约束，STM32U083RCT6 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：**DMA 通道与缓存一致性**：源（STM32F4）STM32F4 存储/DMA：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；目标（RP2040）RP2040 存储/DMA：264 KB SRAM + 2 MB QSPI Flash（Pico）；无内部 Flash；迁移动作/验收：。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32U0/U5 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F4 迁到 RP2040）

- 从 STM32F4 迁到 RP2040 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F4 迁到 RP2040 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F4 迁到 RP2040 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F4 迁到 RP2040 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F4 迁到 RP2040 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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

**上一篇**：[STM32U0/U5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5](./r01-stm32-u0-u5-porting-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32U0/U5 移植/验证速查表：从 STM32L4/L4+ 迁到 STM32U0/U5](./r01-stm32-u0-u5-porting-003.md)
