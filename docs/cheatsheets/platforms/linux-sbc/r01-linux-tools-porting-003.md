---
title: "Linux pinmux/设备树/工具移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设（Orange Pi (Allwinner H3/H6)）"
description: "Linux pinmux/设备树/工具移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设；适用 Orange Pi (Allwinner H3/H6) 与 libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x。含 12 个编号要点、对照表、命令/代码片段、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / Orange Pi (Allwinner H3/H6) / libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x"
sources:
  - "Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）"
  - "Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）"
  - "libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)"
  - "源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设（Orange Pi (Allwinner H3/H6)）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表型号：Orange Pi (Allwinner H3/H6)）｜ **SDK/工具链**：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Orange Pi (Allwinner H3/H6)（Linux pinmux/设备树/工具）
- 芯片/内核：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态）
- 存储/SDK 版本：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x
- 文档版本：Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- 表型/平台组：移植/验证（linux-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **中断与定时器**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的中断/定时器体系；迁移动作/验收：重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语。
2. **烧录与调试** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：`gpioget gpiochip0 17`；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：`gpioget gpiochip0 17`；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段。
3. **低功耗与唤醒**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图，按 SDK 低功耗模式配置；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍，按 SDK 低功耗模式配置；迁移动作/验收：列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间。
4. **串口与总线引脚** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588：I2C GPIO0_B4（I2C1_SDA，按板卡 pinmux）/GPIO0_B3（I2C1_SCL，按板卡 pinmux），SPI GPIO1_C2（SPI0_MOSI）/GPIO1_C3（SPI0_CLK），UART GPIO2_B5（UART2_TX）/GPIO2_B6（UART2_RX）；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具：I2C I2C1（/dev/i2c-1）/I2C1（/dev/i2c-1），SPI SPI0 MOSI/SPI0 SCLK，UART UART TX/UART RX；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突。
5. **中断优先级与实时性**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具中断/RTOS：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；迁移动作/验收：重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位。
6. **外设寄存器模型** — RK3568/RK3566/RK3588 侧：源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；Linux pinmux/设备树/工具侧：目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB））；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作。
7. **回归验证与验收**：源（RK3568/RK3566/RK3588）源平台基线：RK3568/RK3566/RK3588；目标（Linux pinmux/设备树/工具）目标平台：Linux pinmux/设备树/工具；迁移动作/验收：按清单验收：点灯→串口→时钟→定时器→I2C/SPI/UART→ADC/PWM→DMA/低功耗→存储→OTA/恢复；每项给出可观测信号。
8. **启动配置与下载** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 启动/调试：Maskrom / eMMC / SD、串口 debug UART2 1500000 8N1；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具启动/调试：config.txt / extlinux.conf、SSH / UART console；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：迁移 BOOT/strapping/BOOTSEL/BOOT0/复位按键与测试点；烧录前备份原固件并确认能进入恢复模式。
9. **串口日志与可观测性**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x；迁移动作/验收：统一日志级别/时间戳/后端（UART/RTT/USB）；保留启动日志；HardFault/panic 输出回溯与复位原因。
10. **DMA、缓存与内存** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 内存/存储：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具内存/存储：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：核对 DMA 通道/请求映射、缓冲区对齐与可访问内存区域；有 Cache 的目标平台需 clean/invalidate；测量栈与堆余量。
11. **GPIO 与外设 API**：源（RK3568/RK3566/RK3588）Shell 工具：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；目标（Linux pinmux/设备树/工具）Shell 工具：libgpiod v2: gpioset -c gpiochip0 17=1 / v1: gpioset gpiochip0 17=1；迁移动作/验收：先把 GPIO/UART/I2C/SPI 抽成板级接口，再逐项替换为 Shell 工具实现；保留统一超时/错误码。
12. **DMA 通道与缓存一致性** — RK3568/RK3566/RK3588 侧：RK3568/RK3566/RK3588 存储/DMA：2–16 GB LPDDR4/4X；eMMC / SPI NOR / microSD 启动；Linux pinmux/设备树/工具侧：Linux pinmux/设备树/工具存储/DMA：1–16 GB RAM；rootfs 在 microSD/eMMC/NVMe；从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具时执行并验收：核对 DMA 通道/请求/触发源、缓冲区地址对齐与可访问区域；有 Cache 的目标做 clean/invalidate；用轮询/中断结果对比 DMA 数据。

## 对照表

| 迁移项 | 源平台：RK3568/RK3566/RK3588 | 目标平台：Linux pinmux/设备树/工具 | 迁移动作/验收 |
| --- | --- | --- | --- |
| 中断与定时器 | RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系 | Linux pinmux/设备树/工具：ARM64/ARM32/RISC-V Linux 单板机（统一 libgpiod/设备树生态） 的中断/定时器体系 | 重排向量表/优先级/清除标志方式；重配 Timer/PWM；中断服务保持短小，RTOS 下使用 FromISR/同步原语 |
| 烧录与调试 | RK3568/RK3566/RK3588：'gpioget gpiochip0 17' | Linux pinmux/设备树/工具：'gpioget gpiochip0 17' | 替换烧录器/调试探针/命令；确认目标供电、共地、SWD/ISP/UART 线序与驱动权限；保留恢复手段 |
| 低功耗与唤醒 | RK3568/RK3566/RK3588：GPIO 3.3V 逻辑（非 5V 容忍）；板载 40-pin 排针按板卡原理图，按 SDK 低功耗模式配置 | Linux pinmux/设备树/工具：统一注意：GPIO 3.3V 逻辑，外设 5V 信号需电平转换或确认 5V 容忍，按 SDK 低功耗模式配置 | 列出 Sleep/Stop/Standby 或 LPM/dormant/System OFF 的时钟域、内存保持与唤醒源差异；实测 µA 电流与唤醒时间 |
| 串口与总线引脚 | RK3568/RK3566/RK3588：I2C GPIO0_B4（I2C1_SDA，按板卡 pinmux）/GPIO0_B3（I2C1_SCL，按板卡 pinmux），SPI GPIO1_C2（SPI0_MOSI）/GPIO1_C3（SPI0_CLK），UART GPIO2_B5（UART2_TX）/GPIO2_B6（UART2_RX） | Linux pinmux/设备树/工具：I2C I2C1（/dev/i2c-1）/I2C1（/dev/i2c-1），SPI SPI0 MOSI/SPI0 SCLK，UART UART TX/UART RX | 逐条总线先做回环/地址扫描验证；检查上拉 4.7kΩ、共地、3.3V 电平与引脚复用，确认无 strapping/Flash 占用冲突 |
| 中断优先级与实时性 | RK3568/RK3566/RK3588 中断/RTOS：Debian 11/12 / Armbian / Rockchip Linux 5.10/6.1；libgpiod v2.x；rkdeveloptool | Linux pinmux/设备树/工具中断/RTOS：libgpiod v2.x / gpiozero / i2c-tools / spidev / can-utils / dtc 1.7.x | 重排中断优先级/向量表/分组；确认 ISR 时长与抖动；RTOS 下使用 FromISR/同步对象；测量最坏中断延迟与任务栈高水位 |
| 外设寄存器模型 | 源外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 目标外设示例：GPIO 字符设备（/dev/gpiochipN；libgpiod v2 API（gpiod_chip_open / line request）；/sys/class/gpio（旧））；pinctrl / pinmux（设备树 pinctrl 节点（rockchip,pins / sunxi-pins / brcm,pins）；config.txt/dtoverlay；config-pin（BBB）） | 用目标 HAL/LL 或 SDK 重建外设初始化；核对寄存器名/位域/时钟使能/复位值差异，不直接复制寄存器操作 |

## 命令 / 代码片段

```bash
# 目标平台 bring-up / 迁移验证命令：Linux pinmux/设备树/工具
# 主题：从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设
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

用于 Linux pinmux/设备树/工具项目评审时，可按「从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具：UART/I2C/SPI 外设」逐条对照本表：每条给出设计依据/测试记录/责任人，并确认 Orange Pi (Allwinner H3/H6) 的引脚占用、电平与 SDK 版本一致后再冻结方案。

## 易错点与边界条件

- 易错点：**中断与定时器**：源（RK3568/RK3566/RK3588）RK3568/RK3566/RK3588：RK3568 4×Cortex-A55 2.0GHz；RK3588 4×A76 + 4×A55 的中断/定时器体系；目标（Linux pinmux/设备树/工具）Linux pinmux/设备树/工具：ARM6。
- 迁移边界：跨平台时先验证最小系统、时钟/电平/引脚复用与错误处理，再逐项搬外设；不要直接复制寄存器地址与位定义。
- 边界条件：本表涉及引脚/寄存器/电气/命令/API 的内容均须以 Linux pinmux/设备树/工具对应版本官方手册与实板测量复核；未核验参数不得直接用于量产签核。

## 迁移步骤（从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具）

- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 1：冻结源工程与测试基线，备份源固件、配置、所有引脚/时钟/外设表与当前可复现构建命令。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 2：做目标平台最小系统 bring-up（供电、复位、时钟、调试/串口），先跑通点灯与串口日志。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 3：按迁移对照表逐项替换引脚复用、时钟树、GPIO/总线/中断/定时器/DMA 与存储驱动，每改一项立即上板验证。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 4：重跑外设与边界测试（满负载/低功耗/掉电/错误注入），对比源平台指标并记录差异。
- 从 RK3568/RK3566/RK3588 迁到 Linux pinmux/设备树/工具的步骤 5：锁定工具链/固件版本与下载恢复路径，评审迁移清单后归档回归报告。

## 来源与口径

- Linux kernel Documentation: gpio, pinctrl, devicetree, i2c, spi, serial（2026-12 核验）
- Raspberry Pi / Rockchip / Allwinner / BeagleBone / Jetson 官方文档（2026-12 核验）
- libgpiod v2.x Documentation & man pages (gpioinfo/gpioget/gpioset)
- 源/目标平台官方 Migration Guide、Datasheet、Reference Manual 与 SDK 文档（2026-12 核验）

- 口径说明：引脚/寄存器/电气参数/命令输出均标注适用型号与文档版本；以 2026-12-16 核验的官方数据手册、参考手册、SDK 文档为基线，实板测量结果仅作为本板验证依据。超出数据手册绝对最大额定值或未注明来源的参数不得用于设计签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：移植/验证 / r01-linux-tools-porting-004](./r01-linux-tools-porting-004.md)

---

**上一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从全志 H3/H6/A64/D1 迁](./r01-linux-tools-porting-002.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 BeagleBone/Orange](./r01-linux-tools-porting-004.md)
