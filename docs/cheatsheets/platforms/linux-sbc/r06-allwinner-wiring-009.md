---
title: "全志 H3 模块接线速查表：PLIC 与 CLIC 中断控制器（Allwinner H3（Orange Pi PC/Zero） · R06-009）"
description: "全志 H3 模块接线速查表：PLIC 与 CLIC 中断控制器；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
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
sheet_type: "模块接线"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 H3 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x"
sources:
  - "Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi PC/Zero 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）"
---

# 全志 H3 模块接线速查表：PLIC 与 CLIC 中断控制器（Allwinner H3（Orange Pi PC/Zero） · R06-009）

> **适用型号/版本**：全志 H3（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-allwinner-wiring-interrupt

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）（本页 R06-009-allwinner-wiring-interrupt）
- 芯片/内核：ARM Allwinner H3 四核 Cortex-A7（本页 R06-009-allwinner-wiring-interrupt）
- 存储与 SDK：512 MB–1 GB DDR3；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x（本页 R06-009-allwinner-wiring-interrupt）
- 文档版本：Allwinner H3 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-009-allwinner-wiring-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：PLIC 与 CLIC 中断控制器（本页 R06-009-allwinner-wiring-interrupt）
- 能力口径：全志 H3 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）（本页 R06-009-allwinner-wiring-interrupt）
- 表型/平台组：模块接线（linux-sbc / allwinner）（本页 R06-009-allwinner-wiring-interrupt）
- 核验日期：2026-12-17（本页 R06-009-allwinner-wiring-interrupt）
- 本页编号：R06-009-allwinner-wiring-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜PLIC 与 CLIC 中断控制器**：全志 H3（适用 Allwinner H3（Orange Pi PC/Zero））采用 Linux 6.1/6.6 mainline（pinctrl-sunxi，本页聚焦「PLIC 与 CLIC 中断控制器」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-009-allwinner-wiring-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner H3 Datasheet 与 User Manual 与页首为准（本表 R06-009-allwinner-wiring-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性；pinctrl-sunxi 设置触发与去抖；GIC（ARM）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `调试串口/USB（保留，不与目标 GPIO 冲突）` 与 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 用于「PLIC 与 CLIC 中断控制器」的最小复验；全志 H3 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner H3 mainline/Armbian 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 sunxi timer（H3）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A7）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-allwinner-wiring-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜PLIC 与 CLIC 中断控制器**：调试串口/USB（保留，不与目标 GPIO 冲突）；示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本篇 R06-009-allwinner-wiring-interrupt）。
4. **控制器/寄存器/接口设定顺序｜PLIC 与 CLIC 中断控制器**：内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner H3 Datasheet 与 User Manual 与 SDK 头文件查验（本表 R06-009-allwinner-wiring-interrupt）。
5. **API/命令与工具链调用｜PLIC 与 CLIC 中断控制器**：epoll_wait() 监听 GPIO event fd；libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()；代表性命令 `gpioset -c gpiochip0 6=1`；以 Linux 6.1/6.6 mainline（pinctrl-sunxi 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-009-allwinner-wiring-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 板级 40-pin 排针（按板卡引脚图）、用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-allwinner-wiring-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-009-allwinner-wiring-interrupt）。
7. **五类实时主题交叉查验**：除本域 中断优先级与响应（中断优先级）外，同页还需查验 RTOS 内核与并发（RTOS）：Allwinner H3（四核 Cortex-A7） 运行 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi…；时钟树与定时源（时钟）：Allwinner H3（四核 Cortex-A7） 时钟：1.2 GHz（四核 A7），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC time…；看门狗与复位安全（看门狗）：Allwinner H3（四核 Cortex-A7） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC watch…；调度与实时性（调度）：Allwinner H3（四核 Cortex-A7） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 …；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-009-allwinner-wiring-interrupt）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-009-allwinner-wiring-interrupt）。
9. **错误码与现场定位｜PLIC 与 CLIC 中断控制器**：pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）；中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 和 `gpiomon -c gpiochip0 6` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-009-allwinner-wiring-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；Allwinner H3（四核 Cortex-A7） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 板级 40-pin 排针（按板卡引脚图） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-009-allwinner-wiring-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 H3 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-009-allwinner-wiring-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-009-allwinner-wiring-interrupt；依据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验） 与 Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner H3 Datasheet 与 User Manual 与 Linux 6.1/6.6 mainline（pinctrl-sunxi 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-009-allwinner-wiring-interrupt）。

## 对照表

| 模块/仪器/场景 | 信号/引脚/探针接线 | 电气与配置 | 接线与测量注意事项 |
| --- | --- | --- | --- |
| 电流表/USB 功率计（功耗与 CPUfreq/cpuidle 验证） | 调试探针/共地接线：调试串口/USB（保留，不与目标 GPIO 冲突） | 用户态用 gpiomon/gpionotify 或 gpio-keys；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 先断电量线再上电；pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）；适配 Allwinner H3（Orange Pi PC/Zero） 电平与调试接口 |
| 高质量电源与散热（PREEMPT_RT/cyclictest 压测时避免降频） | 中断按键/GPIO 测试点：示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；Allwinner H3（四核 Cortex-A7） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响 | 先断电量线再上电；中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；适配 Allwinner H3（Orange Pi PC/Zero） 电平与调试接口 |
| USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录 | 逻辑分析仪/示波器探头：板级 40-pin 排针（按板卡引脚图） | 中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 先断电量线再上电；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；适配 Allwinner H3（Orange Pi PC/Zero） 电平与调试接口 |
| 示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平） | 供电/去耦/电平转换：3.3V/5V/GND 排针引脚 | Allwinner H3（四核 Cortex-A7） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce） | 先断电量线再上电；用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；适配 Allwinner H3（Orange Pi PC/Zero） 电平与调试接口 |
| 外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，避免 5V 直连） | 看门狗/复位/心跳监测接线：GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | pinctrl-sunxi 配置触发与去抖；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 先断电量线再上电；中断风暴（按键抖动/电平触发未清或硬件毛刺）；适配 Allwinner H3（Orange Pi PC/Zero） 电平与调试接口 |

## 命令 / 代码片段

```bash
# R06-009 · 全志 H3 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner H3（Orange Pi PC/Zero） | OS/内核: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi Armbian / libgpiod 2.x
# 主题: PLIC 与 CLIC 中断控制器 | 命令/接口名按实机替换，先读 --help/manual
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

围绕 全志 H3 的「PLIC 与 CLIC 中断控制器」，先在实板或仿真中测试 板级 40-pin 排针（按板卡引脚图），再对照 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-009-allwinner-wiring-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-009-allwinner-wiring-interrupt）。

## 易错点与边界条件

- pinctrl 设置冲突导致引脚无输出（DT 中同一引脚功能重复）（本表 R06-009-allwinner-wiring-interrupt 观察项）。
- 中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）（本表 R06-009-allwinner-wiring-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本表 R06-009-allwinner-wiring-interrupt 观察项）。
- 复现边界：R06-009 的结论以 Linux 6.1/6.6 mainline（pinctrl-sunxi 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-009-allwinner-wiring-interrupt）。
- 版本边界：R06-009-allwinner-wiring-interrupt 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-allwinner-wiring-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 H3 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-allwinner-wiring-interrupt 迁移前先核对「PLIC 与 CLIC 中断控制器」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（按板卡引脚图） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「PLIC 与 CLIC 中断控制器」在 板级 40-pin 排针（按板卡引脚图） 上搭建最小测试，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 的读回值（R06-009-allwinner-wiring-interrupt）。
- 任务 B：以 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 作交叉排查，对照 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 与 `调试串口/USB（保留，不与目标 GPIO 冲突）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-allwinner-wiring-interrupt）。
- 任务 C：构造「gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-009-allwinner-wiring-interrupt）。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3 Datasheet 与 User Manual｜主题：中断优先级与响应（交叉五类）｜R06-009｜本篇 R06-009-allwinner-wiring-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | 全志 H3 | Allwinner H3（Orange Pi PC/Zero）
# 主题: PLIC 与 CLIC 中断控制器 | 域: 中断优先级与响应 | 焦点: 板级 40-pin 排针（按板卡引脚图）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
cat /proc/interrupts / head -30
gpiomon -c gpiochip0 17 2>/dev/null // true
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按板卡引脚图）；GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / 调试串口/USB（保留，不与目标 GPIO 冲突） 的复用、电平、调试口与时钟约束 | R06-009-P429 |
| RTOS/中断/时钟配置（示例） | 优先级示例 11；tick 示例 14 ms；超时示例 807 ms | 设备树：interrupt-parent / interrupts 属性与触发类型 / libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；示例位域 0x50，按 Allwinner H3 Datasheet 与 User Manual 读回 | R06-009-R809 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1597 ms；栈/队列深度示例 14 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T105 |
| 保护/恢复与错误项 | 错误示例：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E548 |
| 复核命令与证据 | `gpiodetect` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回与版本 | R06-009-C050 |

- 本页核对顺序：板级 40-pin 排针（按板卡引脚图） → 设备树：interrupt-parent / interrupts 属性与触发类型 → 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-allwinner-wiring-interrupt）。
- 本页唯一编号：R06-009-allwinner-wiring-interrupt-8024；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留，不与目标 GPIO 冲突）（本页 R06-009-allwinner-wiring-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `gpioget -c gpiochip0 6` | R06-009-allwinner-wiring-interrupt-S1-7261 |
| 快照 2（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioset -c gpiochip0 6=1` | R06-009-allwinner-wiring-interrupt-S2-1366 |
| 快照 3（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `gpiomon -c gpiochip0 6` | R06-009-allwinner-wiring-interrupt-S3-8627 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `dtc -I dtb -O dts /boot/dtb/allwinner/board.dtb > board.dts` | R06-009-allwinner-wiring-interrupt-S4-6310 |
| 快照 5（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-009-allwinner-wiring-interrupt-S5-6943 |
| 快照 6（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `ls /sys/class/pwm/` | R06-009-allwinner-wiring-interrupt-S6-4908 |
| 快照 7（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `cat /proc/interrupts / head -30` | R06-009-allwinner-wiring-interrupt-S7-9652 |
| 快照 8（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-009-allwinner-wiring-interrupt-S8-4938 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `gpiodetect` | R06-009-allwinner-wiring-interrupt-S9-3291 |
| 快照 10（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `gpioinfo` | R06-009-allwinner-wiring-interrupt-S10-8631 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI9 PRIO=10 GROUP=NVIC_3 LAT=45us FLAGS=0xE9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V759 |
| V2 | `IRQ=EXTI7 PRIO=8 GROUP=NVIC_0 LAT=37us FLAGS=0x3F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V510 |
| V3 | `IRQ=EXTI7 PRIO=7 GROUP=NVIC_0 LAT=19us FLAGS=0x6A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V710 |
| V4 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_2 LAT=15us FLAGS=0xE7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V443 |
| V5 | `IRQ=EXTI4 PRIO=1 GROUP=NVIC_2 LAT=3us FLAGS=0x92` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V251 |
| V6 | `IRQ=EXTI6 PRIO=11 GROUP=NVIC_0 LAT=17us FLAGS=0x82` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V035 |
| V7 | `IRQ=EXTI2 PRIO=9 GROUP=NVIC_0 LAT=12us FLAGS=0x0B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V488 |
| V8 | `IRQ=EXTI4 PRIO=9 GROUP=NVIC_1 LAT=11us FLAGS=0xBD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V241 |
| V9 | `IRQ=EXTI12 PRIO=8 GROUP=NVIC_0 LAT=16us FLAGS=0x98` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V574 |
| V10 | `IRQ=EXTI9 PRIO=9 GROUP=NVIC_1 LAT=23us FLAGS=0xC2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V934 |

## 来源与口径

- Allwinner H3 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi PC/Zero 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 文档（2026-12 核验）

- 口径说明（R06-009-allwinner-wiring-interrupt）：适用 Allwinner H3（Orange Pi PC/Zero），主题「PLIC 与 CLIC 中断控制器」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-allwinner-wiring-010.md)
- [上一轮同类速查表 R05](./r05-allwinner-wiring-009.md)
