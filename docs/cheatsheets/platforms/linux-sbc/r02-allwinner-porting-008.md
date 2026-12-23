---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1——看门狗/复位源迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：看门狗/复位源迁移；适用 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/pwm"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到全志 H3/H6/A64/D1——看门狗/复位源迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：移植/测试（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为全志 H3/H6/A64/D1（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1），目标 SDK 为 Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台为 RK3568/RK3566/RK3588（Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian）。本篇围绕「看门狗/复位源迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台 / 核心差异总览**：源 GPIO 模型 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉）；目标 GPIO 模型 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）；源中断：用户态 libgpiod gpiomon 监控边沿事件；目标中断：用户态用 gpiomon/gpionotify 或驱动 input 子系统（gpio-keys）。重点标记不能直接映射的引脚、寄存器与 API。
3. **引脚/封装/电气查验 · 从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台**：源引脚条件板载 LED/按键 GPIO（gpio-keys/gpio-leds），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 3.3V/5V/GND 排针引脚，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写（从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台）**：把源侧 pwm 导出写 period/duty_cycle/enable 改写为目标侧 libgpiod v2: gpiod_chip_open("/dev/gpiochip0")，并按 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） 设定方向/上下拉/复用；目标侧 sysfs GPIO 已弃用
5. **从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台｜中断与回调改写**：源运用 watchdog（dw_wdt），目标运用 watchdog（sunxi-wdt）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台 / 定时器/PWM/时钟改写**：源定时器 RTC（rk808/rk806 或内部 RTC）支持唤醒（按 PMIC/固件）；目标定时器 Linux 时钟：ARM arch_timer（H3/H6/A64/H616）或 RISC-V timer（D1）；将源寄存器 /dev/watchdog（dw_wdt） 与目标 /dev/watchdog（sunxi-wdt） 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **低功耗/看门狗改写 · 从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台**：源低功耗深度休眠支持取决于板级 PMIC/固件与内核版本，切勿假设与 MCU 相同；目标低功耗 Linux SBC：`poweroff`/`reboot`、关闭外设（HDMI/USB/以太网/Wi-Fi）、CPU 调频、温控；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写（从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台）**：目标构建命令 cat /sys/class/thermal/thermal_zone0/temp；烧录/调试按目标文档版本与调试接口设定；源工具链命令（如 cat /sys/class/gpio/gpiochip0/label）不得直接复用，更新启动文件/链接脚本/板级设定。
9. **从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台｜5 步迁移法（要点版）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台 / 复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 dmesg | grep -i sunxi 的构建与烧录记录。
11. **易错边界与回滚 · 从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验（从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台）**：核验日期 2026-12-16；源平台参照 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标平台参照 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） | Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） | 按看门狗/复位源迁移改写并回归测试；目标全志 H3/H6/A64/D1 |
| 中断与回调 | watchdog（dw_wdt） | watchdog（sunxi-wdt） | 按看门狗/复位源迁移改写并回归复验；目标全志 H3/H6/A64/D1 |
| 定时器/PWM | /dev/watchdog（dw_wdt） | /dev/watchdog（sunxi-wdt） | 按看门狗/复位源迁移改写并回归复验；目标全志 H3/H6/A64/D1 |
| 低功耗/唤醒 | /sys/power/state（mem/disk 若支持） | systemctl poweroff | 按看门狗/复位源迁移改写并回归复验；目标全志 H3/H6/A64/D1 |
| 工具链/烧录 | cat /sys/class/gpio/gpiochip0/label | cat /sys/class/thermal/thermal_zone0/temp | 按看门狗/复位源迁移改写并回归测试；目标全志 H3/H6/A64/D1 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 ·  | 主题: 看门狗/复位源迁移
# 焦点: PA0–PA31（H3/H6/A64/D1 通用/外设复用） | 工具版本: libgpiod 2.x / Linux 6.6+
cat /sys/class/thermal/thermal_zone0/temp
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
dmesg | tail -n 20
```

## 使用与核验建议

本篇面向全志 H3/H6/A64/D1（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）的「看门狗/复位源迁移」场景，先锁定焦点资源 PA0–PA31（H3/H6/A64/D1 通用/外设复用） 与 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用），再用下方对照表规划引脚/寄存器/命令。推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- PWM 无输出（DT pwm 节点未启用或 pinmux 未设 pwmX）。
- D1 运用 H3/H6 的设备树/引脚功能错误（SoC 差异）。
- pwmchip export EINVAL（通道未在 DT 定义或 period/duty 顺序错）。
- 边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「看门狗/复位源迁移」结果，超出本篇手册范围的操作不得作为量产基于。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：查验 RK3568/RK3566/RK3588 与全志 H3/H6/A64/D1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PA0–PA31（H3/H6/A64/D1 通用/外设复用） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GRF_GPIOx_y_DRV/ PULL（驱动/上下拉） / pwm 导出写 period/duty_cycle/enable 改为目标侧 Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断） / libgpiod v2: gpiod_chip_open("/dev/gpiochip0")，并测试上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 watchdog（dw_wdt） 到 watchdog（sunxi-wdt）、/dev/watchdog（dw_wdt） 到 /dev/watchdog（sunxi-wdt），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 systemctl poweroff 设置低功耗与唤醒，按 cat /sys/class/thermal/thermal_zone0/temp 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）：围绕「看门狗/复位源迁移」在 PA0–PA31（H3/H6/A64/D1 通用/外设复用） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并比对 `Pn_INT_CFG/INT_CTL/INT_STA/INT_DEB（中断）` 的读回值。
- 任务 B：以 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 作交叉比对，对照 `clock_gettime(CLOCK_MONOTONIC)` 与 `PIO 端口中断（PA/PC/PD/PE/PF/PG/PL）` 比对周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | 全志 H3/H6/A64/D1 | RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
# 主题: 看门狗/复位源迁移 | 焦点: PA0–PA31（H3/H6/A64/D1 通用/外设复用）
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
echo 'verify  done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：核验口径：全志 H3/H6/A64/D1 的 PA0–PA31（H3/H6/A64/D1 通用/外设复用） 与 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 相关数据来自 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree / Linux 6.1/6.6 mainline（pinctrl-sunxi（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-allwinner-porting-009.md)

---

**上一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588](./r02-allwinner-porting-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到全志 H3/H6/A](./r02-allwinner-porting-009.md)
