---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：UART/I2C/SPI 外设（Pine64 A64-LTS）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：UART/I2C/SPI 外设；适用 Pine64 A64-LTS 与 Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Pine64 A64-LTS / Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel"
sources:
  - "Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）"
  - "Allwinner D1 User Manual（RISC-V，GPIO / pinctrl / 外设）"
  - "Linux kernel sunxi-pinctrl & Allwinner devicetree bindings"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：UART/I2C/SPI 外设（Pine64 A64-LTS）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表型号：Pine64 A64-LTS）｜ **SDK/工具链**：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Pine64 A64-LTS（全志 H3/H6/A64/D1）
- 芯片/内核：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)
- 存储/SDK 版本：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel
- 文档版本：Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚复用表与原理图核对**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 引脚示例：PA0–PA7、PA8–PA15、PB0–PB7；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
2. **DMA、缓存与内存** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 内存/存储：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 内存/存储：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
3. **时钟与主频**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1)；迁移动作/验收：按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时。
4. **DMA 通道与缓存一致性** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 存储/DMA：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 存储/DMA：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。
5. **引脚/排针映射**：源（RK3568/RK3566/RK3588）源 RK3568/RK3566/RK3588 代表引脚：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；目标（全志 H3/H6/A64/D1）目标全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7；迁移动作/验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU） 复核。
6. **串口与总线引脚** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：I2C GPIO0_B4（I2C1_SDA，按板卡 pinmux）/GPIO0_B3（I2C1_SCL，按板卡 pinmux），SPI GPIO1_C2（SPI0_MOSI）/GPIO1_C3（SPI0_CLK），UART GPIO2_B5（UART2_TX）/GPIO2_B6（UART2_RX）；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX）；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
7. **中断优先级与实时性**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 中断/RTOS：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
8. **启动配置与下载** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 启动/调试：Maskrom / eMMC / SD、串口 debug UART2 1500000 8N1；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 启动/调试：microSD / eMMC / FEL、UART0 console 115200 8N1；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
9. **安全/量产配置与回归归档**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1：Armbian / Debian / Tina Linux (D1) / OpenWrt；libgpiod v2.x；sunxi-fel；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
10. **外设寄存器模型** — RK3568/RK3566/RK3588 侧：源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；全志 H3/H6/A64/D1 侧：目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
11. **GPIO 与外设 API**：源（RK3568/RK3566/RK3588）Shell 工具：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；目标（全志 H3/H6/A64/D1）Shell 工具：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Shell 工具实现；保留统一超时/错误码。
12. **GPIO 上电默认态与输出驱动** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 上电默认：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图；输出能力见数据手册；全志 H3/H6/A64/D1 侧：全志 H3/H6/A64/D1 上电默认：GPIO 3.3V 逻辑；板级排针按厂商原理图；部分引脚 1.8V 域；输出能力见数据手册；从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 时执行并验收：列出复位后默认方向/电平、上下拉、驱动电流与 5V 容忍；外接继电器/MOSFET 加默认下拉防误动作；必要时加缓冲/电平转换。

## 对照表

| 迁移项 | 源平台：RK3568/RK3566/RK3588 | 目标平台：全志 H3/H6/A64/D1 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚复用表与原理图核对 | RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7 | 全志 H3/H6/A64/D1 引脚示例：PA0–PA7、PA8–PA15、PB0–PB7 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| DMA、缓存与内存 | RK3568/RK3566/RK3588 内存/存储：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | 全志 H3/H6/A64/D1 内存/存储：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动 | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |
| 时钟与主频 | RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 | 全志 H3/H6/A64/D1：Cortex-A7 (H3/A64) / A53 (H6) / RISC-V XuanTie C906 (D1) | 按目标时钟树重配 PLL/分频/Flash latency；重算 UART 波特率、PWM 周期、定时器 tick 与软件延时 |
| DMA 通道与缓存一致性 | RK3568/RK3566/RK3588 存储/DMA：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | 全志 H3/H6/A64/D1 存储/DMA：512 MB–4 GB DDR3/LPDDR3；microSD / eMMC / SPI NOR 启动 | 核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据 |
| 引脚/排针映射 | 源 RK3568/RK3566/RK3588 代表引脚：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7 | 目标全志 H3/H6/A64/D1 代表引脚：PA0–PA7、PA8–PA15、PB0–PB7 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Allwinner H3/H6/A64 User Manual & Datasheet（GPIO / pinctrl / CCU） 复核 |
| 串口与总线引脚 | RK3568/RK3566/RK3588：I2C GPIO0_B4（I2C1_SDA，按板卡 pinmux）/GPIO0_B3（I2C1_SCL，按板卡 pinmux），SPI GPIO1_C2（SPI0_MOSI）/GPIO1_C3（SPI0_CLK），UART GPIO2_B5（UART2_TX）/GPIO2_B6（UART2_RX） | 全志 H3/H6/A64/D1：I2C PA12（TWI1_SDA，按板卡）/PA11（TWI1_SCL，按板卡），SPI PC0（SPI0_MOSI）/PC2（SPI0_CLK），UART PA4（UART0_TX）/PA5（UART0_RX） | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：全志 H3/H6/A64/D1
# 主题：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1：UART/I2C/SPI 外设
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

在 Pine64 A64-LTS 上落实「从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1：UART/I2C/SPI 外设」时，建议先跑最小例程验证时钟与串口，再接入本表列出的外设/命令；遇到异常按「供电→时钟→复位/BOOT→引脚复用→电平→协议」顺序排除。

## 易错点与边界条件

- 易错点：**引脚复用表与原理图核对**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；目标（全志 H3/H6/A64/D1）全志 H3/H6/A64/D1 引脚示例：P。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以全志 H3/H6/A64/D1 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1）

- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1 的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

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
- [相关速查表：移植/验证 / r01-allwinner-porting-008](./r01-allwinner-porting-008.md)

---

**上一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从全志 H3/H6/A64/D1 迁到 Be](./r01-allwinner-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从 BeagleBone/OrangePi/N](./r01-allwinner-porting-004.md)
