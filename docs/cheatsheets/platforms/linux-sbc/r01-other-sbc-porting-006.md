---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：DMA 与缓冲（BeagleBone Black）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：DMA 与缓冲；适用 BeagleBone Black 与 Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black / Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO"
sources:
  - "BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）"
  - "NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）"
  - "LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：DMA 与缓冲（BeagleBone Black）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表型号：BeagleBone Black）｜ **SDK/工具链**：Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：BeagleBone Black（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）
- 芯片/内核：Cortex-A7/A53/A55/A76/A78 + RISC-V（按板卡）
- 存储/SDK 版本：512 MB–16 GB LPDDR/DDR；microSD / eMMC / NVMe 启动；Debian / Ubuntu / Armbian / JetPack 6.x；libgpiod v2.x；config-pin / Jetson.GPIO
- 文档版本：BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **UART/I2C/SPI 外设参数**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；迁移动作/验收：逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块。
2. **存储与配置迁移** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
3. **电气与逻辑电平**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；迁移动作/验收：列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地。
4. **引脚复用表与原理图核对** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 引脚示例：PA0–PA7、PA8–PA15、PB0–PB7；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
5. **串口与总线引脚**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：I2C GPIO0_B4（I2C1_SDA，按板卡 pinmux）/GPIO0_B3（I2C1_SCL，按板卡 pinmux），SPI GPIO1_C2（SPI0_MOSI）/GPIO1_C3（SPI0_CLK），UART GPIO2_B5（UART2_TX）/GPIO2_B6（UART2_RX）；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX）；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
6. **错误码与诊断** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用。
7. **RTC/低功耗时钟**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)；迁移动作/验收：迁移 32.768kHz/高速晶振负载电容与起振等待；核对 RTC 备份域/电池、日历格式、唤醒周期与时钟故障标志；实测睡眠电流与唤醒时间。
8. **引脚/排针映射** — RK3568/RK3566/RK3588 侧：源 RK3568/RK3566/RK3588 代表引脚：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；全志 H3/H6/A64/D1 侧：目标全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU） 复核。
9. **工具链构建**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：`gpiodetect && gpioinfo`；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：`gpiodetect && gpioinfo`；迁移动作/验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。
10. **中断优先级与实时性** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 中断/RTOS：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
11. **安全/量产配置与回归归档**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
12. **量产与恢复路径** — RK3568/RK3566/RK3588 侧：源平台：RK3568/RK3566/RK3588；全志 H3/H6/A64/D1 侧：目标平台：全志 H3/H6/A64/D1；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：锁定量产工具/固件版本/签名/读保护/熔丝/APPROTECT/RDP 配置；演练擦除/救砖/恢复与产线测试夹具。

## 对照表

| 迁移项 | 源平台：RK3568/RK3566/RK3588 | 目标平台：全志 H3/H6/A64/D1 | 迁移动作/验收 |
| --- | --- | --- | --- |
| UART/I2C/SPI 外设参数 | RK3568/RK3566/RK3588 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 全志 H3/H6/A64/D1 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 逐项对照波特率/时钟源、I2C 地址与上拉、SPI CPOL/CPHA/位宽/片选、DMA/中断/FIFO 深度；先回环或扫描验证再挂真实模块 |
| 存储与配置迁移 | RK3568/RK3566/RK3588：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | 全志 H3/H6/A64/D1：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动 | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 电气与逻辑电平 | RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图 | 全志 H3/H6/A64/D1：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域 | 列出 3.3V/5V、5V 容忍（FT）、开漏/上下拉与最大驱动电流差异；需要时加电平转换/分压/驱动管并共地 |
| 引脚复用表与原理图核对 | RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7 | 全志 H3/H6/A64/D1 引脚示例：PA0–PA7、PA8–PA15、PB0–PB7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 串口与总线引脚 | RK3568/RK3566/RK3588：I2C GPIO0_B4（I2C1_SDA，按板卡 pinmux）/GPIO0_B3（I2C1_SCL，按板卡 pinmux），SPI GPIO1_C2（SPI0_MOSI）/GPIO1_C3（SPI0_CLK），UART GPIO2_B5（UART2_TX）/GPIO2_B6（UART2_RX） | 全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 错误码与诊断 | RK3568/RK3566/RK3588 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 全志 H3/H6/A64/D1 示例：Permission denied: /dev/i2c-1 / dev/gpiochip0 / dev/spidev0.0 | 建立错误码/现象对照表与诊断命令；先查供电/时钟/复位/引脚复用，再查协议与上层应用 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：全志 H3/H6/A64/D1
# 主题：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：DMA 与缓冲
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

本表用于 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：DMA 与缓冲」核对：先确认供电/共地与 BeagleBone Black 的默认引脚状态，再按 12 个要点逐项打勾；每改一项只引入一个变量并记录测量结果。

## 易错点与边界条件

- 易错点：**UART/I2C/SPI 外设参数**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1）

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- BeagleBone Black System Reference Manual Rev C（P8/P9 header & pinmux）
- NVIDIA Jetson Linux Developer Guide & Jetson Orin Nano Carrier Board Spec（2026-12 核验）
- LicheeRV Dock / NanoPi / Orange Pi Hardware Documentation（2026-12 核验）
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-other-sbc-porting-009](./r01-other-sbc-porting-009.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r01-other-sbc-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r01-other-sbc-porting-007.md)
