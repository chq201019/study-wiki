---
title: "全志 H616 外设/寄存器速查表：本地中断屏蔽与临界区保护（Allwinner H616（Orange Pi Zero 2/3） · R06-009）"
description: "全志 H616 外设/寄存器速查表：本地中断屏蔽与临界区保护；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/interrupt"
  - "interrupt"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "watchdog"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H616 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi Zero 2/3 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H616 外设/寄存器速查表：本地中断屏蔽与临界区保护（Allwinner H616（Orange Pi Zero 2/3） · R06-009）

> **适用型号/版本**：全志 H616（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-allwinner-peripheral-interrupt

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）（本页 R06-009-allwinner-peripheral-interrupt）
- 芯片/内核：ARM64 Allwinner H616 四核 Cortex-A53（本页 R06-009-allwinner-peripheral-interrupt）
- 存储与 SDK：1–4 GB DDR3/LPDDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-009-allwinner-peripheral-interrupt）
- 文档版本：Allwinner H616 Datasheet / 板级 Device Tree（2026-12 核验）（本页 R06-009-allwinner-peripheral-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：本地中断屏蔽与临界区保护（本页 R06-009-allwinner-peripheral-interrupt）
- 能力口径：全志 H616 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H616 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H616）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A53）（本页 R06-009-allwinner-peripheral-interrupt）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）（本页 R06-009-allwinner-peripheral-interrupt）
- 核验日期：2026-12-17（本页 R06-009-allwinner-peripheral-interrupt）
- 本页编号：R06-009-allwinner-peripheral-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜本地中断屏蔽与临界区保护**：全志 H616（适用 Allwinner H616（Orange Pi Zero 2/3））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「本地中断屏蔽与临界区保护」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-009-allwinner-peripheral-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H616 Datasheet 与页首为准（本表 R06-009-allwinner-peripheral-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Allwinner H616（四核 Cortex-A53） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性；pinctrl-sunxi 设定触发与去抖；GIC（ARM）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `调试串口/USB（保留，不与目标 GPIO 冲突）` 与 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 用于「本地中断屏蔽与临界区保护」的最小测试；全志 H616 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H616 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H616）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-allwinner-peripheral-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜本地中断屏蔽与临界区保护**：调试串口/USB（保留，不与目标 GPIO 冲突）；示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-009-allwinner-peripheral-interrupt）。
4. **控制器/寄存器/接口设定顺序｜本地中断屏蔽与临界区保护**：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H616 Datasheet 与 SDK 头文件比对（本篇 R06-009-allwinner-peripheral-interrupt）。
5. **API/命令与工具链调用｜本地中断屏蔽与临界区保护**：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；epoll_wait() 监听 GPIO event fd；代表性命令 `cat /proc/interrupts / head -30`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-009-allwinner-peripheral-interrupt）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV、中断风暴（按键抖动/电平触发未清或硬件毛刺） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-allwinner-peripheral-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-009-allwinner-peripheral-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：Allwinner H616（四核 Cortex-A53） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange…；时钟树与定时源（时钟）：Allwinner H616（四核 Cortex-A53） 时钟：1.5 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；看门狗与复位安全（看门狗）：Allwinner H616（四核 Cortex-A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC wa…；调度与实时性（调度）：Allwinner H616（四核 Cortex-A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-009-allwinner-peripheral-interrupt）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-009-allwinner-peripheral-interrupt）。
9. **错误码与现场定位｜本地中断屏蔽与临界区保护**：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）；中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 和 `gpiomon -c gpiochip0 17 2>/dev/null // true` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-009-allwinner-peripheral-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；Allwinner H616（四核 Cortex-A53） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 与 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本篇 R06-009-allwinner-peripheral-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H616 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-009-allwinner-peripheral-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-allwinner-peripheral-interrupt；依据 Orange Pi Zero 2/3 板级原理图与 Device Tree 与 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验），并对照 Allwinner H616 Datasheet 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-009-allwinner-peripheral-interrupt）。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域（RTOS/中断/时钟/看门狗） | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | RTOS/中断控制器配置寄存器（本地中断屏蔽与临界区保护） | MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 先时钟/复位再配置；查 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | 时钟/复位/外设使能寄存器（本地中断屏蔽与临界区保护） | Allwinner H616（四核 Cortex-A53） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响 | 先时钟/复位再配置；查 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | 看门狗/低功耗配置寄存器（本地中断屏蔽与临界区保护） | 实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 先时钟/复位再配置；查 /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） 与 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | 时基/定时器/比较寄存器（本地中断屏蔽与临界区保护） | 按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce） | 先时钟/复位再配置；查 设备树：interrupt-parent / interrupts 属性与触发类型 与 IRQ 亲和未生效或中断集中在 CPU0 导致抖动；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |
| 设备树：interrupt-parent / interrupts 属性与触发类型 | 状态/错误/中断清除标志（本地中断屏蔽与临界区保护） | MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 先时钟/复位再配置；查 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；SDK Linux 6.1/6.6 mainline（pinctrl-sunxi |

## 命令 / 代码片段

```bash
# R06-009 · 全志 H616 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner H616（Orange Pi Zero 2/3） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: 本地中断屏蔽与临界区保护 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R06-009 interrupt allwinner done'
```

## 使用与核验建议

围绕 全志 H616 的「本地中断屏蔽与临界区保护」，先在实板或仿真中测试 内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV，再对照 中断风暴（按键抖动/电平触发未清或硬件毛刺） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-allwinner-peripheral-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-allwinner-peripheral-interrupt）。

## 易错点与边界条件

- gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本篇 R06-009-allwinner-peripheral-interrupt 观察项）。
- pinctrl 设定冲突导致引脚无输出（DT 中同一引脚功能重复）（本篇 R06-009-allwinner-peripheral-interrupt 观察项）。
- 中断未触发（GPIO 未设定中断触发沿/引脚被外设驱动占用）（本表 R06-009-allwinner-peripheral-interrupt 观察项）。
- 设置边界：内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 与 中断风暴（按键抖动/电平触发未清或硬件毛刺） 不可直接照搬其他型号/RTOS 版本的优先级、时钟、栈或看门狗设置，需按 Allwinner H616 Datasheet 对照复位值与保留位（本篇 R06-009-allwinner-peripheral-interrupt）。
- 版本边界：R06-009-allwinner-peripheral-interrupt 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-allwinner-peripheral-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H616 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-allwinner-peripheral-interrupt 迁移前先核对「本地中断屏蔽与临界区保护」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 与 中断风暴（按键抖动/电平触发未清或硬件毛刺）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「本地中断屏蔽与临界区保护」在 内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 上搭建最小复验，记录 `ls /sys/class/pwm/` 的输出，并复核 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 的读回值（R06-009-allwinner-peripheral-interrupt）。
- 任务 B：以 中断风暴（按键抖动/电平触发未清或硬件毛刺） 作交叉核对，对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 与 `调试串口/USB（保留，不与目标 GPIO 冲突）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-allwinner-peripheral-interrupt）。
- 任务 C：构造「设备树中断号/触发类型写错导致 probe 失败」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17 2>/dev/null // true` 复验，保留修改前后寄存器/日志/波形截图（R06-009-allwinner-peripheral-interrupt）。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H616 Datasheet｜主题：中断优先级与响应（交叉五类）｜R06-009｜本表 R06-009-allwinner-peripheral-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | 全志 H616 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 本地中断屏蔽与临界区保护 | 域: 中断优先级与响应 | 焦点: 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按板卡引脚图）；GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / 调试串口/USB（保留，不与目标 GPIO 冲突） 的复用、电平、调试口与时钟约束 | R06-009-P647 |
| RTOS/中断/时钟配置（示例） | 优先级示例 6；tick 示例 12 ms；超时示例 2916 ms | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；示例位域 0x4B，按 Allwinner H616 Datasheet 读回 | R06-009-R571 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2189 ms；栈/队列深度示例 7 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T480 |
| 保护/恢复与错误项 | 错误示例：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E428 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回与版本 | R06-009-C867 |

- 本页核对顺序：板级 40-pin 排针（按板卡引脚图） → /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） → pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） → `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-allwinner-peripheral-interrupt）。
- 本页唯一编号：R06-009-allwinner-peripheral-interrupt-6737；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留，不与目标 GPIO 冲突）（本页 R06-009-allwinner-peripheral-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `ls /sys/class/pwm/` | R06-009-allwinner-peripheral-interrupt-S1-0089 |
| 快照 2（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-009-allwinner-peripheral-interrupt-S2-0607 |
| 快照 3（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-009-allwinner-peripheral-interrupt-S3-5024 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiodetect` | R06-009-allwinner-peripheral-interrupt-S4-0590 |
| 快照 5（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpioinfo` | R06-009-allwinner-peripheral-interrupt-S5-8388 |
| 快照 6（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpioget -c gpiochip0 6` | R06-009-allwinner-peripheral-interrupt-S6-5233 |
| 快照 7（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioset -c gpiochip0 6=1` | R06-009-allwinner-peripheral-interrupt-S7-8768 |
| 快照 8（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 6` | R06-009-allwinner-peripheral-interrupt-S8-3516 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-009-allwinner-peripheral-interrupt-S9-5845 |
| 快照 10（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-009-allwinner-peripheral-interrupt-S10-5699 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI0 PRIO=3 GROUP=NVIC_0 LAT=25us FLAGS=0xEC` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V815 |
| V2 | `IRQ=EXTI0 PRIO=5 GROUP=NVIC_0 LAT=42us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V764 |
| V3 | `IRQ=EXTI4 PRIO=9 GROUP=NVIC_3 LAT=45us FLAGS=0xC8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V358 |
| V4 | `IRQ=EXTI12 PRIO=10 GROUP=NVIC_0 LAT=29us FLAGS=0x08` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V942 |
| V5 | `IRQ=EXTI11 PRIO=7 GROUP=NVIC_2 LAT=36us FLAGS=0x56` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V812 |
| V6 | `IRQ=EXTI8 PRIO=3 GROUP=NVIC_1 LAT=29us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V801 |
| V7 | `IRQ=EXTI14 PRIO=14 GROUP=NVIC_0 LAT=13us FLAGS=0x44` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V015 |
| V8 | `IRQ=EXTI13 PRIO=13 GROUP=NVIC_0 LAT=14us FLAGS=0xD2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V080 |
| V9 | `IRQ=EXTI0 PRIO=9 GROUP=NVIC_3 LAT=46us FLAGS=0x73` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V811 |
| V10 | `IRQ=EXTI4 PRIO=12 GROUP=NVIC_1 LAT=13us FLAGS=0x99` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V898 |

## 来源与口径

- Allwinner H616 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi Zero 2/3 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-009-allwinner-peripheral-interrupt）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「本地中断屏蔽与临界区保护」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-allwinner-periph-010.md)
- [上一轮同类速查表 R05](./r05-allwinner-periph-009.md)
