---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：Linux PWM 与 timerfd 定时配置（Raspberry Pi CM4）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：Linux PWM 与 timerfd 定时配置；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：Linux PWM 与 timerfd 定时配置（Raspberry Pi CM4）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **Linux PWM 与 timerfd 定时设置｜外设与寄存器总览**：树莓派 3/4/5/Zero（Raspberry Pi CM4）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「Linux PWM 与 timerfd 定时设置」，寄存器名与位域以本篇参考手册为准。
2. **Linux PWM 与 timerfd 定时设置 / GPIO/引脚控制寄存器**：dtparam / dtoverlay（config.txt）、PWM 寄存器（PWM0/PWM1）、sysfs /sys/class/gpio（已弃用） 覆盖方向/复用/上下拉/数据；Pi 5 使用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`；GPIO 编号为 BCM 编号而非物理引脚号。重点排查 sysfs /sys/class/gpio（已弃用） 的复位值与访问宽度。
3. **中断控制器与标志清除 · Linux PWM 与 timerfd 定时设定**：设备树中运用 `interrupt-parent = <&gpio>; interrupts = <17 IRQ_TYPE_EDGE_FALLING>;`；高发向量/中断源 timerfd/posix timer（用户态定时）、epoll 等待 GPIO fd；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **定时器/PWM 寄存器（Linux PWM 与 timerfd 定时设定）**：用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；PWM 资源：需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；关键寄存器 timerfd_settime（用户态）、/sys/class/pwm/pwmchip0/pwm0/enable；树莓派硬件 PWM 通道有限且引脚复用需借助 dtoverlay 启用（如 `dtoverlay=pwm-2chan,pin=12,func=4,pin2=13,func2=4`）；启用后 `/sys/class/pwm/pwmchip0` 出现，写 period/duty_cycle 前先设 period 且 duty ≤ period
5. **Linux PWM 与 timerfd 定时设置｜低功耗控制寄存器**：可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；相关寄存器 systemctl poweroff / halt、rtcwake（部分固件支持）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并核实唤醒后的时钟恢复。
6. **Linux PWM 与 timerfd 定时设置 / 时钟使能、复位与访问前提**：写代码前先锁定 sysfs /sys/class/gpio（已弃用） 的外设时钟/复位是否已使能；ls /sys/class/pwm/pwmchip0/ 可用于核实构建目标与工具版本；写寄存器前核实外设未处于复位状态、位宽与保留位按手册处理。
7. **寄存器设置顺序（焦点 sysfs /sys/class/gpio（已弃用）） · Linux PWM 与 timerfd 定时设置**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设置完成后回读 sysfs /sys/class/gpio（已弃用） 与 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 查明写入生效。
8. **中断优先级与并发（Linux PWM 与 timerfd 定时设置）**：RP1 IRQ（Pi 5） 等中断共享/嵌套时需设优先级、以免在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **Linux PWM 与 timerfd 定时设置｜典型寄存器误配与勘误**：禁止把其他系列寄存器/位域套用到树莓派 3/4/5/Zero；config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt） 是「Linux PWM 与 timerfd 定时设置」高发异常；对照本页手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **Linux PWM 与 timerfd 定时设定 / 调试观测与读回**：使用 dtoverlay -l、vcgencmd measure_temp 或调试器读回 sysfs /sys/class/gpio（已弃用） 与外设状态寄存器；结合物理 36/37/40：GPIO16/GPIO26/GPIO21 的实测波形/电平判断是设定异常还是电气异常。
11. **迁移与兼容性复核 · Linux PWM 与 timerfd 定时设置**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 dtparam / dtoverlay（config.txt） 等目标寄存器逐项测试。
12. **来源与边界说明（Linux PWM 与 timerfd 定时设置）**：核验日期 2026-12-16；参照 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本篇焦点 | 易错边界 |
| --- | --- | --- | --- |
| dtparam / dtoverlay（config.txt） | GPIO 模式/数据（Linux PWM 与 timerfd 定时设置） | sysfs /sys/class/gpio（已弃用） | 写前查明时钟已使能；timerfd/posix timer（用户态定时） 标志需按手册清除 |
| PWM 寄存器（PWM0/PWM1） | 中断/复用设置（Linux PWM 与 timerfd 定时设置） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；epoll 等待 GPIO fd 标志需按手册清除 |
| sysfs /sys/class/gpio（已弃用） | 定时器/PWM（Linux PWM 与 timerfd 定时设定） | sysfs /sys/class/gpio（已弃用） | 写前查明时钟已使能；RP1 IRQ（Pi 5） 标志需按手册清除 |
| timerfd_settime（用户态） | 低功耗/唤醒（Linux PWM 与 timerfd 定时设定） | sysfs /sys/class/gpio（已弃用） | 写前校验时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| /dev/watchdog（bcm2835_wdt） | 外设时钟/状态（Linux PWM 与 timerfd 定时设置） | sysfs /sys/class/gpio（已弃用） | 写前校验时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| systemctl poweroff / halt | 看门狗/复位（Linux PWM 与 timerfd 定时设定） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；pwm 中断（PWM0/PWM1） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi CM4 ·  | 主题: Linux PWM 与 timerfd 定时配置
# 焦点: sysfs /sys/class/gpio（已弃用） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向树莓派 3/4/5/Zero（Raspberry Pi CM4）的「Linux PWM 与 timerfd 定时设置」场景，先锁定焦点资源 sysfs /sys/class/gpio（已弃用） 与 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl），再用下方对照表规划引脚/寄存器/命令。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「Linux PWM 与 timerfd 定时设定」结果，超出本篇手册范围的操作不得作为量产参照。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表寄存器与引脚差异；迁移前先比对本表「Linux PWM 与 timerfd 定时设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi CM4）：围绕「Linux PWM 与 timerfd 定时设定」在 sysfs /sys/class/gpio（已弃用） 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并复核 `PWM 寄存器（PWM0/PWM1）` 的读回值。
- 任务 B：以 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 作交叉比对，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `pwm 中断（PWM0/PWM1）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: Linux PWM 与 timerfd 定时配置 | 焦点: sysfs /sys/class/gpio（已弃用）
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
gpiodetect
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的 sysfs /sys/class/gpio（已弃用） 与 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-periph-021.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：GPIO 事件与设备树中断路由（Raspber](./r02-rpi-periph-019.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：pwmchip sysfs 通道配置（Rasp](./r02-rpi-periph-021.md)
