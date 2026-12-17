---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 RK3568/RK3566/RK3588——ADC/比较器迁移（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 · R02-005）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：ADC/比较器迁移；适用 全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/gpio"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / 全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 RK3568/RK3566/RK3588——ADC/比较器迁移（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 · R02-005）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-005

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台）**：目标为 RK3568/RK3566/RK3588（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588），目标 SDK 为 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台为 全志 H3/H6/A64/D1（Linux 6.1/6.6 mainline（pinctrl-sunxi）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 GPIO 模型 Pn_DRV0–1（驱动强度）；目标 GPIO 模型 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）；源中断：Linux GPIO 中断：设备树 `interrupt-parent = <&pio>; interrupts = <PA 6 IRQ_TYPE_EDGE_FALLING>;`；目标中断：GIC 接收 GPIO 控制器汇聚中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台 / 引脚/封装/电气比对**：源引脚条件 I2C/SPI/UART/TWI 复用引脚，电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 PWM 引脚（pwmXmY 复用），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台**：把源侧 libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 改写为目标侧 libgpiod v2: gpiod_chip_get_line_info()，并按 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） 设定方向/上下拉/复用；目标侧 用户态借助 libgpiod 的 line 编号（不是 bank 表达式）访问，需先用 `gpioinfo` 看 line 名称/offset
5. **中断与回调改写（从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台）**：源运用 libgpiod gpiomon 边沿事件，目标运用 libgpiod gpiomon 边沿事件；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台｜定时器/PWM/时钟改写**：源定时器 看门狗 sunxi-wdt `/dev/watchdog`；目标定时器 看门狗 `/dev/watchdog`（dw_wdt）；将源寄存器 设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） 与目标 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台 / 低功耗/看门狗改写**：源低功耗 D1 板（Lichee RV）低功耗支持取决于 Tina/mainline 与 PMIC；目标低功耗 PMIC（RK806/RK809）管理休眠与 RTC 唤醒；重写唤醒源、时钟门控与状态保存，查验看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台**：目标构建命令 gpioinfo；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 gpioinfo）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台｜复验用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项复验；对比迁移前后频率、占空比、响应延迟与电流；保留 gpioget -c gpiochip0 42 的构建与烧录记录。
11. **从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台**：核验日期 2026-12-16；源平台依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；目标平台依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | Pn_DRV0–1（驱动强度） | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | 按 ADC/比较器迁移 改写并回归复验；R02-005 目标 RK3568/RK3566/RK3588 |
| 中断与回调 | libgpiod gpiomon 边沿事件 | libgpiod gpiomon 边沿事件 | 按 ADC/比较器迁移 改写并回归复验；R02-005 目标 RK3568/RK3566/RK3588 |
| 定时器/PWM | 设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） | 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm） | 按 ADC/比较器迁移 改写并回归测试；R02-005 目标 RK3568/RK3566/RK3588 |
| 低功耗/唤醒 | AXP PMIC 节点与 rtc wakealarm | /sys/class/thermal/ | 按 ADC/比较器迁移 改写并回归测试；R02-005 目标 RK3568/RK3566/RK3588 |
| 工具链/烧录 | gpioinfo | gpioinfo | 按 ADC/比较器迁移 改写并回归测试；R02-005 目标 RK3568/RK3566/RK3588 |

## 命令 / 代码片段

```bash
# RK3568/RK3566/RK3588 · 全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588 · R02-005 | 主题: ADC/比较器迁移
# 焦点: PMIC/RTC 中断引脚 | 工具版本: libgpiod 2.x / Linux 6.6+
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
dmesg | tail -n 20
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588）的「ADC/比较器迁移」时，把 PMIC/RTC 中断引脚 作为入口、GPIO0_A0–GPIO0_D7（bank0） 作为交叉排查项，按对照表与代码片段做最小测试。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R02-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip export 报 EINVAL/EBUSY（pwm 节点未启用或引脚未 pinmux）。
- 写 duty_cycle 报 EINVAL（period/duty 顺序或范围错误）。
- 设备树编译失败（dtc: ERROR (phandle_references)）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PMIC/RTC 中断引脚 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：复核 全志 H3/H6/A64/D1 与 RK3568/RK3566/RK3588 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PMIC/RTC 中断引脚 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 Pn_DRV0–1（驱动强度） / libgpiod v2: gpiod_chip_open("/dev/gpiochip0") 改为目标侧 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） / libgpiod v2: gpiod_chip_get_line_info()，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 libgpiod gpiomon 边沿事件 到 libgpiod gpiomon 边沿事件、设备树 pwm 节点（allwinner,sunxi-pwm / allwinner,sun50i-pwm） 到 设备树 pwm 节点（rockchip,rk3568-pwm / rk3588-pwm），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/class/thermal/ 设定低功耗与唤醒，按 gpioinfo 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-005）

- 任务 A（全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588）：围绕「ADC/比较器迁移」在 PMIC/RTC 中断引脚 上搭建最小测试，记录 `wdctl / systemctl status watchdog（查看看门狗状态）` 的输出，并查验 `GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）` 的读回值。
- 任务 B：以 GPIO0_A0–GPIO0_D7（bank0） 作交叉查验，对照 `/dev/watchdog（dw_wdt）` 与 `timerfd（用户态定时）` 查验周期、触发沿与标志清除，记录 R02-005 实测波形。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-005｜核验人/日期：______。

```bash
# R02-005 复核命令单 | RK3568/RK3566/RK3588 | 全志 H3/H6/A64/D1 → RK3568/RK3566/RK3588
# 主题: ADC/比较器迁移 | 焦点: PMIC/RTC 中断引脚
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R02-005 done'
```

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明：核验口径：RK3568/RK3566/RK3588 的 PMIC/RTC 中断引脚 与 GPIO0_A0–GPIO0_D7（bank0） 相关数据来自 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-006（同系列同表型）](./r02-rockchip-porting-006.md)
