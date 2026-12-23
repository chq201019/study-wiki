---
title: "MSP430 工具与低功耗移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP430G2553 / F5529 / F6736 / FR5969）"
description: "MSP430 工具与低功耗移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设；适用 MSP430G2553 / F5529 / F6736 / FR5969 与 TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP430G2553 / F5529 / F6736 / FR5969 / TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3"
sources:
  - "TI MSP430 Hardware Tools User's Guide SLAU278AF"
  - "TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）"
  - "TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# MSP430 工具与低功耗移植/验证速查表：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设（MSP430G2553 / F5529 / F6736 / FR5969）

> **适用型号/版本**：MSP430 工具与低功耗（代表型号：MSP430G2553 / F5529 / F6736 / FR5969）｜ **SDK/工具链**：TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MSP430G2553 / F5529 / F6736 / FR5969（MSP430 工具与低功耗）
- 芯片/内核：16-bit RISC 低功耗架构（统一 CCS/GCC + SBW 调试）
- 存储/SDK 版本：按目标型号（Flash/FRAM 与 RAM 不同）；TI CCS v12.x / MSP430-GCC 9.3.1.11 / mspdebug 0.25 / MSP430Flasher 1.3
- 文档版本：TI MSP430 Hardware Tools User's Guide SLAU278AF
- 表型/平台组：移植/验证（msp430）
- 核验日期：2026-12-16

## 12 个核心要点

1. **安全/量产配置与回归归档**：源（MSP430F6xx）MSP430F6xx：TI CCS v12.x / MSP430-GCC 9.3.1.11；目标（MSP430FR59xx）MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
2. **RTC/低功耗时钟** — MSP430F6xx 侧：MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24）；MSP430FR59xx 侧：MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
3. **串口与总线引脚**：源（MSP430F6xx）MSP430F6xx：I2C P2.1（UCB0SDA）/P2.2（UCB0SCL），SPI P1.0（UCB0SIMO）/P1.2（UCB0CLK），UART P1.4（UCA0TXD）/P1.5（UCA0RXD）；目标（MSP430FR59xx）MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
4. **ADC/PWM/定时器精度** — MSP430F6xx 侧：MSP430F6xx：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；MSP430FR59xx 侧：MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。
5. **GPIO 上电默认态与输出驱动**：源（MSP430F6xx）MSP430F6xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；输出能力见数据手册；目标（MSP430FR59xx）MSP430FR59xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
6. **启动配置与下载** — MSP430F6xx 侧：MSP430F6xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；MSP430FR59xx 侧：MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
7. **引脚复用表与原理图核对**：源（MSP430F6xx）MSP430F6xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；目标（MSP430FR59xx）MSP430FR59xx 引脚示例：P1.0–P1.7、P2.0–P2.7、P3.0–P3.7；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
8. **量产与恢复路径** — MSP430F6xx 侧：源平台：MSP430F6xx；MSP430FR59xx 侧：目标平台：MSP430FR59xx；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
9. **工具链构建**：源（MSP430F6xx）MSP430F6xx：`msp430-elf-gcc -mmcu=msp430f6736 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；目标（MSP430FR59xx）MSP430FR59xx：`msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
10. **烧录与调试** — MSP430F6xx 侧：MSP430F6xx：`msp430-elf-objcopy -O ihex main.elf main.hex`；MSP430FR59xx 侧：MSP430FR59xx：`msp430-elf-objcopy -O ihex main.elf main.hex`；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
11. **UART/I2C/SPI 外设参数**：源（MSP430F6xx）MSP430F6xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；目标（MSP430FR59xx）MSP430FR59xx 外设示例：GPIO（PxDIR / PxOUT / PxIN / PxREN / PxDS / PxSEL / PxSEL2（按系列）/ PxIES / PxIE / PxIFG / PxIV）；时钟系统（G2）（DCOCTL / BCSCTL1 / BCSCTL2 / BCSCTL3；CALDCO_xMHZ / CALBC1_xMHZ）；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
12. **存储与配置迁移** — MSP430F6xx 侧：MSP430F6xx：128–512 KB Flash / 8–32 KB RAM（按型号）；MSP430FR59xx 侧：MSP430FR59xx：64 KB FRAM / 2 KB SRAM（FR5969）；256 KB FRAM / 8 KB SRAM（FR5994）；从 MSP430F6xx 迁到 MSP430FR59xx 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。

## 对照表

| 迁移项 | 源平台：MSP430F6xx | 目标平台：MSP430FR59xx | 迁移动作/验收 |
| --- | --- | --- | --- |
| 安全/量产配置与回归归档 | MSP430F6xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 | MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| RTC/低功耗时钟 | MSP430F6xx：16-bit RISC 25 MHz（含 LCD 控制器与 SD24） | MSP430FR59xx：16-bit RISC 16 MHz，FRAM 非易失存储 | 迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间 |
| 串口与总线引脚 | MSP430F6xx：I2C P2.1（UCB0SDA）/P2.2（UCB0SCL），SPI P1.0（UCB0SIMO）/P1.2（UCB0CLK），UART P1.4（UCA0TXD）/P1.5（UCA0RXD） | MSP430FR59xx：I2C P1.6（UCB0SDA）/P1.7（UCB0SCL），SPI P1.6（UCB0SIMO）/P2.0（UCB0CLK），UART P2.1（UCA0TXD）/P2.0（UCA0RXD） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| ADC/PWM/定时器精度 | MSP430F6xx：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册） | MSP430FR59xx：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除 | 核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准 |
| GPIO 上电默认态与输出驱动 | MSP430F6xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；部分引脚 5V 容忍（按数据手册）；输出能力见数据手册 | MSP430FR59xx 上电默认：1.8–3.6V；GPIO 3.3V 逻辑；FRAM 写入无需擦除；输出能力见数据手册 | 列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换 |
| 启动配置与下载 | MSP430F6xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | MSP430FR59xx 启动/调试：RST/NMI（SBW）、SBW: TEST + RST/NMI | 迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：MSP430FR59xx
# 主题：从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设
# GCC 编译（MSP430-GCC 9.3.1.11）
msp430-elf-gcc -mmcu=msp430fr5969 -O2 -Wall -I$MSP430_GCC_INCLUDE_DIR main.c -o main.elf
# 生成 HEX（MSP430-GCC 9.3.1.11）
msp430-elf-objcopy -O ihex main.elf main.hex
# 查看大小（MSP430-GCC 9.3.1.11）
msp430-elf-size -A main.elf
# mspdebug 烧录（mspdebug 0.25 / TI MSP430 USB 驱动）
mspdebug tilib "prog main.hex"
```

## 使用与核验建议

本页聚焦 MSP430 工具与低功耗的「从 MSP430F6xx 迁到 MSP430FR59xx：UART/I2C/SPI 外设」：设计/调试阶段先核对数据手册对应章节与板卡原理图，保留 MSP430G2553 / F5529 / F6736 / FR5969 的调试与恢复入口；量产前对电气边界、错误码与命令版本做二次复核。

## 易错点与边界条件

- 易错点：**安全/量产配置与回归归档**：源（MSP430F6xx）MSP430F6xx：TI CCS v12.x / MSP430-GCC 9.3.1.11；目标（MSP430FR59xx）MSP430FR59xx：TI CCS v12.x / MSP430-GCC 9.3.1.11 / Energia；迁移动作/验收：对比。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 MSP430 工具与低功耗对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 MSP430F6xx 迁到 MSP430FR59xx）

- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 MSP430F6xx 迁到 MSP430FR59xx 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- TI MSP430 Hardware Tools User's Guide SLAU278AF
- TI MSP430x2xx / F5xx / FR58xx User's Guides（SLAU144J / SLAU208Q / SLAU367P）
- TI MSP430-GCC 9.3.1.11 & mspdebug 0.25 Documentation
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-msp430-tools-porting-001](./r01-msp430-tools-porting-001.md)

---

**上一篇**：[MSP430 工具与低功耗移植/验证速查表：从 MSP430F5529 迁到 MSP430FR](./r01-msp430-tools-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MSP430 工具与低功耗工具链命令速查表：编译错误定位（MSP430G2553 / F552](./r01-msp430-tools-toolchain-001.md)
