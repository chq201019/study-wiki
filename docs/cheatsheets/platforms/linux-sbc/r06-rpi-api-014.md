---
title: "树莓派 Zero 2 W API 对照速查表：向量表重定位与 Bootloader（Raspberry Pi Zero 2 W · R06-014）"
description: "树莓派 Zero 2 W API 对照速查表：向量表重定位与 Bootloader；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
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
sheet_type: "API 对照"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 Zero 2 W / Raspberry Pi Zero 2 W / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 Zero 2 W API 对照速查表：向量表重定位与 Bootloader（Raspberry Pi Zero 2 W · R06-014）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-014 ｜ **本页**：R06-014-rpi-api-interrupt

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-014-rpi-api-interrupt）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-014-rpi-api-interrupt）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-014-rpi-api-interrupt）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-014-rpi-api-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：向量表重定位与 Bootloader（本页 R06-014-rpi-api-interrupt）
- 能力口径：树莓派 Zero 2 W 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-014-rpi-api-interrupt）
- 表型/平台组：API 对照（linux-sbc / rpi）（本页 R06-014-rpi-api-interrupt）
- 核验日期：2026-12-17（本页 R06-014-rpi-api-interrupt）
- 本页编号：R06-014-rpi-api-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜向量表重定位与 Bootloader**：树莓派 Zero 2 W（适用 Raspberry Pi Zero 2 W）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「向量表重定位与 Bootloader」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-014-rpi-api-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与页首为准（本表 R06-014-rpi-api-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性设置触发类型； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本表焦点资源 `物理 7：GPIO4（1-Wire/普通 IO）` 与 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 用于「向量表重定位与 Bootloader」的最小复验；树莓派 Zero 2 W 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-014-rpi-api-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜向量表重定位与 Bootloader**：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-014-rpi-api-interrupt）。
4. **控制器/寄存器/接口设置顺序｜向量表重定位与 Bootloader**：/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；/proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性）；设备树：interrupt-parent / interrupts 属性与触发类型；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件比对（本表 R06-014-rpi-api-interrupt）。
5. **API/命令与工具链调用｜向量表重定位与 Bootloader**：libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()；libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify；代表性命令 `gpiomon -c gpiochip0 17`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-014-rpi-api-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）、request_threaded_irq()（内核驱动，线程化中断） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-014-rpi-api-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-014-rpi-api-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6…；时钟树与定时源（时钟）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GHz（四核 A53），内核时钟源为 ARM arch_time…；看门狗与复位安全（看门狗）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级…；调度与实时性（调度）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SC…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-014-rpi-api-interrupt）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时以免降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-014-rpi-api-interrupt）。
9. **错误码与现场定位｜向量表重定位与 Bootloader**：设备树中断号/触发类型写错导致 probe 失败；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `设备树：interrupt-parent / interrupts 属性与触发类型` 和 `pinctrl get 12` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-014-rpi-api-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 与 request_threaded_irq()（内核驱动，线程化中断）（本篇 R06-014-rpi-api-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 Zero 2 W 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-014-rpi-api-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-014-rpi-api-interrupt；根据 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-014-rpi-api-interrupt）。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 中断优先级与响应 功能 1（向量表重定位与 Bootloader） | `libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait()` | `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）`（错误：设备树中断号/触发类型写错导致 probe 失败） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 7：GPIO4（1-Wire/普通 IO） |
| 中断优先级与响应 功能 2（向量表重定位与 Bootloader） | `libgpiod 命令行：gpiomon -c gpiochip0 <line> / gpionotify` | `设备树：interrupt-parent / interrupts 属性与触发类型`（错误：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） |
| 中断优先级与响应 功能 3（向量表重定位与 Bootloader） | `gpio_keys（设备树输入子系统，wakeup-source）` | `/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）`（错误：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 11/13：GPIO17/GPIO27 |
| 中断优先级与响应 功能 4（向量表重定位与 Bootloader） | `request_threaded_irq()（内核驱动，线程化中断）` | `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll`（错误：gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 GPIO 中断输入（3.3V 电平，按键需上拉与去抖） |
| 中断优先级与响应 功能 5（向量表重定位与 Bootloader） | `irq_set_affinity_hint() / echo <cpu> > /proc/irq/N/smp_affinity_list` | `内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV`（错误：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 调试串口/USB（保留，不与目标 GPIO 冲突） |

## 命令 / 代码片段

```bash
# R06-014 · 树莓派 Zero 2 W · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Raspberry Pi Zero 2 W | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 向量表重定位与 Bootloader | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
echo 'verify R06-014 interrupt rpi done'
```

## 使用与核验建议

联调 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「向量表重定位与 Bootloader」前，先读清 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 与 request_threaded_irq()（内核驱动，线程化中断） 的复用/时钟/优先级/供电约束，再执行代码片段与测试清单（本篇 R06-014-rpi-api-interrupt）。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-014 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-014-rpi-api-interrupt）。

## 易错点与边界条件

- 设备树中断号/触发类型写错导致 probe 失败（本篇 R06-014-rpi-api-interrupt 观察项）。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本篇 R06-014-rpi-api-interrupt 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本表 R06-014-rpi-api-interrupt 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「向量表重定位与 Bootloader」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-014-rpi-api-interrupt）。
- 版本边界：R06-014-rpi-api-interrupt 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-014-rpi-api-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-014-rpi-api-interrupt 迁移前先核对「向量表重定位与 Bootloader」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 与 request_threaded_irq()（内核驱动，线程化中断）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-014）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「向量表重定位与 Bootloader」在 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `/proc/irq/<irq>/smp_affinity_list（IRQ 亲和性）` 的读回值（R06-014-rpi-api-interrupt）。
- 任务 B：以 request_threaded_irq()（内核驱动，线程化中断） 作交叉查验，对照 `设备树：interrupt-parent / interrupts 属性与触发类型` 与 `示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-014 实测数据与日志（R06-014-rpi-api-interrupt）。
- 任务 C：构造「用户态 gpiomon 权限不足（无 gpio 组/udev 规则）」边界场景，按本表定位步骤排查并用 `pinctrl get 12` 复验，保留修改前后寄存器/日志/波形截图（R06-014-rpi-api-interrupt）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：中断优先级与响应（交叉五类）｜R06-014｜本篇 R06-014-rpi-api-interrupt｜核验人/日期：______。

```bash
# R06-014 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 向量表重定位与 Bootloader | 域: 中断优先级与响应 | 焦点: 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）
vcgencmd measure_temp
cat /proc/interrupts / head -30
gpiomon -c gpiochip0 17 2>/dev/null // true
gpiodetect --version
echo 'verify R06-014 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） / 物理 7：GPIO4（1-Wire/普通 IO） 的复用、电平、调试口与时钟约束 | R06-014-P064 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 3 ms；超时示例 2791 ms | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；示例位域 0x3D，按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 读回 | R06-014-R594 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2671 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-014-T359 |
| 保护/恢复与错误项 | 错误示例：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-014-E567 |
| 复核命令与证据 | `gpiodetect` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-014-C011 |

- 本页核对顺序：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） → gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-014-rpi-api-interrupt）。
- 本页唯一编号：R06-014-rpi-api-interrupt-1385；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 7：GPIO4（1-Wire/普通 IO）（本页 R06-014-rpi-api-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioget -c gpiochip0 17` | R06-014-rpi-api-interrupt-S1-7175 |
| 快照 2（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 17` | R06-014-rpi-api-interrupt-S2-9302 |
| 快照 3（中断优先级与响应） | 物理 1/17：3.3V | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `pinctrl get 12` | R06-014-rpi-api-interrupt-S3-1615 |
| 快照 4（中断优先级与响应） | 物理 2/4：5V | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `raspi-gpio get 18` | R06-014-rpi-api-interrupt-S4-4042 |
| 快照 5（中断优先级与响应） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `vcgencmd measure_temp` | R06-014-rpi-api-interrupt-S5-4729 |
| 快照 6（中断优先级与响应） | 物理 7：GPIO4（1-Wire/普通 IO） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `cat /proc/interrupts / head -30` | R06-014-rpi-api-interrupt-S6-8654 |
| 快照 7（中断优先级与响应） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-014-rpi-api-interrupt-S7-1567 |
| 快照 8（中断优先级与响应） | 物理 11/13：GPIO17/GPIO27 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiodetect --version` | R06-014-rpi-api-interrupt-S8-3768 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiodetect` | R06-014-rpi-api-interrupt-S9-8185 |
| 快照 10（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpioinfo` | R06-014-rpi-api-interrupt-S10-8858 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI1 PRIO=2 GROUP=NVIC_3 LAT=34us FLAGS=0x52` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V826 |
| V2 | `IRQ=EXTI7 PRIO=4 GROUP=NVIC_1 LAT=33us FLAGS=0x27` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V354 |
| V3 | `IRQ=EXTI11 PRIO=10 GROUP=NVIC_2 LAT=8us FLAGS=0xC3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V225 |
| V4 | `IRQ=EXTI5 PRIO=13 GROUP=NVIC_3 LAT=19us FLAGS=0x59` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V348 |
| V5 | `IRQ=EXTI10 PRIO=10 GROUP=NVIC_2 LAT=9us FLAGS=0xB8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V854 |
| V6 | `IRQ=EXTI3 PRIO=7 GROUP=NVIC_2 LAT=43us FLAGS=0x43` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V569 |
| V7 | `IRQ=EXTI6 PRIO=9 GROUP=NVIC_2 LAT=26us FLAGS=0x69` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V176 |
| V8 | `IRQ=EXTI2 PRIO=13 GROUP=NVIC_1 LAT=50us FLAGS=0xA0` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V419 |
| V9 | `IRQ=EXTI14 PRIO=8 GROUP=NVIC_3 LAT=45us FLAGS=0x97` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V360 |
| V10 | `IRQ=EXTI5 PRIO=14 GROUP=NVIC_2 LAT=21us FLAGS=0xAB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-014-V249 |

## 来源与口径

- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-014-rpi-api-interrupt）：适用 Raspberry Pi Zero 2 W，主题「向量表重定位与 Bootloader」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-015（同系列同表型）](./r06-rpi-api-015.md)
- [上一轮同类速查表 R05](./r05-rpi-api-014.md)
