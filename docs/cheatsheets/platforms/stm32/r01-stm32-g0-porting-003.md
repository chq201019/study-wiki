---
title: "STM32G0 移植/验证速查表：从 STM32F0 迁到 STM32G0：UART/I2C/SPI 外设（STM32G0B1RET6）"
description: "STM32G0 移植/验证速查表：从 STM32F0 迁到 STM32G0：UART/I2C/SPI 外设；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.1 / HAL v1.6.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.1 / HAL v1.6.x"
sources:
  - "ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6"
  - "ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions"
  - "ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# STM32G0 移植/验证速查表：从 STM32F0 迁到 STM32G0：UART/I2C/SPI 外设（STM32G0B1RET6）

> **适用型号/版本**：STM32G0（代表型号：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.1 / HAL v1.6.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32G0B1RET6（STM32G0）
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储/SDK 版本：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.1 / HAL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- 表型/平台组：移植/验证（stm32）
- 核验日期：2026-12-16

## 12 个核心要点

1. **安全/量产配置与回归归档**：源（STM32F0）STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；目标（STM32G0）STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
2. **中断与定时器** — STM32F0 侧：STM32F0：Cortex-M0 48 MHz 的中断/定时器体系；STM32G0 侧：STM32G0：Cortex-M0+ 64 MHz 的中断/定时器体系；从 STM32F0 迁到 STM32G0 时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
3. **串口与总线引脚**：源（STM32F0）STM32F0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；目标（STM32G0）STM32G0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
4. **烧录与调试** — STM32F0 侧：STM32F0：`STM32CubeMX -q project.ioc`；STM32G0 侧：STM32G0：`STM32CubeMX -q project.ioc`；从 STM32F0 迁到 STM32G0 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
5. **RTC/低功耗时钟**：源（STM32F0）STM32F0：Cortex-M0 48 MHz；目标（STM32G0）STM32G0：Cortex-M0+ 64 MHz；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
6. **ADC/PWM/定时器精度** — STM32F0 侧：STM32F0：2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT）；STM32G0 侧：STM32G0：1.7–3.6V；GPIO 多数 5V 容忍（FT）；从 STM32F0 迁到 STM32G0 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
7. **量产与恢复路径**：源（STM32F0）源平台：STM32F0；目标（STM32G0）目标平台：STM32G0；迁移动作/验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
8. **回归验证与验收** — STM32F0 侧：源平台基线：STM32F0；STM32G0 侧：目标平台：STM32G0；从 STM32F0 迁到 STM32G0 时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
9. **引脚复用表与原理图核对**：源（STM32F0）STM32F0 引脚示例：PA0、PA1、PA2；目标（STM32G0）STM32G0 引脚示例：PA0、PA1、PA2；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
10. **时钟与主频** — STM32F0 侧：STM32F0：Cortex-M0 48 MHz；STM32G0 侧：STM32G0：Cortex-M0+ 64 MHz；从 STM32F0 迁到 STM32G0 时执行并验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
11. **GPIO 与外设 API**：源（STM32F0）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；目标（STM32G0）STM32 HAL：HAL: HAL_GPIO_Init(&hgpio); HAL_GPIO_WritePin(GPIOx, pin, GPIO_PIN_SET); HAL_GPIO_TogglePin；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 STM32 HAL 实现；保留统一超时/错误码。
12. **DMA 通道与缓存一致性** — STM32F0 侧：STM32F0 存储/DMA：16–256 KB Flash，4–32 KB SRAM（按型号）；STM32G0 侧：STM32G0 存储/DMA：16–512 KB Flash，8–144 KB SRAM；从 STM32F0 迁到 STM32G0 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。

## 对照表

| 迁移项 | 源平台：STM32F0 | 目标平台：STM32G0 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 安全/量产配置与回归归档 | STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x | STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| 中断与定时器 | STM32F0：Cortex-M0 48 MHz 的中断/定时器体系 | STM32G0：Cortex-M0+ 64 MHz 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 串口与总线引脚 | STM32F0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX） | STM32G0：I2C PB7（I2C1_SDA，重映射；F1 需 AFIO_MAPR）/PB6（I2C1_SCL，重映射；F1 需 AFIO_MAPR），SPI PA7（SPI1_MOSI）/PA5（SPI1_SCK），UART PA9（USART1_TX）/PA10（USART1_RX） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 烧录与调试 | STM32F0：'STM32CubeMX -q project.ioc' | STM32G0：'STM32CubeMX -q project.ioc' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| RTC/低功耗时钟 | STM32F0：Cortex-M0 48 MHz | STM32G0：Cortex-M0+ 64 MHz | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| ADC/PWM/定时器精度 | STM32F0：2.4–3.6V（VDDA 2.4–3.6V）；GPIO 多数 5V 容忍（FT） | STM32G0：1.7–3.6V；GPIO 多数 5V 容忍（FT） | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：STM32G0
# 主题：从 STM32F0 迁到 STM32G0：UART/I2C/SPI 外设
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

本页聚焦 STM32G0 的「从 STM32F0 迁到 STM32G0：UART/I2C/SPI 外设」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 STM32G0B1RET6 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**安全/量产配置与回归归档**：源（STM32F0）STM32F0：STM32CubeF0 v1.11.5 / HAL v1.11.x / Keil MDK 5.4x；目标（STM32G0）STM32G0：STM32CubeG0 v1.6.1 / HAL v1.6.x；迁移动作/验收：对比读保护/调试锁定/安全启动/。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 STM32G0 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 STM32F0 迁到 STM32G0）

- 从 STM32F0 迁到 STM32G0 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 STM32F0 迁到 STM32G0 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 STM32F0 迁到 STM32G0 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 STM32F0 迁到 STM32G0 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 STM32F0 迁到 STM32G0 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual Rev 6
- ST DS12288 STM32G030x6/x8 Datasheet Rev 5, Pin Definitions
- ST STM32CubeG0 v1.6.1 HAL/LL Drivers Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-stm32-g0-porting-001](./r01-stm32-g0-porting-001.md)

---

**上一篇**：[STM32G0 移植/验证速查表：从 STM32F4 迁到 RP2040：时钟与延时（STM32](./r01-stm32-g0-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32G0 工具链命令速查表：st-flash 烧录（STM32G030F6P6](./r01-stm32-g0-toolchain-001.md)
