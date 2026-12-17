---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——引脚复用与启动约束迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-001）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：引脚复用与启动约束迁移；适用 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R02 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/interrupt"
  - "round/r02"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R02"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 RK3568/RK3566/RK3588 迁到 全志 H3/H6/A64/D1——引脚复用与启动约束迁移（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R02-001

## 适用范围与版本

- 适用型号：RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 表型/平台组：移植/复验（linux-sbc / allwinner）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台）**：目标为 全志 H3/H6/A64/D1（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1），目标 SDK 为 Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台为 RK3568/RK3566/RK3588（Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian）。本篇围绕「引脚复用与启动约束迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 GPIO 模型 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断）；目标 GPIO 模型 Pn_DRV0–1（驱动强度）；源中断：GIC 接收 GPIO 控制器汇聚中断；目标中断：GIC（ARM）或 PLIC（D1 RISC-V）接收 PIO 中断。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台 / 引脚/封装/电气比对**：源引脚条件 GPIO2_A0–GPIO2_D7（bank2），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；目标引脚条件 PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用），电平 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。先建立引脚对照表并比对启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台**：把源侧 timerfd_create()/epoll_wait() 改写为目标侧 open("/dev/watchdog") + write，并且按 Pn_DRV0–1（驱动强度） 设置方向/上下拉/复用；目标侧 Linux 用户态仍用 libgpiod 的 line 编号访问，编号与 bank×32+pin 及驱动 base 相关（不同内核/SoC 可能不同），务必 `gpioinfo`/`gpiodetect` 复核而非硬编码
5. **中断与回调改写（从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台）**：源运用 timerfd（用户态定时），目标运用 timerfd（用户态定时）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项比对。
6. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜定时器/PWM/时钟改写**：源定时器 Linux 时钟：ARM arch_timer、rockchip timer；目标定时器 pwm-sunxi 驱动借助 `/sys/class/pwm/pwmchipN` 暴露通道，通道数按 SoC/DT；将源寄存器 rtc 节点 /dev/rtc0（hctosys/wakealarm） 与目标 /dev/rtc0（AXP/内部 RTC，wakealarm） 对照，按目标时钟源重算分频/周期/比较值并查验 PWM 极性。
7. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台 / 低功耗/看门狗改写**：源低功耗 PMIC（RK806/RK809）管理休眠与 RTC 唤醒；目标低功耗 AXP PMIC 管理电源与 RTC 唤醒（H3/H6/A64 板）；重写唤醒源、时钟门控与状态保存，复核看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台**：目标构建命令 dmesg | grep -i sunxi；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 wdctl / systemctl status watchdog（查看看门狗状态））不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台）**：① 引脚/电源/电平复核；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归复验与记录；相应下方 5 步清单逐项打勾。
10. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 xfel version（D1 HID/FEL 工具） 的构建与烧录记录。
11. **从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台**：核验日期 2026-12-16；源平台依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；目标平台依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） | Pn_DRV0–1（驱动强度） | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 全志 H3/H6/A64/D1 |
| 中断与回调 | timerfd（用户态定时） | timerfd（用户态定时） | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 全志 H3/H6/A64/D1 |
| 定时器/PWM | rtc 节点 /dev/rtc0（hctosys/wakealarm） | /dev/rtc0（AXP/内部 RTC，wakealarm） | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 全志 H3/H6/A64/D1 |
| 低功耗/唤醒 | systemctl poweroff / reboot | xfel 复位/读写（D1 FEL 工具，按 D1 文档） | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 全志 H3/H6/A64/D1 |
| 工具链/烧录 | wdctl / systemctl status watchdog（查看看门狗状态） | dmesg / grep -i sunxi | 按 引脚复用与启动约束迁移 改写并回归测试；R02-001 目标 全志 H3/H6/A64/D1 |

## 命令 / 代码片段

```bash
# 全志 H3/H6/A64/D1 · RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1 · R02-001 | 主题: 引脚复用与启动约束迁移
# 焦点: PG0–PG31（H3/H6/A64/D1） | 工具版本: libgpiod 2.x / Linux 6.6+
dmesg | grep -i sunxi
xfel version（D1 HID/FEL 工具）
gpiodetect
uname -r
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）的「引脚复用与启动约束迁移」时，把 PG0–PG31（H3/H6/A64/D1） 作为入口、D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R02-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- 主线内核与厂商 BSP DT 不一致导致外设缺失。
- watchdog 重启（未喂狗或默认启用）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 PG0–PG31（H3/H6/A64/D1） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。
- 版本边界：Linux 6.1/6.6 mainline（pinctrl-sunxi；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RK3568/RK3566/RK3588 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 RK3568/RK3566/RK3588 与 全志 H3/H6/A64/D1 的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 PG0–PG31（H3/H6/A64/D1） 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 GPIO_INTEN/INTMASK/INTTYPE/INTSTATUS/POLARITY（中断） / timerfd_create()/epoll_wait() 改为目标侧 Pn_DRV0–1（驱动强度） / open("/dev/watchdog") + write，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 timerfd（用户态定时） 到 timerfd（用户态定时）、rtc 节点 /dev/rtc0（hctosys/wakealarm） 到 /dev/rtc0（AXP/内部 RTC，wakealarm），按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 xfel 复位/读写（D1 FEL 工具，按 D1 文档） 设定低功耗与唤醒，按 dmesg | grep -i sunxi 构建/烧录/调试，查验看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测频率/电流与遗留差异。

## R02 实作任务单（R02-001）

- 任务 A（RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1）：围绕「引脚复用与启动约束迁移」在 PG0–PG31（H3/H6/A64/D1） 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并查验 `Pn_DRV0–1（驱动强度）` 的读回值。
- 任务 B：以 D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual） 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `pwm-sunxi 中断` 排查周期、触发沿与标志清除，记录 R02-001 实测波形。
- 任务 C：构造「D1 使用 H3/H6 的设备树/引脚功能错误（SoC 差异）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/thermal/thermal_zone0/temp` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜范围：GPIO/中断/定时器/PWM/低功耗｜R02-001｜核验人/日期：______。

```bash
# R02-001 复核命令单 | 全志 H3/H6/A64/D1 | RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1
# 主题: 引脚复用与启动约束迁移 | 焦点: PG0–PG31（H3/H6/A64/D1）
xfel version（D1 HID/FEL 工具）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
echo 'verify R02-001 done'
```

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明：口径：适用 RK3568/RK3566/RK3588 → 全志 H3/H6/A64/D1，主题「引脚复用与启动约束迁移」，所有寄存器/引脚/命令须按相应版本官方手册再次查验；未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R02-002（同系列同表型）](./r02-allwinner-porting-002.md)
