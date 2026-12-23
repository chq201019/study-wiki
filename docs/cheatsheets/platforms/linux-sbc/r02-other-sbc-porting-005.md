---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——ADC/比较器迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：ADC/比较器迁移；适用 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——ADC/比较器迁移（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 表型/平台组：移植/复验（linux-sbc / other-sbc）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：目标为 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson），目标 SDK 为 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；源平台为 RK3568/RK3566/RK3588（Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜核心差异总览**：源 GPIO 模型 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM）；目标 GPIO 模型 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay；源中断：中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，以免悬浮抖动；目标中断：各板 GPIO 中断经 SoC GPIO 控制器汇聚到 GIC/PLIC。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 引脚/封装/电气查验**：源引脚条件电源 3.3V/5V/GND 排针引脚，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 I2C/SPI 排针复用引脚，电平 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：把源侧设备树 gpio-keys/leds 节点改写为目标侧 libgpiod v2: gpiod_line_set_value，并按 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay 设置方向/上下拉/复用；目标侧多板卡通用原则：先 `gpiodetect`/`gpioinfo` 找 chip 与 line，按板级 pinout 找到相应 GPIO 编号，再用 libgpiod 申请
5. **中断与回调改写（从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：源运用 gpio-keys 中断（设备树），目标运用 gpio-keys（DT）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜定时器/PWM/时钟改写**：源定时器 RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；目标定时器 BeagleBone：AM335x 定时器 + EHRPWM；将源寄存器 timerfd_settime（用户态） 与目标 Jetson：PWM 节点 + jetson-io.py 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 低功耗/看门狗改写**：源低功耗注意 eMMC/SD 数据落盘；目标低功耗 Linux SBC 常开：`poweroff`/`reboot`、关闭未用外设（Jetson 可 `sudo nvpmodel`/`jetson_clocks` 调功耗模式；BeagleBone 可关 HDMI/调 CPU 频率）、温控风扇、`systemctl` 服务裁剪；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：目标构建命令 dtc -I fs -O dts /proc/device-tree > board.dts；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 echo 0 > /sys/class/pwm/pwmchip0/export）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 ls /sys/class/pwm/ 的构建与烧录记录。
11. **从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：核验日期 2026-12-16；源平台基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标平台基于 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） | Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay | 按 ADC/比较器迁移改写并回归复验；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 中断与回调 | gpio-keys 中断（设备树） | gpio-keys（DT） | 按 ADC/比较器迁移改写并回归测试；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 定时器/PWM | timerfd_settime（用户态） | Jetson：PWM 节点 + jetson-io.py | 按 ADC/比较器迁移改写并回归复验；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 低功耗/唤醒 | PMIC 节点（rk806/rk808）与 rtc 唤醒 | /sys/power/state | 按 ADC/比较器迁移改写并回归复验；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |
| 工具链/烧录 | echo 0 > /sys/class/pwm/pwmchip0/export | dtc -I fs -O dts /proc/device-tree > board.dts | 按 ADC/比较器迁移改写并回归复验；目标 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson |

## 命令 / 代码片段

```bash
# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson ·  | 主题: ADC/比较器迁移
# 焦点: USB/以太网/HDMI 外设接口 | 工具版本: libgpiod 2.x / Linux 6.6+
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）的「ADC/比较器迁移」时，把 USB/以太网/HDMI 外设接口作为入口、BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 作为交叉排查项，按对照表与代码片段做最小测试。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 3.3V GPIO 接入 5V 信号损坏 SoC。
- gpioinfo 找不到目标引脚（line 名/net 名不匹配，需对照板级 pinout）。
- gpioset EBUSY（被 gpio-keys/LED/驱动占用）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 USB/以太网/HDMI 外设接口的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚与电气）：复核 RK3568/RK3566/RK3588 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 USB/以太网/HDMI 外设接口的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GRF_GPIOx_y_IOMUX（引脚复用，按 SoC TRM） / 设备树 gpio-keys/leds 节点改为目标侧 Orange Pi/NanoPi：Allwinner H616/H618 或 Rockchip pinctrl + DT overlay / libgpiod v2: gpiod_line_set_value，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 gpio-keys 中断（设备树） 到 gpio-keys（DT）、timerfd_settime（用户态） 到 Jetson：PWM 节点 + jetson-io.py，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/power/state 设定低功耗与唤醒，按 dtc -I fs -O dts /proc/device-tree > board.dts 构建/烧录/调试，比对看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验） 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson）：围绕「ADC/比较器迁移」在 USB/以太网/HDMI 外设接口上搭建最小测试，记录 `config-pin -q P9.12（BeagleBone）` 的输出，并复核 `Lichee RV：D1 pinctrl-sunxi（不同）` 的读回值。
- 任务 B：以 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 作交叉查验，对照 `/dev/watchdog` 与 `I2C/SPI/UART 中断` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「PWM 无输出（DT overlay 未加载或 PWM 引脚未设定）」边界场景，按本篇定位步骤排查并用 `sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | RK3568/RK3566/RK3588 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson
# 主题: ADC/比较器迁移 | 焦点: USB/以太网/HDMI 外设接口
ls /sys/class/pwm/
cat /sys/kernel/debug/gpio
dmesg | grep -i gpio
gpiodetect
echo 'verify  done'
```

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明：核验口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 USB/以太网/HDMI 外设接口与 BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） 相关数据来自 BeagleBone Black SRM / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-other-sbc-porting-006.md)

---

**上一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r02-other-sbc-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证](./r02-other-sbc-porting-006.md)
