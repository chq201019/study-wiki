---
title: "Linux pinmux/设备树/工具 工具链命令速查表：中断向量命名与启动文件（Device Tree Compiler（dtc 1.7.x） · R06-001）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：中断向量命名与启动文件；适用 Device Tree Compiler（dtc 1.7.x） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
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
sheet_type: "工具链命令"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Device Tree Compiler（dtc 1.7.x） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：中断向量命名与启动文件（Device Tree Compiler（dtc 1.7.x） · R06-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Device Tree Compiler（dtc 1.7.x））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-001 ｜ **本页**：R06-001-linux-tools-toolchain-interrupt

## 适用范围与版本

- 适用型号：Device Tree Compiler（dtc 1.7.x）（本页 R06-001-linux-tools-toolchain-interrupt）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-001-linux-tools-toolchain-interrupt）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-001-linux-tools-toolchain-interrupt）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-001-linux-tools-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断向量命名与启动文件（本页 R06-001-linux-tools-toolchain-interrupt）
- 能力口径：Linux pinmux/设备树/工具 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-001-linux-tools-toolchain-interrupt）
- 表型/平台组：工具链命令（linux-sbc / linux-tools）（本页 R06-001-linux-tools-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-001-linux-tools-toolchain-interrupt）
- 本页编号：R06-001-linux-tools-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断向量命名与启动文件**：Linux pinmux/设备树/工具（适用 Device Tree Compiler（dtc 1.7.x））运用 Linux 6.6 LTS，本页聚焦「中断向量命名与启动文件」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-001-linux-tools-toolchain-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-001-linux-tools-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon/gpionotify 或 libgpiod API `gpiod_line_event_wait`/`gpiod_line_request` 边沿设定）；内核驱动/设备树采用 `interrupt-parent` 与 `interrupts` 属性（gpio-keys 可带 `wakeup-source`）；中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤；epoll 监听 gpio fd；防止在 ISR 上下文做耗时操作（内核驱动用 threaded IRQ）； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本表焦点资源 `DT pinctrl 节点（引脚复用/上下拉/驱动）` 与 `设备树：interrupt-parent / interrupts 属性与触发类型` 用于「中断向量命名与启动文件」的最小复验；Linux pinmux/设备树/工具 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-001-linux-tools-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断向量命名与启动文件**：DT pinctrl 节点（引脚复用/上下拉/驱动）；/sys/kernel/debug/pinctrl；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-001-linux-tools-toolchain-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断向量命名与启动文件**：/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件查验（本篇 R06-001-linux-tools-toolchain-interrupt）。
5. **API/命令与工具链调用｜中断向量命名与启动文件**：libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify；gpio_keys（设备树输入子系统，wakeup-source）；代表性命令 `gpiodetect`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-001-linux-tools-toolchain-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 调试串口/USB（保留，不与目标 GPIO 冲突）、用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-001-linux-tools-toolchain-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-001-linux-tools-toolchain-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc …；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-001-linux-tools-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-001-linux-tools-toolchain-interrupt）。
9. **错误码与现场定位｜中断向量命名与启动文件**：中断风暴（按键抖动/电平触发未清或硬件毛刺）；设备树中断号/触发类型写错导致 probe 失败；gpiodetect: command not found（安装 libgpiod / gpiod 包）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 和 `gpioinfo` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-001-linux-tools-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 调试串口/USB（保留，不与目标 GPIO 冲突） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-001-linux-tools-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-001-linux-tools-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-001-linux-tools-toolchain-interrupt；依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-001-linux-tools-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（中断向量命名与启动文件） | `gpiodetect` | Linux 6.6 LTS | R06-001 焦点: DT pinctrl 节点（引脚复用/上下拉/驱动）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（中断向量命名与启动文件） | `gpioinfo` | Linux 6.6 LTS | R06-001 焦点: /sys/kernel/debug/pinctrl；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（中断向量命名与启动文件） | `gpioget -c gpiochip0 17` | Linux 6.6 LTS | R06-001 焦点: GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（中断向量命名与启动文件） | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS | R06-001 焦点: 调试串口/USB（保留，不与目标 GPIO 冲突）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（中断向量命名与启动文件） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS | R06-001 焦点: 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-001 · Linux pinmux/设备树/工具 · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 中断向量命名与启动文件 | 适用: Device Tree Compiler（dtc 1.7.x）
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R06-001 interrupt linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（Device Tree Compiler（dtc 1.7.x））的「中断向量命名与启动文件」时，把 调试串口/USB（保留，不与目标 GPIO 冲突） 作为入口、用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 作为交叉查验项，按对照表与代码片段做最小 RTOS/实时性联调（本表 R06-001-linux-tools-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-001 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-001-linux-tools-toolchain-interrupt）。

## 易错点与边界条件

- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本表 R06-001-linux-tools-toolchain-interrupt 观察项）。
- 设备树中断号/触发类型写错导致 probe 失败（本表 R06-001-linux-tools-toolchain-interrupt 观察项）。
- gpiodetect: command not found（安装 libgpiod / gpiod 包）（本表 R06-001-linux-tools-toolchain-interrupt 观察项）。
- 复现边界：R06-001 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本表 R06-001-linux-tools-toolchain-interrupt）。
- 版本边界：R06-001-linux-tools-toolchain-interrupt 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-001-linux-tools-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-001-linux-tools-toolchain-interrupt 迁移前先核对「中断向量命名与启动文件」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口/USB（保留，不与目标 GPIO 冲突） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-001）

- 任务 A（Device Tree Compiler（dtc 1.7.x））：围绕「中断向量命名与启动文件」在 调试串口/USB（保留，不与目标 GPIO 冲突） 上搭建最小测试，记录 `gpiodetect --version` 的输出，并复核 `设备树：interrupt-parent / interrupts 属性与触发类型` 的读回值（R06-001-linux-tools-toolchain-interrupt）。
- 任务 B：以 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 作交叉核对，对照 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 与 `GPIO line 名称（DT gpio-line-names）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-001 实测数据与日志（R06-001-linux-tools-toolchain-interrupt）。
- 任务 C：构造「IRQ 亲和未生效或中断集中在 CPU0 导致抖动」边界场景，按本表定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图（R06-001-linux-tools-toolchain-interrupt）。
- 验收记录：型号 Device Tree Compiler（dtc 1.7.x）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：中断优先级与响应（交叉五类）｜R06-001｜本篇 R06-001-linux-tools-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-001 复核命令单 | Linux pinmux/设备树/工具 | Device Tree Compiler（dtc 1.7.x）
# 主题: 中断向量命名与启动文件 | 域: 中断优先级与响应 | 焦点: 调试串口/USB（保留，不与目标 GPIO 冲突）
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R06-001 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | /sys/kernel/debug/pinctrl；调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / DT pinctrl 节点（引脚复用/上下拉/驱动） 的复用、电平、调试口与时钟约束 | R06-001-P116 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 19 ms；超时示例 2601 ms | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；示例位域 0x4D，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-001-R473 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2601 ms；栈/队列深度示例 11 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-001-T105 |
| 保护/恢复与错误项 | 错误示例：设备树中断号/触发类型写错导致 probe 失败；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-001-E676 |
| 复核命令与证据 | `cat /proc/interrupts / head -30` | Device Tree Compiler（dtc 1.7.x）；保留日志/波形/寄存器读回与版本 | R06-001-C516 |

- 本页核对顺序：/sys/kernel/debug/pinctrl → libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll → 设备树中断号/触发类型写错导致 probe 失败 → `cat /proc/interrupts / head -30`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-001-linux-tools-toolchain-interrupt）。
- 本页唯一编号：R06-001-linux-tools-toolchain-interrupt-0083；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 DT pinctrl 节点（引脚复用/上下拉/驱动）（本页 R06-001-linux-tools-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO 边沿事件（rising/falling/both） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiodetect --version` | R06-001-linux-tools-toolchain-interrupt-S1-1082 |
| 快照 2（中断优先级与响应） | DT pinctrl 节点（引脚复用/上下拉/驱动） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiodetect` | R06-001-linux-tools-toolchain-interrupt-S2-4971 |
| 快照 3（中断优先级与响应） | /sys/kernel/debug/pinctrl | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpioinfo` | R06-001-linux-tools-toolchain-interrupt-S3-8457 |
| 快照 4（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioget -c gpiochip0 17` | R06-001-linux-tools-toolchain-interrupt-S4-3007 |
| 快照 5（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `gpioset -c gpiochip0 17=1` | R06-001-linux-tools-toolchain-interrupt-S5-6161 |
| 快照 6（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-001-linux-tools-toolchain-interrupt-S6-3884 |
| 快照 7（中断优先级与响应） | GPIO line 名称（DT gpio-line-names） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpiomon -c gpiochip0 17` | R06-001-linux-tools-toolchain-interrupt-S7-7061 |
| 快照 8（中断优先级与响应） | GPIO 输出/输入/上下拉（libgpiod settings） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpionotify -c gpiochip0 17` | R06-001-linux-tools-toolchain-interrupt-S8-6772 |
| 快照 9（中断优先级与响应） | GPIO 边沿事件（rising/falling/both） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `cat /proc/interrupts / head -30` | R06-001-linux-tools-toolchain-interrupt-S9-5968 |
| 快照 10（中断优先级与响应） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-001-linux-tools-toolchain-interrupt-S10-1067 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI6 PRIO=2 GROUP=NVIC_3 LAT=14us FLAGS=0xB5` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V549 |
| V2 | `IRQ=EXTI11 PRIO=8 GROUP=NVIC_3 LAT=28us FLAGS=0x20` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V667 |
| V3 | `IRQ=EXTI7 PRIO=12 GROUP=NVIC_1 LAT=39us FLAGS=0xCF` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V770 |
| V4 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_2 LAT=28us FLAGS=0xF6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V017 |
| V5 | `IRQ=EXTI9 PRIO=5 GROUP=NVIC_3 LAT=13us FLAGS=0x5C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V596 |
| V6 | `IRQ=EXTI2 PRIO=6 GROUP=NVIC_2 LAT=1us FLAGS=0x4D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V879 |
| V7 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_2 LAT=35us FLAGS=0x29` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V854 |
| V8 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_2 LAT=37us FLAGS=0x01` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V925 |
| V9 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_0 LAT=43us FLAGS=0xF2` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V072 |
| V10 | `IRQ=EXTI2 PRIO=7 GROUP=NVIC_2 LAT=31us FLAGS=0x8E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-001-V868 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-001-linux-tools-toolchain-interrupt）：适用 Device Tree Compiler（dtc 1.7.x），主题「中断向量命名与启动文件」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-002（同系列同表型）](./r06-linux-tools-toolchain-002.md)
- [上一轮同类速查表 R05](./r05-linux-tools-toolchain-001.md)
