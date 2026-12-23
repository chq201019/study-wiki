---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——引脚复用与启动约束迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：引脚复用与启动约束迁移；适用 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——引脚复用与启动约束迁移（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：移植/复验（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK 为 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台为 ESP32-S3（ESP-IDF v5.5.x）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 GPIO 模型 IO_MUX_GPIOx_REG；目标 GPIO 模型 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay；源中断：可设置中断亲和性；目标中断：注意 GPIO 中断共享与去抖，勿在 Python 轮询高频信号。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 引脚/封装/电气比对**：源引脚条件 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用），电平 3.3 V；GPIO 非 5 V 耐压；目标引脚条件 I2C/SPI 排针复用引脚，电平 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：把源侧 ledc_timer_config 改写为目标侧 libgpiod v2: gpiod_chip_open，并且按 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 设置方向/上下拉/复用；目标侧所有板 3.3V 逻辑，不耐 5V
5. **中断与回调改写（从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：源运用 RTC WDT，目标运用 watchdog（/dev/watchdog）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜定时器/PWM/时钟改写**：源定时器 S3 另有 LP 定时器与 esp_timer；目标定时器 Linux 时钟：ARM arch_timer；将源寄存器 TIMG_T0ALARMHI_REG 与目标 Jetson：PWM 节点 + jetson-io.py 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 低功耗/看门狗改写**：源低功耗支持 RTC 定时器、ext0/ext1、LP GPIO 唤醒；目标低功耗深度 suspend 支持依板卡/固件；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：目标构建命令 gpioget -c gpiochip0 17；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 idf.py build）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gpioset -c gpiochip0 17=1 的构建与烧录记录。
11. **从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：核验日期 2026-12-16；源平台依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；目标平台依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | IO_MUX_GPIOx_REG | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 按引脚复用与启动约束迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 中断与回调 | RTC WDT | watchdog（/dev/watchdog） | 按引脚复用与启动约束迁移改写并回归复验；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 定时器/PWM | TIMG_T0ALARMHI_REG | Jetson：PWM 节点 + jetson-io.py | 按引脚复用与启动约束迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 低功耗/唤醒 | RTC_GPIO_ENABLE_W1TS_REG | /sys/power/state | 按引脚复用与启动约束迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 工具链/烧录 | idf.py build | gpioget -c gpiochip0 17 | 按引脚复用与启动约束迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ·  | 主题: 引脚复用与启动约束迁移
# 焦点: USB/以太网/HDMI 外设接口 | 工具版本: libgpiod 2.x / Linux 6.6+
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
uname -r
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）的「引脚复用与启动约束迁移」时，把 USB/以太网/HDMI 外设接口作为入口、BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 作为交叉排查项，按对照表与代码片段做最小测试。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- Jetson 40-pin GPIO 编号按 BOARD/BCM/CVM 混用导致控制错引脚。
- BeagleBone config-pin 报错（未安装/overlay 未加载/pinmux 冲突）。
- Jetson jetson-io.py 不可用（JetPack 版本/硬件不支持）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 USB/以太网/HDMI 外设接口的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：复核 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 USB/以太网/HDMI 外设接口的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 IO_MUX_GPIOx_REG / ledc_timer_config 改为目标侧 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay / libgpiod v2: gpiod_chip_open，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 RTC WDT 到 watchdog（/dev/watchdog）、TIMG_T0ALARMHI_REG 到 Jetson：PWM 节点 + jetson-io.py，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/power/state 设定低功耗与唤醒，按 gpioget -c gpiochip0 17 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「引脚复用与启动约束迁移」在 USB/以太网/HDMI 外设接口上搭建最小复验，记录 `dmesg / grep -i gpio` 的输出，并复核 `Lichee RV：D1 pinctrl-sunxi（不同）` 的读回值。
- 任务 B：以 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 作交叉排查，对照 `/dev/watchdog` 与 `BeagleBone config-pin + DT 中断` 排查周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「3.3V GPIO 接入 5V 信号损坏 SoC」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: 引脚复用与启动约束迁移 | 焦点: USB/以太网/HDMI 外设接口
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
config-pin P9.12 gpio（BeagleBone）
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：口径：适用 ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次比对；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-porting-002.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速](./r02-other-sbc-pinout-022.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r02-other-sbc-porting-002.md)
