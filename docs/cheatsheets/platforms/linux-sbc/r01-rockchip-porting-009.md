---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：工具链与烧录（Radxa Rock 3A (RK3568)）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：工具链与烧录；适用 Radxa Rock 3A (RK3568) 与 Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / Radxa Rock 3A (RK3568) / Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool"
sources:
  - "Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）"
  - "Rockchip RK3588 Technical Reference Manual（2026-12 核验版）"
  - "Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：工具链与烧录（Radxa Rock 3A (RK3568)）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表型号：Radxa Rock 3A (RK3568)）｜ **SDK/工具链**：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Radxa Rock 3A (RK3568)（RK3568/RK3566/RK3588）
- 芯片/内核：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55
- 存储/SDK 版本：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool
- 文档版本：Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **引脚复用表与原理图核对**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具引脚示例：GPIO 2 (I2C1 SDA)、GPIO 3 (I2C1 SCL)、GPIO 4 / 17 / 27；迁移动作/验收：在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接。
2. **引脚/排针映射** — RK3568/RK3566/RK3588 侧：源 RK3568/RK3566/RK3588 代表引脚：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；Linux pinmux/设备树/工具侧：目标 Linux pinmux/设备树/工具代表引脚：GPIO 2 (I2C1 SDA)、GPIO 3 (I2C1 SCL)、GPIO 4 / 17 / 27；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验） 复核。
3. **存储与配置迁移**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；迁移动作/验收：迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份。
4. **中断与定时器** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的中断/定时器体系；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
5. **安全/量产配置与回归归档**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；迁移动作/验收：对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明。
6. **DMA、缓存与内存** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 内存/存储：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具内存/存储：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
7. **中断优先级与实时性**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具中断/RTOS：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
8. **串口日志与可观测性** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
9. **外设寄存器模型**：源（RK3568/RK3566/RK3588）源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；目标（Linux pinmux/设备树/工具）目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；迁移动作/验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
10. **回归验证与验收** — RK3568/RK3566/RK3588 侧：源平台基线：RK3568/RK3566/RK3588；Linux pinmux/设备树/工具侧：目标平台：Linux pinmux/设备树/工具；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
11. **串口与总线引脚**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：I2C GPIO0_B4（I2C1_SDA，按板卡 pinmux）/GPIO0_B3（I2C1_SCL，按板卡 pinmux），SPI GPIO1_C2（SPI0_MOSI）/GPIO1_C3（SPI0_CLK），UART GPIO2_B5（UART2_TX）/GPIO2_B6（UART2_RX）；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：I2C I2C1（/dev/i2c-1）/I2C1（/dev/i2c-1），SPI SPI0 MOSI/SPI0 SCLK，UART UART TX/UART RX；迁移动作/验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
12. **工具链构建** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：`gpiodetect && gpioinfo`；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：`gpiodetect && gpioinfo`；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：固定 SDK/工具链版本；重建工程/CMake/Makefile/板级配置；CI 保存构建产物与 size 报告。

## 对照表

| 迁移项 | 源平台：RK3568/RK3566/RK3588 | 目标平台：Linux pinmux/设备树/工具 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 引脚复用表与原理图核对 | RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7 | Linux pinmux/设备树/工具引脚示例：GPIO 2 (I2C1 SDA)、GPIO 3 (I2C1 SCL)、GPIO 4 / 17 / 27 | 在原理图/引脚分配表逐脚标注目标复用功能、默认电平、上下拉与占用外设；交叉检查 strapping/BOOT/Flash/调试脚；评审后再改板/焊接 |
| 引脚/排针映射 | 源 RK3568/RK3566/RK3588 代表引脚：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7 | 目标 Linux pinmux/设备树/工具代表引脚：GPIO 2 (I2C1 SDA)、GPIO 3 (I2C1 SCL)、GPIO 4 / 17 / 27 | 建立逐脚映射表：电源/地/复位/BOOT/调试脚先锁定，再映射通用 IO；目标复用选择按数据手册 Pin Definitions 与 Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验） 复核 |
| 存储与配置迁移 | RK3568/RK3566/RK3588：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | Linux pinmux/设备树/工具：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe | 迁移分区表/链接脚本/EEPROM/NVS/FRAM 布局；数据加版本号、CRC 与掉电保护；保留回滚/双备份 |
| 中断与定时器 | RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系 | Linux pinmux/设备树/工具：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 安全/量产配置与回归归档 | RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool | Linux pinmux/设备树/工具：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x | 对比读保护/调试锁定/安全启动/密钥/熔丝配置差异，明确量产开放与锁定状态；归档迁移差异表、测试记录、固件版本与恢复说明 |
| DMA、缓存与内存 | RK3568/RK3566/RK3588 内存/存储：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动 | Linux pinmux/设备树/工具内存/存储：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe | 核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：Linux pinmux/设备树/工具
# 主题：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：工具链与烧录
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

把本表与相邻的引脚映射/外设/错误码表配合使用：RK3568/RK3566/RK3588 的「从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：工具链与烧录」往往牵涉时钟、复用与电平三处约束，Radxa Rock 3A (RK3568) 上板前请逐项核对并保存测量截图/日志摘要。

## 易错点与边界条件

- 易错点：**引脚复用表与原理图核对**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 引脚示例：GPIO0_A0–GPIO0_D7、GPIO1_A0–GPIO1_D7、GPIO2_A0–GPIO2_D7；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 RK3568/RK3566/RK3588 对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具）

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Rockchip RK3568 Technical Reference Manual Part1/Part2（GPIO / IOMUX / PMU / 外设）
- Rockchip RK3588 Technical Reference Manual（2026-12 核验版）
- Rockchip Linux SDK Documentation: pinctrl, dts, rkdeveloptool
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-rockchip-porting-007](./r01-rockchip-porting-007.md)

---

**上一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从全志 H3/H6/A64/D1](./r01-rockchip-porting-008.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/Orang](./r01-rockchip-porting-010.md)
