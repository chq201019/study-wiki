---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——RTC/低功耗定时迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R02-004）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：RTC/低功耗定时迁移；适用 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——RTC/低功耗定时迁移（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R02-004）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-004

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero），目标 SDK 为 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台为 全志 H3/H6/A64/D1（Linux 6.1/6.6 mainline（pinctrl-sunxi）。本表围绕「RTC/低功耗定时迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台 / 核心差异总览**：源 GPIO 模型 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚）；目标 GPIO 模型 pinctrl-bcm2835 设备树节点；源中断：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）；目标中断：Linux GPIO 中断经 pinctrl-bcm2835/RP1 控制器汇聚到 GIC。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气复核 · 从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台**：源引脚条件 PA0–PA31（H3/H6/A64/D1 通用/外设复用），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 物理 35/38/40：GPIO19/20/21（I2S/PCM/SPI1），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并复核启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台）**：把源侧 libgpiod v2: gpiod_chip_request_lines() 改写为目标侧 pinctrl（命令行复用管理），并按 pinctrl-bcm2835 设备树节点 设置方向/上下拉/复用；目标侧 树莓派 40-pin 均非 5V 耐压（3.3V 逻辑，直接接 5V 会损坏 SoC）
5. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜中断与回调改写**：源使用 timerfd（用户态定时），目标使用 epoll 等待 GPIO fd；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项复核。
6. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台 / 定时器/PWM/时钟改写**：源定时器 用户态 timerfd/clock_gettime；目标定时器 Linux 内核时钟：ARM 架构 timer / arch_timer、bcm2835 系统定时器、RP1 定时器；将源寄存器 timerfd_settime()（用户态） 与目标 Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档） 对照，按目标时钟源重算分频/周期/比较值并复核 PWM 极性。
7. **低功耗/看门狗改写 · 从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台**：源低功耗 注意 SD/eMMC 落盘；目标低功耗 树莓派无深度睡眠（Linux SBC 常开）；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台）**：目标构建命令 ls /sys/class/pwm/pwmchip0/；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 gpioget -c gpiochip0 6）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平查验；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台 / 测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 dtoverlay -l 的构建与烧录记录。
11. **易错边界与回滚 · 从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台）**：核验日期 2026-12-16；源平台参照 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；目标平台参照 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） | pinctrl-bcm2835 设备树节点 | 按 RTC/低功耗定时迁移 改写并回归测试；R02-004 目标 树莓派 3/4/5/Zero |
| 中断与回调 | timerfd（用户态定时） | epoll 等待 GPIO fd | 按 RTC/低功耗定时迁移 改写并回归复验；R02-004 目标 树莓派 3/4/5/Zero |
| 定时器/PWM | timerfd_settime()（用户态） | Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档） | 按 RTC/低功耗定时迁移 改写并回归测试；R02-004 目标 树莓派 3/4/5/Zero |
| 低功耗/唤醒 | /sys/power/state | vcgencmd measure_temp/measure_volts/clock | 按 RTC/低功耗定时迁移 改写并回归测试；R02-004 目标 树莓派 3/4/5/Zero |
| 工具链/烧录 | gpioget -c gpiochip0 6 | ls /sys/class/pwm/pwmchip0/ | 按 RTC/低功耗定时迁移 改写并回归复验；R02-004 目标 树莓派 3/4/5/Zero |

## 命令 / 代码片段

```bash
# 树莓派 3/4/5/Zero · 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R02-004 | 主题: RTC/低功耗定时迁移
# 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） | 工具版本: libgpiod 2.x / Linux 6.6+
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
uname -r
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）的「RTC/低功耗定时迁移」场景，先锁定焦点资源 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 与 物理 36/37/40：GPIO16/GPIO26/GPIO21，再用下方对照表规划引脚/寄存器/命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R02-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 写 duty_cycle 报 EINVAL（period 未设或 duty > period）。
- config.txt 修改不生效（Pi 5/Bookworm 路径应为 /boot/firmware/config.txt）。
- GPIO 接 5V 信号导致 SoC 损坏/引脚钳位（3.3V 不耐压）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「RTC/低功耗定时迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：查验 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 PIO 寄存器：Pn_CFG0–3（pinmux，4 bit/引脚） / libgpiod v2: gpiod_chip_request_lines() 改为目标侧 pinctrl-bcm2835 设备树节点 / pinctrl（命令行复用管理），并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 timerfd（用户态定时） 到 epoll 等待 GPIO fd、timerfd_settime()（用户态） 到 Pi 5 RP1 PWM 设备树节点（pwm1/pwm2 等，按 RP1 文档），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 vcgencmd measure_temp/measure_volts/clock 设定低功耗与唤醒，按 ls /sys/class/pwm/pwmchip0/ 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-004）

- 任务 A（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）：围绕「RTC/低功耗定时迁移」在 物理 32/33：GPIO12/GPIO13（PWM0/PWM1） 上搭建最小复验，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `dtparam / dtoverlay（config.txt）` 的读回值。
- 任务 B：以 物理 36/37/40：GPIO16/GPIO26/GPIO21 作交叉查验，对照 `/dev/watchdog（bcm2835_wdt）` 与 `I2C/SPI/UART 中断（Linux 驱动）` 查验周期、触发沿与标志清除，记录 R02-004 实测波形。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-004｜核验人/日期：______。

```bash
# R02-004 复核命令单 | 树莓派 3/4/5/Zero | 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
# 主题: RTC/低功耗定时迁移 | 焦点: 物理 32/33：GPIO12/GPIO13（PWM0/PWM1）
ls /sys/class/pwm/pwmchip0/
dtoverlay -l
vcgencmd measure_temp
gpiodetect
echo 'verify R02-004 done'
```

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明：口径：适用 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero，主题「RTC/低功耗定时迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次复核；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-005（同系列同表型）](./r02-rpi-porting-005.md)
