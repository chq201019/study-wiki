---
title: "树莓派 3/4/5/Zero 模块接线速查表：RTC/时钟模块与唤醒接线（Raspberry Pi CM4）"
description: "树莓派 3/4/5/Zero 模块接线速查表：RTC/时钟模块与唤醒接线；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：RTC/时钟模块与唤醒接线（Raspberry Pi CM4）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **模块与平台匹配 · RTC/时钟模块与唤醒接线**：树莓派 3/4/5/Zero（Raspberry Pi CM4）接「RTC/时钟模块与唤醒接线」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；本篇以 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 作为信号/控制资源示例，接线以板级原理图和本篇数据手册为准。
2. **信号与电源接线表（RTC/时钟模块与唤醒接线）**：模块 VCC/GND 与开发板共地，信号线接 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 或超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压）；以免占用启动/程序存储/USB/调试引脚；物理 2/4：5V、物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 可作候选但需比对复用。
3. **RTC/时钟模块与唤醒接线｜GPIO 设置与驱动方式**：Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 设置方向/上下拉/开漏/推挽；UART0（GPIO14/15）默认用于串口控制台需用 raspi-config 关闭；Pi 5 运用 RP1 I/O 控制器，`pinctrl` 命令替代 `raspi-gpio`（raspi-gpio 在 Bookworm 旧 Pi 仍可用，Pi 5 用 pinctrl），设备树路径 `/boot/firmware/config.txt`（Pi 5/Bookworm）而非 `/boot/config.txt`。输入按键需上拉或下拉确定空闲电平，输出驱动 LED 串限流电阻，驱动继电器/电机务必经三极管/MOSFET/光耦。
4. **RTC/时钟模块与唤醒接线 / 中断与去抖接线**：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC 用于边沿/电平触发输入；机械按键/编码器需 RC 或软件去抖，中断引脚以免长线悬浮；典型中断源 timerfd/posix timer（用户态定时），ISR 中只置标志，消抖与业务放到主循环/任务。
5. **定时器/PWM 接线 · RTC/时钟模块与唤醒接线**：用户态用 clock_gettime(CLOCK_MONOTONIC)、timerfd_create/ timerfd_settime、nanosleep；需 config.txt 启用 dtoverlay=pwm-2chan 或 pwm；将模块控制脚接到相应定时器/PWM 通道，复核频率公式与占空比；舵机需 50 Hz 并独立 5V 供电共地，LED 调光需串联限流电阻。
6. **电平转换与保护电路（RTC/时钟模块与唤醒接线）**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块输入到 3.3V 引脚务必分压/电平转换；感性负载加续流二极管，长线加串联电阻/ESD 保护；大电流模块与 MCU 分开供电并单点共地，去耦电容靠近模块电源脚。
7. **RTC/时钟模块与唤醒接线｜低功耗与唤醒接线**：低功耗外设可用 GPIO 中断唤醒进程；需低功耗唤醒的按键/传感器接到可唤醒引脚（参考 /sys/class/thermal/thermal_zone0/），外部上下拉阻值兼顾静态漏电；休眠前关闭模块电源或使能脚。
8. **RTC/时钟模块与唤醒接线 / 多模块引脚冲突规划**：旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 与 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 并运用时，列出各自占用的 GPIO/定时器/中断/I2C 地址/SPI 片选；超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 与 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 不得同属一个冲突通道，必要时分时复用或扩展 IO。
9. **上电与复位行为查验 · RTC/时钟模块与唤醒接线**：上电瞬间 GPIO 默认态、strapping/BOOT 引脚外部电路、继电器/舵机上电抖振都要预先评估；物理 7：GPIO4（1-Wire/普通 IO） 等启动相关引脚勿接会拉偏电平的模块，复位按钮与下载自动复位电路按需隔离。
10. **调试与测量步骤（RTC/时钟模块与唤醒接线）**：先断开负载测 VCC/GND/信号电平，再接模块用 dtc -I fs -O dts /proc/device-tree > board.dts 查明目标与日志；必要时用示波器/逻辑分析仪看 PWM/中断波形，记录 config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19） 设定与实测频率。
11. **RTC/时钟模块与唤醒接线｜迁移与替换模块复核**：迁移到同系列相邻型号/其他平台前先复核本篇寄存器与引脚差异；替换模块/开发板时复核引脚复用、电平、上拉阻值、电源电流与驱动极性，先做空载点灯/回读测试再带载。
12. **RTC/时钟模块与唤醒接线 / 来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出 GPIO 绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚选择 | 电气与设置 | 注意事项 |
| --- | --- | --- | --- |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 上拉/限流/去抖 | Raspberry Pi CM4：查验引脚复用与 timerfd/posix timer（用户态定时） 边界 |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | PWM 通道与频率 | Raspberry Pi CM4：查验引脚复用与 epoll 等待 GPIO fd 边界 |
| 舵机 SG90（GPIO18 硬件 PWM 50 Hz） | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 独立供电共地 | Raspberry Pi CM4：比对引脚复用与 RP1 IRQ（Pi 5） 边界 |
| 无源蜂鸣器（GPIO12 硬件/软件 PWM） | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 续流/电平转换 | Raspberry Pi CM4：查验引脚复用与 gpio-keys 中断（设备树） 边界 |
| 继电器模块（GPIO27 + 三极管/光耦，3.3V 线圈驱动） | I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | ADC 分压与参考 | Raspberry Pi CM4：比对引脚复用与 libgpiod gpiomon 边沿事件边界 |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · Raspberry Pi CM4 ·  | 主题: RTC/时钟模块与唤醒接线
# 焦点: I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dmesg | tail -n 20
```

## 使用与核验建议

阅读本篇后可直接按 Raspberry Pi CM4 的「RTC/时钟模块与唤醒接线」比对清单查验 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 与超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压），以免把其他系列或旧版本的设置套用到本篇对象。迁移到同系列相邻型号/其他平台前先比对本篇寄存器与引脚差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）。
- gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）。
- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- 设置边界：I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 与超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 不可直接照搬其他型号的复用/时钟/中断设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表寄存器与引脚差异；迁移前先复核本表「RTC/时钟模块与唤醒接线」涉及的引脚/寄存器/API 与目标型号的差异，先跑最小系统与串口日志，再逐项测试中断、定时器/PWM 与低功耗模式；差异对照见相关跨平台速查表。

## 实作任务单

- 任务 A（Raspberry Pi CM4）：围绕「RTC/时钟模块与唤醒接线」在 I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `pinctrl-bcm2835 设备树节点` 的读回值。
- 任务 B：以超声波 HC-SR04（GPIO23 TRIG，GPIO24 ECHO 分压） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `pwm 中断（PWM0/PWM1）` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: RTC/时钟模块与唤醒接线 | 焦点: I2C OLED（GPIO2/3 SDA/SCL，1.8k 板载上拉）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/kernel/debug/gpio
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
echo 'verify  done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：口径：适用 Raspberry Pi CM4，主题「RTC/时钟模块与唤醒接线」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-rpi-wiring-011.md)

---

**上一篇**：[树莓派 3/4/5/Zero 模块接线速查表：模拟传感器 I2C/SPI 读取（Raspberr](./r02-rpi-wiring-009.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[树莓派 3/4/5/Zero 模块接线速查表：按键上拉与硬件去抖（Raspberry Pi 5](./r02-rpi-wiring-011.md)
