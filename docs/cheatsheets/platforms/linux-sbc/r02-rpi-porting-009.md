---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——定时精度与分频迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-009）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：定时精度与分频迁移；适用 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/low-power"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——定时精度与分频迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-009）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-009

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台）**：目标为 树莓派 3/4/5/Zero（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 RK3568/RK3566/RK3588（Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian）。本表围绕「定时精度与分频迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 GPIO 模型 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>）；目标 GPIO 模型 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl）；源中断：用户态 libgpiod gpiomon 监控边沿事件；目标中断：用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或 sysfs（已弃用）。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 / 引脚/封装/电气比对**：源引脚条件 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 物理 32/33：GPIO12/GPIO13（PWM0/PWM1），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：把源侧 设备树 rockchip,pins = &lt;&pcfg_pull_up> 改写为目标侧 libgpiod v1: gpiod_line_event_wait()，并且按 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） 设置方向/上下拉/复用；目标侧 I2C 引脚 GPIO2/3 板载 1.8k 上拉
5. **中断与回调改写（从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台）**：源运用 rk808/rk806 PMIC 中断，目标运用 RP1 IRQ（Pi 5）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜定时器/PWM/时钟改写**：源定时器 Linux 时钟：ARM arch_timer、rockchip timer；目标定时器 watchdog 设备 /dev/watchdog；将源寄存器 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） 与目标 config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 / 低功耗/看门狗改写**：源低功耗 深度休眠支持取决于板级 PMIC/固件与内核版本，勿假设与 MCU 相同；目标低功耗 低功耗外设可用 GPIO 中断唤醒进程；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：目标构建命令 gpiomon -c gpiochip0 17；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 ls /sys/class/pwm/）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **5 步迁移法（要点版）（从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 gpionotify -c gpiochip0 17 的构建与烧录记录。
11. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：核验日期 2026-12-16；源平台基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标平台基于 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） | Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） | 按 定时精度与分频迁移 改写并回归测试；R02-009 目标 树莓派 3/4/5/Zero |
| 中断与回调 | rk808/rk806 PMIC 中断 | RP1 IRQ（Pi 5） | 按 定时精度与分频迁移 改写并回归复验；R02-009 目标 树莓派 3/4/5/Zero |
| 定时器/PWM | 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） | config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19） | 按 定时精度与分频迁移 改写并回归测试；R02-009 目标 树莓派 3/4/5/Zero |
| 低功耗/唤醒 | /sys/class/thermal/ | /sys/class/thermal/thermal_zone0/ | 按 定时精度与分频迁移 改写并回归复验；R02-009 目标 树莓派 3/4/5/Zero |
| 工具链/烧录 | ls /sys/class/pwm/ | gpiomon -c gpiochip0 17 | 按 定时精度与分频迁移 改写并回归测试；R02-009 目标 树莓派 3/4/5/Zero |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-009 | 主题: 定时精度与分频迁移
# 焦点: 物理 29/31：GPIO5/GPIO6 | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
ls /sys/class/pwm/
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）的「定时精度与分频迁移」时，把 物理 29/31：GPIO5/GPIO6 作为入口、物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 作为交叉查验项，按对照表与代码片段做最小测试。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 物理 29/31：GPIO5/GPIO6 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 物理 29/31：GPIO5/GPIO6 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 pinctrl-rockchip 设备树节点（rockchip,pins = &lt;bank RK_Pxy RK_FUNC_GPIO &pcfg_pull_up>） / 设备树 rockchip,pins = &lt;&pcfg_pull_up> 改为目标侧 Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl） / libgpiod v1: gpiod_line_event_wait()，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 rk808/rk806 PMIC 中断 到 RP1 IRQ（Pi 5）、设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） 到 config.txt dtoverlay=pwm-2chan（旧 Pi：GPIO12/13 或 GPIO18/19），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/thermal/thermal_zone0/ 设定低功耗与唤醒，按 gpiomon -c gpiochip0 17 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次复验点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-009）

- 任务 A（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）：围绕「定时精度与分频迁移」在 物理 29/31：GPIO5/GPIO6 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `pinctrl-bcm2835 设备树节点` 的读回值。
- 任务 B：以 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1） 作交叉查验，对照 `timerfd_settime()（用户态）` 与 `watchdog（bcm2835_wdt）` 查验周期、触发沿与标志清除，记录 R02-009 实测波形。
- 任务 C：构造「gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-009｜核验人/日期：______。

```bash
# R02-009 复核命令单 | 树莓派 3/4/5/Zero | RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
# 主题: 定时精度与分频迁移 | 焦点: 物理 29/31：GPIO5/GPIO6
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R02-009 done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：本页围绕「定时精度与分频迁移」整理，焦点 物理 29/31：GPIO5/GPIO6；引脚/寄存器/电气/命令/API 以 2026-12-16 核验的官方手册为基线，实板测量仅作本板基于。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-010（同系列同表型）](./r02-rpi-porting-010.md)
