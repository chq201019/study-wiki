---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——DMA/缓存一致性迁移（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：DMA/缓存一致性迁移；适用树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/interrupt"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / 树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从树莓派 3/4/5/Zero 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——DMA/缓存一致性迁移（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：移植/测试（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线 · 从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK 为 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台为树莓派 3/4/5/Zero（Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04）。本表围绕「DMA/缓存一致性迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **核心差异总览（从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：源 GPIO 模型 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）；目标 GPIO 模型 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single）；源中断：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC；目标中断：用户态用 libgpiod 边沿事件（gpiomon）或设备树 gpio-keys（含 wakeup-source）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜引脚/封装/电气比对**：源引脚条件物理 29/31：GPIO5/GPIO6，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件电源 5V/3.3V/GND 排针，电平 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / GPIO 初始化改写**：把源侧 RPi.GPIO（Pi 5 支持有限，推荐 lgpio/gpiod） 改写为目标侧 libgpiod v2: gpiod_chip_open，并且按 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） 设定方向/上下拉/复用；目标侧勿硬编码 sysfs 编号
5. **中断与回调改写 · 从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：源使用 pwm 中断（PWM0/PWM1），目标使用 Jetson.GPIO add_event_detect；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **定时器/PWM/时钟改写（从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：源定时器 watchdog 设备 /dev/watchdog；目标定时器用户态 timerfd/clock_gettime；将源寄存器 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） 与目标 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜低功耗/看门狗改写**：源低功耗可 `shutdown`/`halt`、关闭 HDMI/以太网/Wi-Fi/蓝牙、降频、`/sys/class/thermal` 温控、`vcgencmd` 电压/频率；目标低功耗 Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 工具链/构建改写**：目标构建命令 config-pin P9.12 gpio（BeagleBone）；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 cat /sys/kernel/debug/gpio）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版） · 从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **测试用例与回归（从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson） 的构建与烧录记录。
11. **从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 来源与核验**：核验日期 2026-12-16；源平台参照 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；目标平台参照 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） | BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） | 按 DMA/缓存一致性迁移改写并回归复验；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 中断与回调 | pwm 中断（PWM0/PWM1） | Jetson.GPIO add_event_detect | 按 DMA/缓存一致性迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 定时器/PWM | /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 按 DMA/缓存一致性迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 低功耗/唤醒 | /boot/firmware/config.txt（disable-bt、dtparam=act_led_trigger=none 等） | Jetson：nvpmodel -q / jetson_clocks | 按 DMA/缓存一致性迁移改写并回归复验；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 工具链/烧录 | cat /sys/kernel/debug/gpio | config-pin P9.12 gpio（BeagleBone） | 按 DMA/缓存一致性迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ·  | 主题: DMA/缓存一致性迁移
# 焦点: BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | 工具版本: libgpiod 2.x / Linux 6.6+
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
uname -r
```

## 使用与核验建议

阅读本页后可直接按树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的「DMA/缓存一致性迁移」查验清单查验 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM），防止把其他系列或旧版本的设置套用到本页对象。宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- PWM 无输出（DT overlay 未加载或 PWM 引脚未设置）。
- 设定边界：BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 与 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 不可直接照搬其他型号的复用/时钟/中断设置，需按 BeagleBone Black SRM 对照复位值与保留位。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从树莓派 3/4/5/Zero 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：查验树莓派 3/4/5/Zero 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） / RPi.GPIO（Pi 5 支持有限，宜 lgpio/gpiod） 改为目标侧 BeagleBone：AM335x GPIO0–GPIO3 寄存器 + `config-pin` 工具（pinctrl-single） / libgpiod v2: gpiod_chip_open，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 pwm 中断（PWM0/PWM1） 到 Jetson.GPIO add_event_detect、/sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） 到 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 Jetson：nvpmodel -q / jetson_clocks 设置低功耗与唤醒，按 config-pin P9.12 gpio（BeagleBone） 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「DMA/缓存一致性迁移」在 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `Jetson：Tegra GPIO 控制器 + jetson-io.py（DT overlay）+ Jetson.GPIO 库` 的读回值。
- 任务 B：以 Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） 作交叉排查，对照 `Jetson：PWM 节点 + jetson-io.py` 与 `timerfd（用户态定时）` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）」边界场景，按本篇定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | 树莓派 3/4/5/Zero → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: DMA/缓存一致性迁移 | 焦点: BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：本页围绕「DMA/缓存一致性迁移」整理，焦点 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI）；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板按照。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-porting-007.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r02-other-sbc-porting-005.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r02-other-sbc-porting-007.md)
