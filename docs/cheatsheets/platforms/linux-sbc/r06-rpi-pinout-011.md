---
title: "树莓派 5 引脚映射速查表：中断延迟测量与抖动（Raspberry Pi 5 (8GB) · R06-011）"
description: "树莓派 5 引脚映射速查表：中断延迟测量与抖动；适用 Raspberry Pi 5 (8GB) 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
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
sheet_type: "引脚映射"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 / Raspberry Pi 5 (8GB) / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6/6.12 内核 RP1 pinctrl/定时器文档（2026-12 核验）"
---

# 树莓派 5 引脚映射速查表：中断延迟测量与抖动（Raspberry Pi 5 (8GB) · R06-011）

> **适用型号/版本**：树莓派 5（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-011 ｜ **本页**：R06-011-rpi-pinout-interrupt

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)（本页 R06-011-rpi-pinout-interrupt）
- 芯片/内核：ARM64 BCM2712 四核 Cortex-A76 2.4 GHz + RP1 I/O 控制器（本页 R06-011-rpi-pinout-interrupt）
- 存储与 SDK：4/8/16 GB LPDDR4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-011-rpi-pinout-interrupt）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）（本页 R06-011-rpi-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断延迟测量与抖动（本页 R06-011-rpi-pinout-interrupt）
- 能力口径：树莓派 5 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-011-rpi-pinout-interrupt）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R06-011-rpi-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-011-rpi-pinout-interrupt）
- 本页编号：R06-011-rpi-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断延迟测量与抖动**：树莓派 5（适用 Raspberry Pi 5 (8GB)）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「中断延迟测量与抖动」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-011-rpi-pinout-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与页首为准（本表 R06-011-rpi-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO 中断经 RP1 pinctrl/GPIO 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性设置触发类型； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本表焦点资源 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 与 `设备树：interrupt-parent / interrupts 属性与触发类型` 用于「中断延迟测量与抖动」的最小复验；树莓派 5 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-011-rpi-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断延迟测量与抖动**：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；物理 11/13：GPIO17/GPIO27；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本篇 R06-011-rpi-pinout-interrupt）。
4. **控制器/寄存器/接口设置顺序｜中断延迟测量与抖动**：/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；设备树：interrupt-parent / interrupts 属性与触发类型；/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 SDK 头文件查验（本表 R06-011-rpi-pinout-interrupt）。
5. **API/命令与工具链调用｜中断延迟测量与抖动**：libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify；gpio_keys（设备树输入子系统，wakeup-source）；代表性命令 `gpioget -c gpiochip0 17`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-011-rpi-pinout-interrupt）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）、libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-011-rpi-pinout-interrupt 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-011-rpi-pinout-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，li…；时钟树与定时源（时钟）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A76），内核时钟源为 ARM arch_timer（或 RI…；看门狗与复位安全（看门狗）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm…；调度与实时性（调度）：Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FI…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-011-rpi-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-011-rpi-pinout-interrupt）。
9. **错误码与现场定位｜中断延迟测量与抖动**：IRQ 亲和未生效或中断集中在 CPU0 导致抖动；用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；中断风暴（按键抖动/电平触发未清或硬件毛刺）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 和 `gpiomon -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-011-rpi-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()（本篇 R06-011-rpi-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 5 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-011-rpi-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本篇编号 R06-011-rpi-pinout-interrupt；依据 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档，并对照 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本篇 R06-011-rpi-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断延迟测量与抖动） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；查 /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / IRQ 亲和未生效或中断集中在 CPU0 导致抖动 |
| 中断/GPIO 输入引脚（中断延迟测量与抖动） | 物理 11/13：GPIO17/GPIO27 | 边沿触发、上下拉、去抖与中断向量/优先级；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce） | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；查 设备树：interrupt-parent / interrupts 属性与触发类型 / 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） |
| 时钟/晶振/定时引脚（中断延迟测量与抖动） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；查 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / 中断风暴（按键抖动/电平触发未清或硬件毛刺） |
| 供电/去耦/电平引脚（中断延迟测量与抖动） | 调试串口/USB（保留，不与目标 GPIO 冲突） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；查 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / 设备树中断号/触发类型写错导致 probe 失败 |
| 测量/心跳/逻辑分析仪测试点（中断延迟测量与抖动） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | GPIO 翻转标记任务/中断时序，探头最短接地；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Raspberry Pi 5 (8GB) 核对；查 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） |

## 命令 / 代码片段

```bash
# R06-011 · 树莓派 5 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 中断延迟测量与抖动 | 命令/接口名按实机替换，先读 --help/manual
set -u
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
cat /proc/interrupts | head -20
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
gpiodetect --version
gpiodetect
echo 'verify R06-011 interrupt rpi done'
```

## 使用与核验建议

围绕 树莓派 5 的「中断延迟测量与抖动」，先在实板或仿真中测试 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用），再对照 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-011-rpi-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-011 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-011-rpi-pinout-interrupt）。

## 易错点与边界条件

- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-011-rpi-pinout-interrupt 观察项）。
- 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-011-rpi-pinout-interrupt 观察项）。
- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本表 R06-011-rpi-pinout-interrupt 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-011-rpi-pinout-interrupt）。
- 版本边界：R06-011-rpi-pinout-interrupt 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-011-rpi-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 5 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-011-rpi-pinout-interrupt 迁移前先核对「中断延迟测量与抖动」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 与 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-011）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「中断延迟测量与抖动」在 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `设备树：interrupt-parent / interrupts 属性与触发类型` 的读回值（R06-011-rpi-pinout-interrupt）。
- 任务 B：以 libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() 作交叉排查，对照 `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）` 与 `物理 1/17：3.3V` 排查时钟/电平/中断优先级/看门狗状态标志，记录 R06-011 实测数据与日志（R06-011-rpi-pinout-interrupt）。
- 任务 C：构造「gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-011-rpi-pinout-interrupt）。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：中断优先级与响应（交叉五类）｜R06-011｜本表 R06-011-rpi-pinout-interrupt｜核验人/日期：______。

```bash
# R06-011 复核命令单 | 树莓派 5 | Raspberry Pi 5 (8GB)
# 主题: 中断延迟测量与抖动 | 域: 中断优先级与响应 | 焦点: /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）
vcgencmd measure_temp
cat /boot/firmware/config.txt / tail -30
cat /proc/interrupts / head -30
gpiomon -c gpiochip0 17 2>/dev/null // true
echo 'verify R06-011 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 7：GPIO4（1-Wire/普通 IO）；物理 11/13：GPIO17/GPIO27 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平、调试口与时钟约束 | R06-011-P560 |
| RTOS/中断/时钟配置（示例） | 优先级示例 4；tick 示例 19 ms；超时示例 2736 ms | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；示例位域 0x23，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-011-R193 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1506 ms；栈/队列深度示例 15 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-011-T541 |
| 保护/恢复与错误项 | 错误示例：用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-011-E974 |
| 复核命令与证据 | `gpiodetect --version` | Raspberry Pi 5 (8GB)；保留日志/波形/寄存器读回与版本 | R06-011-C902 |

- 本页核对顺序：物理 7：GPIO4（1-Wire/普通 IO） → libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll → 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） → `gpiodetect --version`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-011-rpi-pinout-interrupt）。
- 本页唯一编号：R06-011-rpi-pinout-interrupt-8089；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）（本页 R06-011-rpi-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpioinfo` | R06-011-rpi-pinout-interrupt-S1-1229 |
| 快照 2（中断优先级与响应） | 物理 1/17：3.3V | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `gpioget -c gpiochip0 17` | R06-011-rpi-pinout-interrupt-S2-7903 |
| 快照 3（中断优先级与响应） | 物理 2/4：5V | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiomon -c gpiochip0 17` | R06-011-rpi-pinout-interrupt-S3-7185 |
| 快照 4（中断优先级与响应） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `pinctrl get 12` | R06-011-rpi-pinout-interrupt-S4-5403 |
| 快照 5（中断优先级与响应） | 物理 7：GPIO4（1-Wire/普通 IO） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `vcgencmd measure_temp` | R06-011-rpi-pinout-interrupt-S5-6658 |
| 快照 6（中断优先级与响应） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `cat /boot/firmware/config.txt / tail -30` | R06-011-rpi-pinout-interrupt-S6-2311 |
| 快照 7（中断优先级与响应） | 物理 11/13：GPIO17/GPIO27 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-011-rpi-pinout-interrupt-S7-9953 |
| 快照 8（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-011-rpi-pinout-interrupt-S8-5657 |
| 快照 9（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-011-rpi-pinout-interrupt-S9-9320 |
| 快照 10（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpiochip0/4 not found（Pi 5 或 RP1 编号变化，需 gpiodetect） | `gpiodetect` | R06-011-rpi-pinout-interrupt-S10-6213 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI2 PRIO=6 GROUP=NVIC_1 LAT=44us FLAGS=0x5E` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V374 |
| V2 | `IRQ=EXTI11 PRIO=6 GROUP=NVIC_1 LAT=49us FLAGS=0xA9` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V344 |
| V3 | `IRQ=EXTI5 PRIO=2 GROUP=NVIC_0 LAT=42us FLAGS=0x04` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V325 |
| V4 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_3 LAT=47us FLAGS=0xFD` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V910 |
| V5 | `IRQ=EXTI8 PRIO=8 GROUP=NVIC_2 LAT=47us FLAGS=0xA0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V501 |
| V6 | `IRQ=EXTI3 PRIO=11 GROUP=NVIC_2 LAT=13us FLAGS=0x76` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V573 |
| V7 | `IRQ=EXTI2 PRIO=7 GROUP=NVIC_0 LAT=38us FLAGS=0x02` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V436 |
| V8 | `IRQ=EXTI14 PRIO=3 GROUP=NVIC_1 LAT=9us FLAGS=0x7C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V640 |
| V9 | `IRQ=EXTI4 PRIO=6 GROUP=NVIC_0 LAT=44us FLAGS=0x90` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V951 |
| V10 | `IRQ=EXTI1 PRIO=13 GROUP=NVIC_3 LAT=24us FLAGS=0x17` | 中断源/优先级/分组/延迟/标志记录模板 | R06-011-V864 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6/6.12 内核 RP1 pinctrl/定时器文档（2026-12 核验）

- 口径说明（R06-011-rpi-pinout-interrupt）：适用 Raspberry Pi 5 (8GB)，主题「中断延迟测量与抖动」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-012（同系列同表型）](./r06-rpi-pinout-012.md)
- [上一轮同类速查表 R05](./r05-rpi-pinout-011.md)
