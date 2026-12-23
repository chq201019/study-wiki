---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nucleo-L476RG）"
description: "STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器；适用 Nucleo-L476RG 与 STM32CubeL4 v1.18.1 / HAL v1.18.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / Nucleo-L476RG / STM32CubeL4 v1.18.1 / HAL v1.18.x"
sources:
  - "ST RM0351 STM32L4x5/x6 Reference Manual Rev 9"
  - "ST DS10198 STM32L476xx Datasheet Rev 9, Pin Definitions"
  - "ST STM32CubeL4 v1.18.1 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32F0 迁到 STM32G0：中断与定时器（Nucleo-L476RG）

> **适用型号/版本**：STM32L4/L4+（代表型号：Nucleo-L476RG）｜ **SDK/工具链**：STM32CubeL4 v1.18.1 / HAL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Nucleo-L476RG（STM32L4/L4+）
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz）
- 存储/SDK 版本：64 KB–2 MB Flash，16–640 KB SRAM；STM32CubeL4 v1.18.1 / HAL v1.18.x
- 文档版本：ST RM0351 STM32L4x5/x6 Reference Manual Rev 9
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **安全/量产配置与回归归档**：源（STM32F0）STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；目标（STM32G0）STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
2. **错误码与诊断** — STM32F0 侧：STM32F0 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；STM32G0 侧：STM32G0 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target；从 STM32F0 迁到 STM32G0 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
3. **串口日志与可观测性**：源（STM32F0）STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；目标（STM32G0）STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
4. **量产与恢复路径** — STM32F0 侧：源平台：STM32F0；STM32G0 侧：目标平台：STM32G0；从 STM32F0 迁到 STM32G0 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
5. **DMA、缓存与内存**：源（STM32F0）STM32F0 内存/存储：16–256 KB Flash，4–32 KB SRAM（按型号）；目标（STM32G0）STM32G0 内存/存储：16–512 KB Flash，8–144 KB SRAM；迁移动作/验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
6. **UART/I2C/SPI 外设参数** — STM32F0 侧：STM32F0 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；STM32G0 侧：STM32G0 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；从 STM32F0 迁到 STM32G0 时执行并验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
7. **引脚复用表与原理图核对**：源（STM32F0）STM32F0 引脚示例：PA0、PA1、PA2；目标（STM32G0）STM32G0 引脚示例：PA0、PA1、PA2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
8. **串口与总线引脚** — STM32F0 侧：STM32F0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；STM32G0 侧：STM32G0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；从 STM32F0 迁到 STM32G0 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
9. **ADC/PWM/定时器精度**：源（STM32F0）STM32F0：2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；目标（STM32G0）STM32G0：1.7–3.6V；GPIO 多数 5V 容忍（FT）；迁移动作/验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
10. **外设寄存器模型** — STM32F0 侧：源外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；STM32G0 侧：目标外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2）；从 STM32F0 迁到 STM32G0 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
11. **启动配置与下载**：源（STM32F0）STM32F0 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；目标（STM32G0）STM32G0 启动/调试：BOOT0（10k 下拉）+ NRST、PA13 SWDIO / PA14 SWCLK；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
12. **工具链构建** — STM32F0 侧：STM32F0：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；STM32G0 侧：STM32G0：`arm-none-eabi-gcc --version && arm-none-eabi-size --version`；从 STM32F0 迁到 STM32G0 时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。

## 对照表

| 迁移项 | 源平台：STM32F0 | 目标平台：STM32G0 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 安全/量产配置与回归归档 | STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x | STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 错误码与诊断 | STM32F0 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | STM32G0 示例：Error: Flash Download failed - Target DLL has been cancelled / Cannot access target | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 串口日志与可观测性 | STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x | STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x | 统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因 |
| 量产与恢复路径 | 源平台：STM32F0 | 目标平台：STM32G0 | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| DMA、缓存与内存 | STM32F0 内存/存储：16–256 KB Flash，4–32 KB SRAM（按型号） | STM32G0 内存/存储：16–512 KB Flash，8–144 KB SRAM | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| UART/I2C/SPI 外设参数 | STM32F0 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | STM32G0 外设示例：RCC 时钟控制（RCC_CR / RCC_PLLCFGR / RCC_CFGR / RCC_AHBxENR / RCC_APBxENR（L4/H7 等有 RCC_CRRCR/PLLCKSELR））；GPIO（GPIOx_MODER / OTYPER / OSPEEDR / PUPDR / IDR / ODR / BSRR / AFR[0:1]；F1: AFIO_MAPR/EVCR/MAPR2） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32G0
# 主题：从 STM32F0 迁到 STM32G0：中断与定时器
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

排查 STM32L4/L4+ 的「从 STM32F0 迁到 STM32G0：中断与定时器」问题时，先对照本表确认 Nucleo-L476RG 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：**安全/量产配置与回归归档**：源（STM32F0）STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；目标（STM32G0）STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x；迁移动作/验收：对比读保护/调试锁定/安全启动/。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32L4/L4+ 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F0 迁到 STM32G0）

- 从 STM32F0 迁到 STM32G0 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F0 迁到 STM32G0 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F0 迁到 STM32G0 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F0 迁到 STM32G0 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F0 迁到 STM32G0 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-stm32-l4-porting-001](./r01-stm32-l4-porting-001.md)

---

**上一篇**：[STM32L4/L4+ 移植/验证速查表：从 STM32F1 迁到 STM32L4/L4+：UA](./r01-stm32-l4-porting-003.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32L4/L4+ 工具链命令速查表：CubeIDE 无头构建（STM32L432KC](./r01-stm32-l4-toolchain-001.md)
