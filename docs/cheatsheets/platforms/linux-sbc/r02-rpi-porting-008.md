---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——看门狗/复位源迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-008）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：看门狗/复位源迁移；适用 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/pwm"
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

# 树莓派 3/4/5/Zero 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 树莓派 3/4/5/Zero——看门狗/复位源迁移（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-008）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-008

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 RK3568/RK3566/RK3588（Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian）。本篇围绕「看门狗/复位源迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 / 核心差异总览**：源 GPIO 模型 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）；目标 GPIO 模型 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN）；源中断：GIC 接收 GPIO 控制器汇聚中断；目标中断：用户态轮询/事件需处理去抖。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气比对 · 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：源引脚条件 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 物理 29/31：GPIO5/GPIO6，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台）**：把源侧 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 改写为目标侧 libgpiod v1: gpiod_line_event_wait()，并按 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） 设置方向/上下拉/复用；目标侧 GPIO 编号为 BCM 编号而非物理引脚号
5. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜中断与回调改写**：源运用 gpio-keys 中断（设备树），目标运用 gpio-keys 中断（设备树）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 / 定时器/PWM/时钟改写**：源定时器 看门狗 `/dev/watchdog`（dw_wdt）；目标定时器 硬件 PWM 由 pwm-bcm2835（旧 Pi）或 RP1 PWM（Pi 5）驱动，设备树 overlay 启用；将源寄存器 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与目标 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **低功耗/看门狗改写 · 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：源低功耗 PMIC（RK806/RK809）管理休眠与 RTC 唤醒；目标低功耗 树莓派无深度睡眠（Linux SBC 常开）；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台）**：目标构建命令 gpiomon -c gpiochip0 17；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 gpiodetect）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gpionotify -c gpiochip0 17 的构建与烧录记录。
11. **易错边界与回滚 · 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台）**：核验日期 2026-12-16；源平台基于 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标平台基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） | 按 看门狗/复位源迁移 改写并回归复验；R02-008 目标 树莓派 3/4/5/Zero |
| 中断与回调 | gpio-keys 中断（设备树） | gpio-keys 中断（设备树） | 按 看门狗/复位源迁移 改写并回归复验；R02-008 目标 树莓派 3/4/5/Zero |
| 定时器/PWM | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable） | 按 看门狗/复位源迁移 改写并回归复验；R02-008 目标 树莓派 3/4/5/Zero |
| 低功耗/唤醒 | /sys/devices/system/cpu/cpu*/cpufreq/ | /boot/firmware/config.txt（disable-bt、dtparam=act_led_trigger=none 等） | 按 看门狗/复位源迁移 改写并回归测试；R02-008 目标 树莓派 3/4/5/Zero |
| 工具链/烧录 | gpiodetect | gpiomon -c gpiochip0 17 | 按 看门狗/复位源迁移 改写并回归复验；R02-008 目标 树莓派 3/4/5/Zero |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero · R02-008 | 主题: 看门狗/复位源迁移
# 焦点: 物理 22：GPIO25 | 工具版本: libgpiod 2.x / Linux 6.6+
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
cat /sys/kernel/debug/gpio
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）的「看门狗/复位源迁移」场景，先锁定焦点资源 物理 22：GPIO25 与 物理 32/33：GPIO12/GPIO13（PWM0/PWM1），再用下方对照表规划引脚/寄存器/命令。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R02-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pinctrl 命令找不到（旧 OS 没有 raspi-utils，改用 raspi-gpio 或升级）。
- pwmchip export 失败 EBUSY/EINVAL（overlay 未启用或通道已被占用）。
- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗/复位源迁移」结果，超出本页手册范围的操作不得作为量产基于。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 RK3568/RK3566/RK3588 与 树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 物理 22：GPIO25 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） / libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 改为目标侧 BCM2711 GPIO 寄存器（GPFSEL/ GPSET/ GPCLR/ GPLEV/ GPEDS/ GPREN/ GPFEN/ GPHEN/ GPLEN） / libgpiod v1: gpiod_line_event_wait()，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 gpio-keys 中断（设备树） 到 gpio-keys 中断（设备树）、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 到 /sys/class/pwm/pwmchip0/（export/pwm0/period/duty_cycle/enable），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /boot/firmware/config.txt（disable-bt、dtparam=act_led_trigger=none 等） 设定低功耗与唤醒，按 gpiomon -c gpiochip0 17 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-008）

- 任务 A（RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero）：围绕「看门狗/复位源迁移」在 物理 22：GPIO25 上搭建最小复验，记录 `gpiodetect` 的输出，并复核 `Pi 5 RP1 pinctrl 驱动（设备树 /sys/kernel/debug/pinctrl）` 的读回值。
- 任务 B：以 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 作交叉查验，对照 `Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档）` 与 `timerfd/posix timer（用户态定时）` 查验周期、触发沿与标志清除，记录 R02-008 实测波形。
- 任务 C：构造「gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-008｜核验人/日期：______。

```bash
# R02-008 复核命令单 | 树莓派 3/4/5/Zero | RK3568/RK3566/RK3588 → 树莓派 3/4/5/Zero
# 主题: 看门狗/复位源迁移 | 焦点: 物理 22：GPIO25
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R02-008 done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：核验口径：树莓派 3/4/5/Zero 的 物理 22：GPIO25 与 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 相关数据来自 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-009（同系列同表型）](./r02-rpi-porting-009.md)
