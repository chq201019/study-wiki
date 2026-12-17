---
title: "树莓派 Zero 2 W 工具链命令速查表：中断上半部/下半部与线程化处理（Raspberry Pi Zero 2 W · R06-006）"
description: "树莓派 Zero 2 W 工具链命令速查表：中断上半部/下半部与线程化处理；适用 Raspberry Pi Zero 2 W 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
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
sheet_type: "工具链命令"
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

# 树莓派 Zero 2 W 工具链命令速查表：中断上半部/下半部与线程化处理（Raspberry Pi Zero 2 W · R06-006）

> **适用型号/版本**：树莓派 Zero 2 W（代表：Raspberry Pi Zero 2 W）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-006 ｜ **本页**：R06-006-rpi-toolchain-interrupt

## 适用范围与版本

- 适用型号：Raspberry Pi Zero 2 W（本页 R06-006-rpi-toolchain-interrupt）
- 芯片/内核：ARM64 BCM2710A1 四核 Cortex-A53（本页 R06-006-rpi-toolchain-interrupt）
- 存储与 SDK：512 MB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-006-rpi-toolchain-interrupt）
- 文档版本：Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）（本页 R06-006-rpi-toolchain-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断上半部/下半部与线程化处理（本页 R06-006-rpi-toolchain-interrupt）
- 能力口径：树莓派 Zero 2 W 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）（本页 R06-006-rpi-toolchain-interrupt）
- 表型/平台组：工具链命令（linux-sbc / rpi）（本页 R06-006-rpi-toolchain-interrupt）
- 核验日期：2026-12-17（本页 R06-006-rpi-toolchain-interrupt）
- 本页编号：R06-006-rpi-toolchain-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断上半部/下半部与线程化处理**：树莓派 Zero 2 W（适用 Raspberry Pi Zero 2 W）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「中断上半部/下半部与线程化处理」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本篇编号 R06-006-rpi-toolchain-interrupt；同页交叉查验 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-006-rpi-toolchain-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性设定触发类型； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `物理 7：GPIO4（1-Wire/普通 IO）` 与 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 用于「中断上半部/下半部与线程化处理」的最小复验；树莓派 Zero 2 W 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi Zero 2 W 内核/固件（BCM2710A1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2710 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.0 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-006-rpi-toolchain-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断上半部/下半部与线程化处理**：物理 7：GPIO4（1-Wire/普通 IO）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并查验电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并查验负载电容与起振时间（本表 R06-006-rpi-toolchain-interrupt）。
4. **控制器/寄存器/接口设置顺序｜中断上半部/下半部与线程化处理**：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件复核（本表 R06-006-rpi-toolchain-interrupt）。
5. **API/命令与工具链调用｜中断上半部/下半部与线程化处理**：request_threaded_irq()（内核驱动，线程化中断）；irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；代表性命令 `gpiomon -c gpiochip0 17 2>/dev/null // true`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本表 R06-006-rpi-toolchain-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）、用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-006-rpi-toolchain-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-006-rpi-toolchain-interrupt）。
7. **五类实时主题交叉复核**：除本域 中断优先级与响应（中断优先级）外，同页还需复核 RTOS 内核与并发（RTOS）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6…；时钟树与定时源（时钟）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 时钟：1.0 GHz（四核 A53），内核时钟源为 ARM arch_time…；看门狗与复位安全（看门狗）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级…；调度与实时性（调度）：Raspberry Pi Zero 2 W（BCM2710A1 四核 A53，512 MB RAM） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SC…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-006-rpi-toolchain-interrupt）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-006-rpi-toolchain-interrupt）。
9. **错误码与现场定位｜中断上半部/下半部与线程化处理**：gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，切勿假设固定编号；中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）；IRQ 亲和未生效或中断集中在 CPU0 导致抖动；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 和 `gpiodetect --version` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-006-rpi-toolchain-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce）；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；低功耗场景比对睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-006-rpi-toolchain-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 Zero 2 W 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项复验周期抖动、栈水位与低功耗；差异与复验清单见跨平台速查表入口（本篇 R06-006-rpi-toolchain-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-006-rpi-toolchain-interrupt；根据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验） 与 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt），并对照 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-006-rpi-toolchain-interrupt）。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（中断上半部/下半部与线程化处理） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-006 焦点: 物理 7：GPIO4（1-Wire/普通 IO）；版本 2026-12-17 核验；先读 help/manual |
| 目标配置/编译（中断上半部/下半部与线程化处理） | `gpiodetect --version` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-006 焦点: 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）；版本 2026-12-17 核验；先读 help/manual |
| 烧录/下载（中断上半部/下半部与线程化处理） | `gpiodetect` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-006 焦点: 物理 11/13：GPIO17/GPIO27；版本 2026-12-17 核验；先读 help/manual |
| 调试/寄存器或日志查看（中断上半部/下半部与线程化处理） | `gpioinfo` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-006 焦点: GPIO 中断输入（3.3V 电平，按键需上拉与去抖）；版本 2026-12-17 核验；先读 help/manual |
| 实时性/看门狗/低功耗验证（中断上半部/下半部与线程化处理） | `gpioget -c gpiochip0 17` | Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 | R06-006 焦点: 调试串口/USB（保留，不与目标 GPIO 冲突）；版本 2026-12-17 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R06-006 · 树莓派 Zero 2 W · 中断优先级与响应 工具链 | 核验日期 2026-12-17
# SDK/工具: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 中断上半部/下半部与线程化处理 | 适用: Raspberry Pi Zero 2 W
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
gpiomon -c gpiochip0 17 2>/dev/null // true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
echo 'verify R06-006 interrupt rpi done'
```

## 使用与核验建议

联调 树莓派 Zero 2 W（Raspberry Pi Zero 2 W）的「中断上半部/下半部与线程化处理」前，先读清 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-006-rpi-toolchain-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-006 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-006-rpi-toolchain-interrupt）。

## 易错点与边界条件

- gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，切勿假设固定编号（本表 R06-006-rpi-toolchain-interrupt 观察项）。
- 中断未触发（GPIO 未设置中断触发沿/引脚被外设驱动占用）（本表 R06-006-rpi-toolchain-interrupt 观察项）。
- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-006-rpi-toolchain-interrupt 观察项）。
- 复现边界：R06-006 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK/RTOS、换封装/板卡或改时钟源/供电后需重测并记录差异（本篇 R06-006-rpi-toolchain-interrupt）。
- 版本边界：R06-006-rpi-toolchain-interrupt 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-006-rpi-toolchain-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 Zero 2 W 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-006-rpi-toolchain-interrupt 迁移前先核对「中断上半部/下半部与线程化处理」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-006）

- 任务 A（Raspberry Pi Zero 2 W）：围绕「中断上半部/下半部与线程化处理」在 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） 上搭建最小测试，记录 `cat /proc/interrupts / head -30` 的输出，并复核 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 的读回值（R06-006-rpi-toolchain-interrupt）。
- 任务 B：以 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 作交叉查验，对照 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 与 `示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-006 实测数据与日志（R06-006-rpi-toolchain-interrupt）。
- 任务 C：构造「gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）」边界场景，按本表定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图（R06-006-rpi-toolchain-interrupt）。
- 验收记录：型号 Raspberry Pi Zero 2 W｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）｜主题：中断优先级与响应（交叉五类）｜R06-006｜本表 R06-006-rpi-toolchain-interrupt｜核验人/日期：______。

```bash
# R06-006 复核命令单 | 树莓派 Zero 2 W | Raspberry Pi Zero 2 W
# 主题: 中断上半部/下半部与线程化处理 | 域: 中断优先级与响应 | 焦点: 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12
echo 'verify R06-006 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / 物理 7：GPIO4（1-Wire/普通 IO） 的复用、电平、调试口与时钟约束 | R06-006-P208 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 17 ms；超时示例 1395 ms | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） / 设备树：interrupt-parent / interrupts 属性与触发类型；示例位域 0x18，按 Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt） 读回 | R06-006-R584 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2749 ms；栈/队列深度示例 13 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-006-T131 |
| 保护/恢复与错误项 | 错误示例：中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-006-E942 |
| 复核命令与证据 | `raspi-gpio get 18` | Raspberry Pi Zero 2 W；保留日志/波形/寄存器读回与版本 | R06-006-C178 |

- 本页核对顺序：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） → /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） → 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） → `raspi-gpio get 18`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-006-rpi-toolchain-interrupt）。
- 本页唯一编号：R06-006-rpi-toolchain-interrupt-1868；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 7：GPIO4（1-Wire/普通 IO）（本页 R06-006-rpi-toolchain-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-006-rpi-toolchain-interrupt-S1-4647 |
| 快照 2（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-006-rpi-toolchain-interrupt-S2-7870 |
| 快照 3（中断优先级与响应） | 物理 1/17：3.3V | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-006-rpi-toolchain-interrupt-S3-4237 |
| 快照 4（中断优先级与响应） | 物理 2/4：5V | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpiodetect` | R06-006-rpi-toolchain-interrupt-S4-0546 |
| 快照 5（中断优先级与响应） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpioinfo` | R06-006-rpi-toolchain-interrupt-S5-1139 |
| 快照 6（中断优先级与响应） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpioget -c gpiochip0 17` | R06-006-rpi-toolchain-interrupt-S6-2443 |
| 快照 7（中断优先级与响应） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiomon -c gpiochip0 17` | R06-006-rpi-toolchain-interrupt-S7-6156 |
| 快照 8（中断优先级与响应） | 物理 11/13：GPIO17/GPIO27 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `pinctrl get 12` | R06-006-rpi-toolchain-interrupt-S8-2806 |
| 快照 9（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 设备树中断号/触发类型写错导致 probe 失败 | `raspi-gpio get 18` | R06-006-rpi-toolchain-interrupt-S9-4062 |
| 快照 10（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `vcgencmd measure_temp` | R06-006-rpi-toolchain-interrupt-S10-7930 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI13 PRIO=12 GROUP=NVIC_3 LAT=27us FLAGS=0x8B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V314 |
| V2 | `IRQ=EXTI9 PRIO=6 GROUP=NVIC_2 LAT=6us FLAGS=0x12` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V055 |
| V3 | `IRQ=EXTI11 PRIO=9 GROUP=NVIC_1 LAT=19us FLAGS=0xC1` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V054 |
| V4 | `IRQ=EXTI10 PRIO=14 GROUP=NVIC_0 LAT=8us FLAGS=0x66` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V412 |
| V5 | `IRQ=EXTI1 PRIO=1 GROUP=NVIC_1 LAT=7us FLAGS=0x52` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V282 |
| V6 | `IRQ=EXTI4 PRIO=14 GROUP=NVIC_2 LAT=36us FLAGS=0x38` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V755 |
| V7 | `IRQ=EXTI5 PRIO=9 GROUP=NVIC_1 LAT=3us FLAGS=0x30` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V451 |
| V8 | `IRQ=EXTI2 PRIO=6 GROUP=NVIC_2 LAT=30us FLAGS=0xFB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V780 |
| V9 | `IRQ=EXTI9 PRIO=11 GROUP=NVIC_1 LAT=41us FLAGS=0xE3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V262 |
| V10 | `IRQ=EXTI10 PRIO=4 GROUP=NVIC_0 LAT=34us FLAGS=0xFB` | 中断源/优先级/分组/延迟/标志记录模板 | R06-006-V183 |

## 来源与口径

- Raspberry Pi Zero 2 W Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2710 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-006-rpi-toolchain-interrupt）：适用 Raspberry Pi Zero 2 W，主题「中断上半部/下半部与线程化处理」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-007（同系列同表型）](./r06-rpi-toolchain-007.md)
- [上一轮同类速查表 R05](./r05-rpi-toolchain-006.md)
