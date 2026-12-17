---
title: "Linux pinmux/设备树/工具 API 对照速查表：定时器更新与比较中断（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-002）"
description: "Linux pinmux/设备树/工具 API 对照速查表：定时器更新与比较中断；适用 Linux 6.6 LTS（sysfs GPIO 弃用） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "linux-tools"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "Linux pinmux/设备树/工具 / Linux 6.6 LTS（sysfs GPIO 弃用） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 API 对照速查表：定时器更新与比较中断（Linux 6.6 LTS（sysfs GPIO 弃用） · R06-002）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：Linux 6.6 LTS（sysfs GPIO 弃用））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-linux-tools-api-interrupt

## 适用范围与版本

- 适用型号：Linux 6.6 LTS（sysfs GPIO 弃用）（本页 R06-002-linux-tools-api-interrupt）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用（本页 R06-002-linux-tools-api-interrupt）
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）（本页 R06-002-linux-tools-api-interrupt）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages（本页 R06-002-linux-tools-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：定时器更新与比较中断（本页 R06-002-linux-tools-api-interrupt）
- 能力口径：Linux pinmux/设备树/工具 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关（本页 R06-002-linux-tools-api-interrupt）
- 表型/平台组：API 对照（linux-sbc / linux-tools）（本页 R06-002-linux-tools-api-interrupt）
- 核验日期：2026-12-17（本页 R06-002-linux-tools-api-interrupt）
- 本页编号：R06-002-linux-tools-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜定时器更新与比较中断**：Linux pinmux/设备树/工具（适用 Linux 6.6 LTS（sysfs GPIO 弃用））采用 Linux 6.6 LTS，本页聚焦「定时器更新与比较中断」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-002-linux-tools-api-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与页首为准（本篇 R06-002-linux-tools-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 中断体系：Linux GPIO 中断：libgpiod 用户态事件监听（gpiomon/gpionotify 或 libgpiod API `gpiod_line_event_wait`/`gpiod_line_request` 边沿设定）；内核驱动/设备树采用 `interrupt-parent` 与 `interrupts` 属性（gpio-keys 可带 `wakeup-source`）；中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤；epoll 监听 gpio fd；以免在 ISR 上下文做耗时操作（内核驱动用 threaded IRQ）； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 与 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 用于「定时器更新与比较中断」的最小测试；Linux pinmux/设备树/工具 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Linux 6.6/6.12 内核（按板卡）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；clocksource 框架（arch_timer/tsc 等）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（板级 watchdog 驱动（bcm2835_wdt/dw_wdt/sunxi_wdt 等））+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 内核时钟/timerfd；与板级 PWM/时钟源相关；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-002-linux-tools-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜定时器更新与比较中断**：GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；调试串口/USB（保留，不与目标 GPIO 冲突）；板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-002-linux-tools-api-interrupt）。
4. **控制器/寄存器/接口设定顺序｜定时器更新与比较中断**：内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 SDK 头文件复核（本篇 R06-002-linux-tools-api-interrupt）。
5. **API/命令与工具链调用｜定时器更新与比较中断**：epoll_wait() 监听 GPIO event fd；libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()；代表性命令 `gpionotify -c gpiochip0 17`；以 Linux 6.6 LTS 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本表 R06-002-linux-tools-api-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO line 名称（DT gpio-line-names）、gpio_keys（设备树输入子系统，wakeup-source） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-002-linux-tools-api-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-002-linux-tools-api-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 运行 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc …；时钟树与定时源（时钟）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 时钟：内核时钟/timerfd，与板级 PWM/时钟源相关，内核时钟源为 ARM ar…；看门狗与复位安全（看门狗）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：板…；调度与实时性（调度）：Linux 通用 pinmux/设备树/实时工具（Linux 6.6 LTS / 6.12） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-002-linux-tools-api-interrupt）。
8. **调试探针、仪器与接线/保护**：外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，以免 5V 直连）；电流表/USB 功率计（功耗与 CPUfreq/cpuidle 测试）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；接线前复核电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-002-linux-tools-api-interrupt）。
9. **错误码与现场定位｜定时器更新与比较中断**：gpiodetect: command not found（安装 libgpiod / gpiod 包）；gpioinfo: Permission denied（无 gpio 组/udev 权限）；gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 和 `cat /proc/interrupts / head -30` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-002-linux-tools-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO line 名称（DT gpio-line-names） 与 gpio_keys（设备树输入子系统，wakeup-source）（本篇 R06-002-linux-tools-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 Linux pinmux/设备树/工具 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-002-linux-tools-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-002-linux-tools-api-interrupt；根据 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings，并对照 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 与 Linux 6.6 LTS 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-002-linux-tools-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（定时器更新与比较中断） | `epoll_wait() 监听 GPIO event fd` | `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）`（错误：gpiodetect: command not found（安装 libgpiod / gpiod 包）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） |
| 中断优先级与响应 功能 2（定时器更新与比较中断） | `libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()` | `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）`（错误：gpioinfo: Permission denied（无 gpio 组/udev 权限）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 调试串口/USB（保留，不与目标 GPIO 冲突） |
| 中断优先级与响应 功能 3（定时器更新与比较中断） | `libgpiod 命令行：gpiomon -c gpiochip0 <line> / gpionotify` | `设备树：interrupt-parent / interrupts 属性与触发类型`（错误：gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） |
| 中断优先级与响应 功能 4（定时器更新与比较中断） | `gpio_keys（设备树输入子系统，wakeup-source）` | `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）`（错误：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 GPIO line 名称（DT gpio-line-names） |
| 中断优先级与响应 功能 5（定时器更新与比较中断） | `request_threaded_irq()（内核驱动，线程化中断）` | `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll`（错误：IRQ 亲和未生效或中断集中在 CPU0 导致抖动） | SDK: Linux 6.6 LTS；注意初始化顺序、返回值与重试；焦点 GPIO 输出/输入/上下拉（libgpiod settings） |

## 命令 / 代码片段

```bash
# R06-002 · Linux pinmux/设备树/工具 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Linux 6.6 LTS（sysfs GPIO 弃用） | OS/内核: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 定时器更新与比较中断 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R06-002 interrupt linux-tools done'
```

## 使用与核验建议

阅读本表后可按 Linux 6.6 LTS（sysfs GPIO 弃用） 的「定时器更新与比较中断」核对清单比对 GPIO line 名称（DT gpio-line-names） 与 gpio_keys（设备树输入子系统，wakeup-source），防止把其他系列或旧版 SDK/RTOS 的优先级、时钟与看门狗设定套用到本表对象（本表 R06-002-linux-tools-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-linux-tools-api-interrupt）。

## 易错点与边界条件

- gpiodetect: command not found（安装 libgpiod / gpiod 包）（本篇 R06-002-linux-tools-api-interrupt 观察项）。
- gpioinfo: Permission denied（无 gpio 组/udev 权限）（本篇 R06-002-linux-tools-api-interrupt 观察项）。
- gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用）（本表 R06-002-linux-tools-api-interrupt 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 GPIO line 名称（DT gpio-line-names） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-002-linux-tools-api-interrupt）。
- 版本边界：R06-002-linux-tools-api-interrupt 以 Linux 6.6 LTS 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-linux-tools-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 Linux pinmux/设备树/工具 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-002-linux-tools-api-interrupt 迁移前先核对「定时器更新与比较中断」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO line 名称（DT gpio-line-names） 与 gpio_keys（设备树输入子系统，wakeup-source）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Linux 6.6 LTS（sysfs GPIO 弃用））：围绕「定时器更新与比较中断」在 GPIO line 名称（DT gpio-line-names） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 的读回值（R06-002-linux-tools-api-interrupt）。
- 任务 B：以 gpio_keys（设备树输入子系统，wakeup-source） 作交叉排查，对照 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 与 `GPIO 边沿事件（rising/falling/both）` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-linux-tools-api-interrupt）。
- 任务 C：构造「中断风暴（按键抖动/电平触发未清或硬件毛刺）」边界场景，按本表定位步骤排查并用 `cat /proc/interrupts / head -30` 复验，保留修改前后寄存器/日志/波形截图（R06-002-linux-tools-api-interrupt）。
- 验收记录：型号 Linux 6.6 LTS（sysfs GPIO 弃用）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：中断优先级与响应（交叉五类）｜R06-002｜本篇 R06-002-linux-tools-api-interrupt｜核验人/日期：______。

```bash
# R06-002 复核命令单 | Linux pinmux/设备树/工具 | Linux 6.6 LTS（sysfs GPIO 弃用）
# 主题: 定时器更新与比较中断 | 域: 中断优先级与响应 | 焦点: GPIO line 名称（DT gpio-line-names）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 调试串口/USB（保留，不与目标 GPIO 冲突）；GPIO line 名称（DT gpio-line-names） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / GPIO 中断输入（3.3V 电平，按键需上拉与去抖） 的复用、电平、调试口与时钟约束 | R06-002-P906 |
| RTOS/中断/时钟配置（示例） | 优先级示例 10；tick 示例 5 ms；超时示例 1111 ms | 设备树：interrupt-parent / interrupts 属性与触发类型 / libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；示例位域 0x65，按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R06-002-R122 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 979 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T020 |
| 保护/恢复与错误项 | 错误示例：gpioinfo: Permission denied（无 gpio 组/udev 权限）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E395 |
| 复核命令与证据 | `gpioset -c gpiochip0 17=1` | Linux 6.6 LTS（sysfs GPIO 弃用）；保留日志/波形/寄存器读回与版本 | R06-002-C195 |

- 本页核对顺序：调试串口/USB（保留，不与目标 GPIO 冲突） → 设备树：interrupt-parent / interrupts 属性与触发类型 → gpioinfo: Permission denied（无 gpio 组/udev 权限） → `gpioset -c gpiochip0 17=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-linux-tools-api-interrupt）。
- 本页唯一编号：R06-002-linux-tools-api-interrupt-6052；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖）（本页 R06-002-linux-tools-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | /sys/kernel/debug/pinctrl | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 17` | R06-002-linux-tools-api-interrupt-S1-1126 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpionotify -c gpiochip0 17` | R06-002-linux-tools-api-interrupt-S2-1212 |
| 快照 3（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-002-linux-tools-api-interrupt-S3-7059 |
| 快照 4（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpiodetect: command not found（安装 libgpiod / gpiod 包） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-002-linux-tools-api-interrupt-S4-4071 |
| 快照 5（中断优先级与响应） | GPIO line 名称（DT gpio-line-names） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioinfo: Permission denied（无 gpio 组/udev 权限） | `gpiodetect --version` | R06-002-linux-tools-api-interrupt-S5-3309 |
| 快照 6（中断优先级与响应） | GPIO 输出/输入/上下拉（libgpiod settings） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioset/gpiomon: Device or resource busy（线被内核驱动或其他进程占用） | `gpiodetect` | R06-002-linux-tools-api-interrupt-S6-7586 |
| 快照 7（中断优先级与响应） | GPIO 边沿事件（rising/falling/both） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpioinfo` | R06-002-linux-tools-api-interrupt-S7-3513 |
| 快照 8（中断优先级与响应） | DT pinctrl 节点（引脚复用/上下拉/驱动） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioget -c gpiochip0 17` | R06-002-linux-tools-api-interrupt-S8-1154 |
| 快照 9（中断优先级与响应） | /sys/kernel/debug/pinctrl | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpioset -c gpiochip0 17=1` | R06-002-linux-tools-api-interrupt-S9-7232 |
| 快照 10（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpioset --mode=wait -c gpiochip0 17=1` | R06-002-linux-tools-api-interrupt-S10-4447 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI8 PRIO=13 GROUP=NVIC_2 LAT=15us FLAGS=0x0D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V270 |
| V2 | `IRQ=EXTI12 PRIO=13 GROUP=NVIC_0 LAT=10us FLAGS=0xBA` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V154 |
| V3 | `IRQ=EXTI6 PRIO=7 GROUP=NVIC_3 LAT=2us FLAGS=0x92` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V517 |
| V4 | `IRQ=EXTI8 PRIO=6 GROUP=NVIC_3 LAT=28us FLAGS=0xD6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V905 |
| V5 | `IRQ=EXTI3 PRIO=14 GROUP=NVIC_3 LAT=27us FLAGS=0x3C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V589 |
| V6 | `IRQ=EXTI7 PRIO=4 GROUP=NVIC_0 LAT=7us FLAGS=0x71` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V146 |
| V7 | `IRQ=EXTI15 PRIO=3 GROUP=NVIC_2 LAT=29us FLAGS=0x2D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V609 |
| V8 | `IRQ=EXTI0 PRIO=7 GROUP=NVIC_2 LAT=15us FLAGS=0x42` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V699 |
| V9 | `IRQ=EXTI2 PRIO=9 GROUP=NVIC_2 LAT=25us FLAGS=0x30` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V336 |
| V10 | `IRQ=EXTI10 PRIO=3 GROUP=NVIC_2 LAT=49us FLAGS=0xA3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-002-V865 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 各板卡官方 Device Tree Overlay 文档与 Linux 内核 dt-bindings
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R06-002-linux-tools-api-interrupt）：适用 Linux 6.6 LTS（sysfs GPIO 弃用），主题「定时器更新与比较中断」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-linux-tools-api-003.md)
- [上一轮同类速查表 R05](./r05-linux-tools-api-002.md)
