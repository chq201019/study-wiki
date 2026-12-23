---
title: "RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）（Rock 5B (RK3588)）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）；适用 Rock 5B (RK3588) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Rock 5B (RK3588) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）"
---

# RK3568/RK3566/RK3588 引脚映射速查表：Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）（Rock 5B (RK3588)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Rock 5B (RK3588)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Rock 5B (RK3588)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：引脚映射（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）**：复用/功能为 2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；电气与使用约束：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
2. **SPI0**（SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts））：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
3. **UART3 / UART5** 支持扩展串口（GPIO 复用，按 dts）；边界条件：启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
4. **PWM0–PWMx**：复用/功能为 PWM 通道（GPIO0_C0 等，按 SoC 与 dts）；电气与使用约束：需在设备树启用 pwm 节点与 pinctrl；sysfs/新 PWM cdev 接口按内核版本。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
5. **下载与调试接口（RK3568/RK3566/RK3588）**（Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1）：记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
6. **系统信息** 支持 `cat /proc/device-tree/model`、`dmesg | grep pinctrl`；边界条件：确认板卡 model 与 dts 对应；Rockchip 内核版本差异影响 gpio 编号/驱动绑定；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
7. **ADC**：复用/功能为 RK3568 内置 SARADC（按键/电压检测，按板卡）或外接 I2C ADC；电气与使用约束：内部 ADC 输入范围通常 0–1.8V（按 SoC datasheet），外接 3.3V 信号需分压；确认通道节点。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
8. **设备树 pinmux**（pinctrl 节点：`rockchip,pins = <bank pin mux &pcfg_pull_up>`）：修改 dts 后重新编译 dtb 并更新 /boot；用 `gpioinfo` 验证引脚请求成功；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
9. **GPIO1_A0–GPIO1_D7** 支持 GPIO 组 1（bank1，RP 引脚常用 I2C/SPI/UART 复用）；边界条件：例如 GPIO1_C1 = 1*32+16+1 = 49；外设复用需在设备树 pinctrl 节点配置；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。
10. **I2C2_SDA / I2C2_SCL**：复用/功能为 I2C2 控制器（pinctrl 可映射多组引脚）；电气与使用约束：设备树启用 i2c2 节点后出现 /dev/i2c-2；需 4.7kΩ 上拉；地址冲突用 i2cdetect 排查。接线或画板前按目标型号数据手册 Pin Definitions 复核默认态与复用冲突。
11. **调试串口 GND**（UART 必须共地）：仅接 TX/RX 不接 GND 是串口乱码/无输出的常见原因；涉及 strapping、BOOT、Flash/PSRAM 占用或仅输入特性时，优先保留启动/存储功能并记录在引脚分配表。
12. **GPIO 电源域** 支持各 GPIO bank 的 VCCIO 电压域（1.8V/3.3V 按板卡）；边界条件：电平由 VCCIO 决定；外接 5V 前查耐压；不同电源域不能混用固定上拉电平；跨型号迁移时不要只替换引脚号，须同时核对 IO_MUX/AFR/pinctrl 复用选择与电平。

## 对照表

| 引脚/焊盘 | 复用与功能 | 电气/约束 | 使用建议 |
| --- | --- | --- | --- |
| Flash/PSRAM/存储占用（RK3568/RK3566/RK3588） | 2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | 模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| SPI0 | SPI0 MOSI/MISO/CLK/CS（GPIO1_C 组复用，按 dts） | 启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| UART3 / UART5 | 扩展串口（GPIO 复用，按 dts） | 启用 uart3/uart5 节点与 pinctrl；3.3V TTL；与调试串口 UART2 区分 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| PWM0–PWMx | PWM 通道（GPIO0_C0 等，按 SoC 与 dts） | 需在设备树启用 pwm 节点与 pinctrl；sysfs/新 PWM cdev 接口按内核版本 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 下载与调试接口（RK3568/RK3566/RK3588） | Maskrom / eMMC / SD / 串口 debug UART2 1500000 8N1 | 记录 RK3568/RK3566/RK3588 下载/调试引脚、电平与工具链（Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdevel）；保留测试点/排针与恢复路径；避免外围电路把 BOOT/复位脚拉错 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |
| 系统信息 | 'cat /proc/device-tree/model'、'dmesg \| grep pinctrl' | 确认板卡 model 与 dts 对应；Rockchip 内核版本差异影响 gpio 编号/驱动绑定 | 按 RK3568/RK3566/RK3588 数据手册确认默认功能/上下拉后使用 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 引脚与总线排查片段
gpiodetect
gpioinfo | head -40
i2cdetect -y 1 2>/dev/null || true
ls /dev/spidev* /dev/i2c-* 2>/dev/null || true
cat /proc/device-tree/model 2>/dev/null || true
# 备注：Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）；修改 /boot/firmware/config.txt 或设备树 overlay 后需重启
```

## 使用与核验建议

排查 RK3568/RK3566/RK3588 的「Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）」问题时，先对照本表确认 Rock 5B (RK3588) 的默认态与硬件连接，再验证软件配置；不要一次修改多个寄存器/接线，修复后补一条回归测试防止复发。

## 易错点与边界条件

- 易错点：模组内部 Flash/PSRAM 占用引脚禁止外接；核对分区表/链接脚本/擦写保护与启动偏移；Flash 写期间注意取指停顿/断电保护。
- 边界条件：启用 spidev 节点后看 /dev/spidev0.0；片选上拉 10k；高速降频测试。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移提示

- 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具时：先核对目标平台 Pin Definitions/设备树中与「Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）」相关的引脚、复用、电平与上拉，再迁移初始化与时钟配置。
- 迁移边界：最小系统点灯/串口日志通过后，逐项验证「Flash/PSRAM/存储占用（RK3568/RK3566/RK3588）」与目标表；差异对照见 [跨平台移植入口](../cross-platform/index.md) 与 [reference 移植指南](../../../reference/porting.mdx)。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- RK3568/RK3566/RK3588 Datasheet Pin Definitions / TRM GPIO 章节（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：引脚映射 / r01-rockchip-pinout-008](./r01-rockchip-pinout-008.md)

---

**上一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：低功耗/唤醒（RK3568/RK356](./r01-rockchip-pinout-010.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 引脚映射速查表：引脚分配与 strapping 检查（](./r01-rockchip-pinout-012.md)
