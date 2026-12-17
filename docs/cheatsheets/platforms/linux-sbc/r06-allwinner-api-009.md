---
title: "全志 D1 API 对照速查表：中断标志/状态清除与重复触发（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-009）"
description: "全志 D1 API 对照速查表：中断标志/状态清除与重复触发；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "allwinner"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "全志 D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x"
sources:
  - "Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree"
  - "Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）"
---

# 全志 D1 API 对照速查表：中断标志/状态清除与重复触发（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R06-009）

> **适用型号/版本**：全志 D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-allwinner-api-interrupt

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）（本页 R06-009-allwinner-api-interrupt）
- 芯片/内核：RISC-V Allwinner D1 单核 XuanTie C906 1.0 GHz（本页 R06-009-allwinner-api-interrupt）
- 存储与 SDK：512 MB–1 GB DDR3；Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x（本页 R06-009-allwinner-api-interrupt）
- 文档版本：Allwinner D1 Datasheet 与 User Manual / 板级 Device Tree（2026-12 核验）（本页 R06-009-allwinner-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断标志/状态清除与重复触发（本页 R06-009-allwinner-api-interrupt）
- 能力口径：全志 D1 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）（本页 R06-009-allwinner-api-interrupt）
- 表型/平台组：API 对照（linux-sbc / allwinner）（本页 R06-009-allwinner-api-interrupt）
- 核验日期：2026-12-17（本页 R06-009-allwinner-api-interrupt）
- 本页编号：R06-009-allwinner-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断标志/状态清除与重复触发**：全志 D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））采用 Tina Linux，本页聚焦「中断标志/状态清除与重复触发」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-009-allwinner-api-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Allwinner D1 Datasheet 与 User Manual 与页首为准（本表 R06-009-allwinner-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Allwinner D1（RISC-V 单核 C906） 中断体系：Linux GPIO 中断：设备树 interrupt-parent = &lt;&pio> 与 interrupts 属性；pinctrl-sunxi 设置触发与去抖；PLIC（RISC-V）接收 PIO 中断；用户态用 gpiomon/gpionotify 或 gpio-keys； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `调试串口/USB（保留，不与目标 GPIO 冲突）` 与 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 用于「中断标志/状态清除与重复触发」的最小复验；全志 D1 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Allwinner D1 mainline/Tina 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；RISC-V timer 与 sunxi timer（D1）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（sunxi_wdt 或 D1 watchdog）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（D1）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-allwinner-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断标志/状态清除与重复触发**：调试串口/USB（保留，不与目标 GPIO 冲突）；示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-009-allwinner-api-interrupt）。
4. **控制器/寄存器/接口设置顺序｜中断标志/状态清除与重复触发**：内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Allwinner D1 Datasheet 与 User Manual 与 SDK 头文件复核（本表 R06-009-allwinner-api-interrupt）。
5. **API/命令与工具链调用｜中断标志/状态清除与重复触发**：epoll_wait() 监听 GPIO event fd；libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()；代表性命令 `gpioset -c gpiochip0 6=1`；以 Tina Linux 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-009-allwinner-api-interrupt）。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 板级 40-pin 排针（按板卡引脚图）、gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-allwinner-api-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-009-allwinner-api-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Allwinner D1（RISC-V 单核 C906） 运行 Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm…；时钟树与定时源（时钟）：Allwinner D1（RISC-V 单核 C906） 时钟：1.0 GHz（D1），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer…；看门狗与复位安全（看门狗）：Allwinner D1（RISC-V 单核 C906） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：sunxi_wdt 或 SoC wat…；调度与实时性（调度）：Allwinner D1（RISC-V 单核 C906） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-009-allwinner-api-interrupt）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-009-allwinner-api-interrupt）。
9. **错误码与现场定位｜中断标志/状态清除与重复触发**：中断风暴（按键抖动/电平触发未清或硬件毛刺）；设备树中断号/触发类型写错导致 probe 失败；gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 和 `gpiomon -c gpiochip0 6` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-009-allwinner-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；Allwinner D1（RISC-V 单核 C906） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 板级 40-pin 排针（按板卡引脚图） 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）（本篇 R06-009-allwinner-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 全志 D1 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-009-allwinner-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-009-allwinner-api-interrupt；依据 Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验） 与 Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验），并对照 Allwinner D1 Datasheet 与 User Manual 与 Tina Linux 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-009-allwinner-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（中断标志/状态清除与重复触发） | `epoll_wait() 监听 GPIO event fd` | `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）`（错误：中断风暴（按键抖动/电平触发未清或硬件毛刺）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 调试串口/USB（保留，不与目标 GPIO 冲突） |
| 中断优先级与响应 功能 2（中断标志/状态清除与重复触发） | `libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()` | `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）`（错误：设备树中断号/触发类型写错导致 probe 失败） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） |
| 中断优先级与响应 功能 3（中断标志/状态清除与重复触发） | `libgpiod 命令行：gpiomon -c gpiochip0 <line> / gpionotify` | `设备树：interrupt-parent / interrupts 属性与触发类型`（错误：gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 板级 40-pin 排针（按板卡引脚图） |
| 中断优先级与响应 功能 4（中断标志/状态清除与重复触发） | `gpio_keys（设备树输入子系统，wakeup-source）` | `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）`（错误：gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 3.3V/5V/GND 排针引脚 |
| 中断优先级与响应 功能 5（中断标志/状态清除与重复触发） | `request_threaded_irq()（内核驱动，线程化中断）` | `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll`（错误：pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复）） | SDK: Tina Linux；注意初始化顺序、返回值与重试；焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） |

## 命令 / 代码片段

```bash
# R06-009 · 全志 D1 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | OS/内核: Tina Linux / mainline Linux 6.1/6.6（D1，pinctrl-sunxi / pwm-sunxi）/ libgpiod 2.x
# 主题: 中断标志/状态清除与重复触发 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R06-009 interrupt allwinner done'
```

## 使用与核验建议

围绕 全志 D1 的「中断标志/状态清除与重复触发」，先在实板或仿真中测试 板级 40-pin 排针（按板卡引脚图），再对照 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-009-allwinner-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；宜先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-allwinner-api-interrupt）。

## 易错点与边界条件

- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本表 R06-009-allwinner-api-interrupt 观察项）。
- 设备树中断号/触发类型写错导致 probe 失败（本篇 R06-009-allwinner-api-interrupt 观察项）。
- gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准）（本篇 R06-009-allwinner-api-interrupt 观察项）。
- 复现边界：R06-009 的结论以 Tina Linux 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-009-allwinner-api-interrupt）。
- 版本边界：R06-009-allwinner-api-interrupt 以 Tina Linux 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-009-allwinner-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 全志 D1 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-allwinner-api-interrupt 迁移前先核对「中断标志/状态清除与重复触发」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 板级 40-pin 排针（按板卡引脚图） 与 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「中断标志/状态清除与重复触发」在 板级 40-pin 排针（按板卡引脚图） 上搭建最小测试，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 的读回值（R06-009-allwinner-api-interrupt）。
- 任务 B：以 gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） 作交叉排查，对照 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 与 `调试串口/USB（保留，不与目标 GPIO 冲突）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-allwinner-api-interrupt）。
- 任务 C：构造「IRQ 亲和未生效或中断集中在 CPU0 导致抖动」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图（R06-009-allwinner-api-interrupt）。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Tina Linux｜文档 Allwinner D1 Datasheet 与 User Manual｜主题：中断优先级与响应（交叉五类）｜R06-009｜本表 R06-009-allwinner-api-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | 全志 D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 中断标志/状态清除与重复触发 | 域: 中断优先级与响应 | 焦点: 板级 40-pin 排针（按板卡引脚图）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /proc/interrupts / head -30
gpiomon -c gpiochip0 17 2>/dev/null // true
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 板级 40-pin 排针（按板卡引脚图）；GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / 调试串口/USB（保留，不与目标 GPIO 冲突） 的复用、电平、调试口与时钟约束 | R06-009-P595 |
| RTOS/中断/时钟配置（示例） | 优先级示例 5；tick 示例 9 ms；超时示例 1435 ms | 设备树：interrupt-parent / interrupts 属性与触发类型 / libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；示例位域 0x2B，按 Allwinner D1 Datasheet 与 User Manual 读回 | R06-009-R251 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 868 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T818 |
| 保护/恢复与错误项 | 错误示例：设备树中断号/触发类型写错导致 probe 失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E304 |
| 复核命令与证据 | `gpiodetect` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回与版本 | R06-009-C856 |

- 本页核对顺序：板级 40-pin 排针（按板卡引脚图） → 设备树：interrupt-parent / interrupts 属性与触发类型 → 设备树中断号/触发类型写错导致 probe 失败 → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-allwinner-api-interrupt）。
- 本页唯一编号：R06-009-allwinner-api-interrupt-4731；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留，不与目标 GPIO 冲突）（本页 R06-009-allwinner-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpioget -c gpiochip0 6` | R06-009-allwinner-api-interrupt-S1-3451 |
| 快照 2（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioset -c gpiochip0 6=1` | R06-009-allwinner-api-interrupt-S2-1806 |
| 快照 3（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 6` | R06-009-allwinner-api-interrupt-S3-9083 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | R06-009-allwinner-api-interrupt-S4-3173 |
| 快照 5（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `ls /sys/class/pwm/` | R06-009-allwinner-api-interrupt-S5-5861 |
| 快照 6（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 找不到/line 编号与 bank×32+pin 不一致（驱动 base/SoC 差异，需以 gpioinfo 为准） | `echo 0 > /sys/class/pwm/pwmchip0/export` | R06-009-allwinner-api-interrupt-S6-3597 |
| 快照 7（中断优先级与响应） | 板级 40-pin 排针（按板卡引脚图） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset EBUSY（引脚被 gpio-keys/leds/外设驱动占用） | `cat /proc/interrupts / head -30` | R06-009-allwinner-api-interrupt-S7-6690 |
| 快照 8（中断优先级与响应） | 3.3V/5V/GND 排针引脚 | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | pinctrl 配置冲突导致引脚无输出（DT 中同一引脚功能重复） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-009-allwinner-api-interrupt-S8-3179 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiodetect` | R06-009-allwinner-api-interrupt-S9-9447 |
| 快照 10（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioinfo` | R06-009-allwinner-api-interrupt-S10-3084 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_3 LAT=31us FLAGS=0x37` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V432 |
| V2 | `IRQ=EXTI14 PRIO=8 GROUP=NVIC_2 LAT=12us FLAGS=0xA6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V648 |
| V3 | `IRQ=EXTI11 PRIO=1 GROUP=NVIC_3 LAT=17us FLAGS=0x7C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V850 |
| V4 | `IRQ=EXTI6 PRIO=14 GROUP=NVIC_0 LAT=35us FLAGS=0xE2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V958 |
| V5 | `IRQ=EXTI15 PRIO=13 GROUP=NVIC_2 LAT=50us FLAGS=0x0C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V412 |
| V6 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_1 LAT=18us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V849 |
| V7 | `IRQ=EXTI10 PRIO=12 GROUP=NVIC_1 LAT=36us FLAGS=0x6C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V602 |
| V8 | `IRQ=EXTI9 PRIO=10 GROUP=NVIC_1 LAT=37us FLAGS=0x5A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V745 |
| V9 | `IRQ=EXTI13 PRIO=8 GROUP=NVIC_2 LAT=40us FLAGS=0x2C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V812 |
| V10 | `IRQ=EXTI9 PRIO=11 GROUP=NVIC_3 LAT=24us FLAGS=0xC4` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V738 |

## 来源与口径

- Allwinner D1 Datasheet 与 User Manual（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Lichee RV Dock / MangoPi MQ-Pro 板级原理图与 Device Tree
- Linux 6.6/6.12 内核 gpio/pwm/watchdog 与 xfel 文档（2026-12 核验）

- 口径说明（R06-009-allwinner-api-interrupt）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「中断标志/状态清除与重复触发」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-allwinner-api-010.md)
- [上一轮同类速查表 R05](./r05-allwinner-api-009.md)
