---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：工具链与烧录（MangoPi MQ-R (D1)）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：工具链与烧录；适用 MangoPi MQ-R (D1) 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / MangoPi MQ-R (D1) / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：工具链与烧录（MangoPi MQ-R (D1)）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：MangoPi MQ-R (D1)）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：MangoPi MQ-R (D1)（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **错误码与诊断**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；迁移动作/验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
2. **量产与恢复路径** — 全志 H3/H6/A64/D1 侧：源平台：全志 H3/H6/A64/D1；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。
3. **安全/量产配置与回归归档**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
4. **DMA、缓存与内存** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 内存/存储：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
5. **烧录与调试**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：`gpioget gpiochip0 17`；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：`gpioget gpiochip0 17`；迁移动作/验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
6. **存储与配置迁移** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
7. **启动配置与下载**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 启动/调试：microSD / eMMC / FEL、UART0 console 115200 8N1；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 启动/调试：microSD / eMMC / UART、UART console / SSH；迁移动作/验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
8. **RTC/低功耗时钟** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
9. **电气与逻辑电平**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
10. **低功耗与唤醒** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域，按 SDK 低功耗模式配置；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大，按 SDK 低功耗模式配置；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
11. **GPIO 上电默认态与输出驱动**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上电默认：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；输出能力见数据手册；迁移动作/验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。
12. **ADC/PWM/定时器精度** — 全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：GPIO 3.3V 逻辑（Jetson 载板按型号）；BeagleBone ADC 1.8V 最大；从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 时执行并验收：核对 ADC 位数/通道/参考电压/采样时间与 PWM 时钟/分辨率/极性；用已知电压/占空比和示波器测量验收；更新换算公式与校准。

## 对照表

| 迁移项 | 源平台：全志 H3/H6/A64/D1 | 目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 迁移动作/验收 |
| --- | --- | --- | --- |
| 错误码与诊断 | 全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |
| 量产与恢复路径 | 源平台：全志 H3/H6/A64/D1 | 目标平台：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具 |
| 安全/量产配置与回归归档 | 全志 H3/H6/A64/D1：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| DMA、缓存与内存 | 全志 H3/H6/A64/D1 内存/存储：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 内存/存储：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 烧录与调试 | 全志 H3/H6/A64/D1：'gpioget gpiochip0 17' | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：'gpioget gpiochip0 17' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 存储与配置迁移 | 全志 H3/H6/A64/D1：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动 | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题：从 全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：工具链与烧录
# GPIO 总览（libgpiod v2.x）
gpiodetect && gpioinfo
# 读取 GPIO（libgpiod v2.x（较新语法））
gpioget gpiochip0 17
# 设置 GPIO 输出（libgpiod v2.x）
gpioset gpiochip0 17=1
# 查找 GPIO 名（libgpiod v2.x）
gpiofind GPIO17
```

## 使用与核验建议

本表用于全志 H3/H6/A64/D1 的「从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：工具链与烧录」核对：先确认供电/共地与 MangoPi MQ-R (D1) 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**错误码与诊断**：源（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；目标（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）Be。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从全志 H3/H6/A64/D1 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）
- Linux kernel sunxi-pinctrl & Allwinner devicetree bindings
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-allwinner-porting-003](./r01-allwinner-porting-003.md)

---

**上一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 Be](./r01-allwinner-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 工具链命令速查表：SPI 配置查看（Orange Pi PC (](./r01-allwinner-toolchain-001.md)
