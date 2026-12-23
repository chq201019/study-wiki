---
title: "树莓派 3/4/5/Zero 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（Raspberry Pi 5 (8GB)）"
description: "树莓派 3/4/5/Zero 外设/寄存器速查表：pinctrl 设备树 pinmux 配置；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rpi"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rpi"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 外设/寄存器速查表：pinctrl 设备树 pinmux 配置（Raspberry Pi 5 (8GB)）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：外设/寄存器（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **外设与寄存器总览 · pinctrl 设备树 pinmux 设置**：树莓派 3/4/5/Zero（Raspberry Pi 5 (8GB)）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；核心外设涵盖 GPIO、中断/定时器、PWM 与低功耗控制。本篇聚焦「pinctrl 设备树 pinmux 设置」，寄存器名与位域以本篇参考手册为准。
2. **GPIO/引脚控制寄存器（pinctrl 设备树 pinmux 设定）**：dtparam / dtoverlay（config.txt）、PWM 寄存器（PWM0/PWM1）、sysfs /sys/class/gpio（已弃用） 覆盖方向/复用/上下拉/数据；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 使用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`。重点查验 sysfs /sys/class/gpio（已弃用） 的复位值与访问宽度。
3. **pinctrl 设备树 pinmux 设定｜中断控制器与标志清除**：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）；典型向量/中断源 timerfd/posix timer（用户态定时）、epoll 等待 GPIO fd；中断标志通常写 1 清或在 ISR 读状态清零，未清标志会造成重复进入或丢失边沿。
4. **pinctrl 设备树 pinmux 设定 / 定时器/PWM 寄存器**：用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；PWM 资源：需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；关键寄存器 timerfd_settime（用户态）、/sys/class/pwm/pwmchip0/pwm0/enable；树莓派硬件 PWM 通道有限且引脚复用需经由 dtoverlay 启用（如 `dtoverlay=pwm-2chan,pin=12,func=4,pin2=13,func2=4`）；启用后 `/sys/class/pwm/pwmchip0` 出现，写 period/duty_cycle 前先设 period 且 duty ≤ period
5. **低功耗控制寄存器 · pinctrl 设备树 pinmux 设置**：低功耗外设可用 GPIO 中断唤醒进程；相关寄存器 systemctl poweroff / halt、rtcwake（部分固件支持）；进入前后按顺序设置唤醒源、清 pending、关闭未用时钟，并查明唤醒后的时钟恢复。
6. **时钟使能、复位与访问前提（pinctrl 设备树 pinmux 设置）**：记录与复现时保留 sysfs /sys/class/gpio（已弃用） 的外设时钟/复位是否已使能；vcgencmd measure_temp 可用于查明构建目标与工具版本；写寄存器前查明外设未处于复位状态、位宽与保留位按手册处理。
7. **pinctrl 设备树 pinmux 设定｜寄存器设定顺序（焦点 sysfs /sys/class/gpio（已弃用））**：先时钟/复位，再引脚复用与方向，再外设参数（周期/比较值/触发沿），再清标志、开中断，最后使能外设输出；设定完成后回读 sysfs /sys/class/gpio（已弃用） 与 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 校验写入生效。
8. **pinctrl 设备树 pinmux 设定 / 中断优先级与并发**：RP1 IRQ（Pi 5） 等中断共享/嵌套时需设优先级、防止在 ISR 中阻塞或调用非可重入函数；RTOS 场景用队列/信号量移交任务处理，共享变量加 volatile/临界区保护。
9. **高发寄存器误配与勘误 · pinctrl 设备树 pinmux 设定**：禁止把其他系列寄存器/位域套用到树莓派 3/4/5/Zero；config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt） 是「pinctrl 设备树 pinmux 设定」高发异常；对照本篇手册与勘误表查验寄存器复位值、保留位和写入顺序。
10. **调试观测与读回（pinctrl 设备树 pinmux 设定）**：运用 gpiodetect、gpioinfo 或调试器读回 sysfs /sys/class/gpio（已弃用） 与外设状态寄存器；结合物理 36/37/40：GPIO16/GPIO26/GPIO21 的实测波形/电平判断是设定故障还是电气故障。
11. **pinctrl 设备树 pinmux 设定｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；更换系列/型号时先重写时钟与引脚复用初始化，再对照 dtparam / dtoverlay（config.txt） 等目标寄存器逐项测试。
12. **pinctrl 设备树 pinmux 设置 / 来源与边界说明**：核验日期 2026-12-16；参照 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本页焦点 | 易错边界 |
| --- | --- | --- | --- |
| dtparam / dtoverlay（config.txt） | GPIO 模式/数据（pinctrl 设备树 pinmux 设置） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；timerfd/posix timer（用户态定时） 标志需按手册清除 |
| PWM 寄存器（PWM0/PWM1） | 中断/复用设置（pinctrl 设备树 pinmux 设置） | sysfs /sys/class/gpio（已弃用） | 写前查明时钟已使能；epoll 等待 GPIO fd 标志需按手册清除 |
| sysfs /sys/class/gpio（已弃用） | 定时器/PWM（pinctrl 设备树 pinmux 设置） | sysfs /sys/class/gpio（已弃用） | 写前查明时钟已使能；RP1 IRQ（Pi 5） 标志需按手册清除 |
| timerfd_settime（用户态） | 低功耗/唤醒（pinctrl 设备树 pinmux 设定） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；gpio-keys 中断（设备树） 标志需按手册清除 |
| /dev/watchdog（bcm2835_wdt） | 外设时钟/状态（pinctrl 设备树 pinmux 设定） | sysfs /sys/class/gpio（已弃用） | 写前查明时钟已使能；libgpiod gpiomon 边沿事件标志需按手册清除 |
| systemctl poweroff / halt | 看门狗/复位（pinctrl 设备树 pinmux 设置） | sysfs /sys/class/gpio（已弃用） | 写前核实时钟已使能；pwm 中断（PWM0/PWM1） 标志需按手册清除 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi 5 (8GB) ·  | 主题: pinctrl 设备树 pinmux 配置
# 焦点: sysfs /sys/class/gpio（已弃用） | 工具版本: libgpiod 2.x / Linux 6.6+
vcgencmd measure_temp
gpiodetect
gpioinfo
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi 5 (8GB) 的「pinctrl 设备树 pinmux 设置」复核清单查验 sysfs /sys/class/gpio（已弃用） 与 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 设备树 overlay 与内核版本不匹配导致加载失败。
- 设置边界：sysfs /sys/class/gpio（已弃用） 与 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「pinctrl 设备树 pinmux 设定」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项复验中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「pinctrl 设备树 pinmux 设置」在 sysfs /sys/class/gpio（已弃用） 上搭建最小复验，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并复核 `PWM 寄存器（PWM0/PWM1）` 的读回值。
- 任务 B：以 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 作交叉查验，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `pwm 中断（PWM0/PWM1）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）」边界场景，按本页定位步骤排查并用 `ls /sys/class/pwm/pwmchip0/` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: pinctrl 设备树 pinmux 配置 | 焦点: sysfs /sys/class/gpio（已弃用）
vcgencmd measure_temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：本页围绕「pinctrl 设备树 pinmux 设定」整理，焦点 sysfs /sys/class/gpio（已弃用）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-periph-007.md)

---

**上一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：外设时钟使能与复位（Raspberry Pi](./r02-rpi-periph-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 外设/寄存器速查表：gpiod 边沿计数与正交解码（Raspber](./r02-rpi-periph-007.md)
