---
title: "树莓派 4B/CM4 错误码速查表：设备树中断映射与触发沿（Raspberry Pi CM4 · R06-016）"
description: "树莓派 4B/CM4 错误码速查表：设备树中断映射与触发沿；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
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
sheet_type: "错误码"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 4B/CM4 / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 4B/CM4 错误码速查表：设备树中断映射与触发沿（Raspberry Pi CM4 · R06-016）

> **适用型号/版本**：树莓派 4B/CM4（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-016 ｜ **本页**：R06-016-rpi-error-interrupt

## 适用范围与版本

- 适用型号：Raspberry Pi CM4（本页 R06-016-rpi-error-interrupt）
- 芯片/内核：ARM64 BCM2711 四核 Cortex-A72 1.5 GHz（本页 R06-016-rpi-error-interrupt）
- 存储与 SDK：2/4/8 GB LPDDR4；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-016-rpi-error-interrupt）
- 文档版本：Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）（本页 R06-016-rpi-error-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：设备树中断映射与触发沿（本页 R06-016-rpi-error-interrupt）
- 能力口径：树莓派 4B/CM4 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）（本页 R06-016-rpi-error-interrupt）
- 表型/平台组：错误码（linux-sbc / rpi）（本页 R06-016-rpi-error-interrupt）
- 核验日期：2026-12-17（本页 R06-016-rpi-error-interrupt）
- 本页编号：R06-016-rpi-error-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜设备树中断映射与触发沿**：树莓派 4B/CM4（适用 Raspberry Pi CM4）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「设备树中断映射与触发沿」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-016-rpi-error-interrupt；同页交叉比对 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与页首为准（本表 R06-016-rpi-error-interrupt）。
2. **中断优先级与响应 实例与能力口径**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC；用户态用 libgpiod 边沿事件（gpiomon/gpionotify）或设备树 gpio-keys；内核驱动用 threaded IRQ；设备树 interrupts 属性设定触发类型； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本表焦点资源 `物理 2/4：5V` 与 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 用于「设备树中断映射与触发沿」的最小复验；树莓派 4B/CM4 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 4/CM4 内核/固件（BCM2711）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2711 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.5 GHz（四核 A72）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本表 R06-016-rpi-error-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜设备树中断映射与触发沿**：物理 2/4：5V；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并复核电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并复核负载电容与起振时间（本表 R06-016-rpi-error-interrupt）。
4. **控制器/寄存器/接口设置顺序｜设备树中断映射与触发沿**：libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件查验（本表 R06-016-rpi-error-interrupt）。
5. **API/命令与工具链调用｜设备树中断映射与触发沿**：irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；epoll_wait() 监听 GPIO event fd；代表性命令 `gpiodetect --version`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档复核（本表 R06-016-rpi-error-interrupt）。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）、epoll_wait() 监听 GPIO event fd 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-016-rpi-error-interrupt 顺序先复核适用型号/版本，再做最小复现并回填实测数据（本表 R06-016-rpi-error-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.…；时钟树与定时源（时钟）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 时钟：1.5 GHz（四核 A72），内核时钟源为 ARM arch_timer（或 RISC-V time…；看门狗与复位安全（看门狗）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt …；调度与实时性（调度）：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-016-rpi-error-interrupt）。
8. **调试探针、仪器与接线/保护**：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；外接 RTC/看门狗或 GPIO 按键（按板卡 40-pin/排针，防止 5V 直连）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-016-rpi-error-interrupt）。
9. **错误码与现场定位｜设备树中断映射与触发沿**：设备树中断号/触发类型写错导致 probe 失败；gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 和 `gpiodetect` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-016-rpi-error-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：Raspberry Pi 4B/CM4（BCM2711 四核 A72） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 epoll_wait() 监听 GPIO event fd（本篇 R06-016-rpi-error-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 4B/CM4 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本篇 R06-016-rpi-error-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-016-rpi-error-interrupt；根据 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-016-rpi-error-interrupt）。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 设备树中断号/触发类型写错导致 probe 失败 | 中断不进/优先级配置错误（设备树中断映射与触发沿） | 查 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll 与日志/复位原因；`gpiodetect --version` | 先查时钟/引脚与中断使能；物理 2/4：5V |
| gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | 时钟/晶振/波特率或 tick 偏差（设备树中断映射与触发沿） | 查 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV 与日志/复位原因；`gpiodetect` | 回读状态/时钟寄存器并重算分频；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） |
| gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | 栈溢出/HardFault/异常崩溃（设备树中断映射与触发沿） | 查 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与日志/复位原因；`gpioinfo` | 查栈水位/HardFault 寄存器；物理 7：GPIO4（1-Wire/普通 IO） |
| gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | 看门狗复位/喂狗超时（设备树中断映射与触发沿） | 查 /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） 与日志/复位原因；`gpioget -c gpiochip0 17` | 查喂狗路径与复位标志；物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） |
| 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | 任务饥饿/死锁/优先级反转/构建错误（设备树中断映射与触发沿） | 查 设备树：interrupt-parent / interrupts 属性与触发类型 与日志/复位原因；`pinctrl get 12` | 查阻塞/锁顺序与任务优先级；物理 11/13：GPIO17/GPIO27 |

## 命令 / 代码片段

```bash
# R06-016 · 树莓派 4B/CM4 · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: Raspberry Pi CM4 | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 设备树中断映射与触发沿 | 命令/接口名按实机替换，先读 --help/manual
set -u
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
dtoverlay -l
cat /proc/interrupts | head -20
grep -E 'gpio|GIC|gic|PLIC|plic' /proc/interrupts | head -10
gpiomon -c gpiochip0 17 2>/dev/null || true
echo 'verify R06-016 interrupt rpi done'
```

## 使用与核验建议

本表面向 树莓派 4B/CM4（Raspberry Pi CM4）的「设备树中断映射与触发沿」场景，先锁定焦点接口 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 epoll_wait() 监听 GPIO event fd，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度测试点（本表 R06-016-rpi-error-interrupt）。 迁移到同系列相邻型号或其他平台前，先比对 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-016 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-016-rpi-error-interrupt）。

## 易错点与边界条件

- 设备树中断号/触发类型写错导致 probe 失败（本表 R06-016-rpi-error-interrupt 观察项）。
- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本表 R06-016-rpi-error-interrupt 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本表 R06-016-rpi-error-interrupt 观察项）。
- 电气与实时边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「设备树中断映射与触发沿」结果，超出本篇手册范围的操作不得作为量产根据（本篇 R06-016-rpi-error-interrupt）。
- 版本边界：R06-016-rpi-error-interrupt 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-016-rpi-error-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 4B/CM4 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-016-rpi-error-interrupt 迁移前先核对「设备树中断映射与触发沿」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 与 epoll_wait() 监听 GPIO event fd），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-016）

- 任务 A（Raspberry Pi CM4）：围绕「设备树中断映射与触发沿」在 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） 上搭建最小测试，记录 `gpiomon -c gpiochip0 17 2>/dev/null // true` 的输出，并比对 `内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 的读回值（R06-016-rpi-error-interrupt）。
- 任务 B：以 epoll_wait() 监听 GPIO event fd 作交叉查验，对照 `/proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）` 与 `GPIO 中断输入（3.3V 电平，按键需上拉与去抖）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-016 实测数据与日志（R06-016-rpi-error-interrupt）。
- 任务 C：构造「用户态 gpiomon 权限不足（无 gpio 组/udev 规则）」边界场景，按本表定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图（R06-016-rpi-error-interrupt）。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）｜主题：中断优先级与响应（交叉五类）｜R06-016｜本篇 R06-016-rpi-error-interrupt｜核验人/日期：______。

```bash
# R06-016 复核命令单 | 树莓派 4B/CM4 | Raspberry Pi CM4
# 主题: 设备树中断映射与触发沿 | 域: 中断优先级与响应 | 焦点: /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数）
gpioget -c gpiochip0 17
pinctrl get 12
raspi-gpio get 18
vcgencmd measure_temp
echo 'verify R06-016 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 1/17：3.3V；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / 物理 2/4：5V 的复用、电平、调试口与时钟约束 | R06-016-P175 |
| RTOS/中断/时钟配置（示例） | 优先级示例 13；tick 示例 19 ms；超时示例 201 ms | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；示例位域 0x64，按 Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt） 读回 | R06-016-R950 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 753 ms；栈/队列深度示例 8 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-016-T947 |
| 保护/恢复与错误项 | 错误示例：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-016-E432 |
| 复核命令与证据 | `dtoverlay -l` | Raspberry Pi CM4；保留日志/波形/寄存器读回与版本 | R06-016-C350 |

- 本页核对顺序：物理 1/17：3.3V → /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） → gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） → `dtoverlay -l`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-016-rpi-error-interrupt）。
- 本页唯一编号：R06-016-rpi-error-interrupt-4763；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 2/4：5V（本页 R06-016-rpi-error-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | 物理 11/13：GPIO17/GPIO27 | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-016-rpi-error-interrupt-S1-9374 |
| 快照 2（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `gpiodetect --version` | R06-016-rpi-error-interrupt-S2-0131 |
| 快照 3（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `gpiodetect` | R06-016-rpi-error-interrupt-S3-8414 |
| 快照 4（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 设备树中断号/触发类型写错导致 probe 失败 | `gpioinfo` | R06-016-rpi-error-interrupt-S4-8576 |
| 快照 5（中断优先级与响应） | 物理 1/17：3.3V | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpioget -c gpiochip0 17` | R06-016-rpi-error-interrupt-S5-3620 |
| 快照 6（中断优先级与响应） | 物理 2/4：5V | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-016-rpi-error-interrupt-S6-6305 |
| 快照 7（中断优先级与响应） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `raspi-gpio get 18` | R06-016-rpi-error-interrupt-S7-5200 |
| 快照 8（中断优先级与响应） | 物理 7：GPIO4（1-Wire/普通 IO） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `vcgencmd measure_temp` | R06-016-rpi-error-interrupt-S8-5829 |
| 快照 9（中断优先级与响应） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `dtoverlay -l` | R06-016-rpi-error-interrupt-S9-9367 |
| 快照 10（中断优先级与响应） | 物理 11/13：GPIO17/GPIO27 | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `cat /proc/interrupts / head -30` | R06-016-rpi-error-interrupt-S10-1648 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI6 PRIO=3 GROUP=NVIC_1 LAT=10us FLAGS=0x1F` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V136 |
| V2 | `IRQ=EXTI4 PRIO=14 GROUP=NVIC_3 LAT=35us FLAGS=0x26` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V518 |
| V3 | `IRQ=EXTI13 PRIO=14 GROUP=NVIC_0 LAT=21us FLAGS=0x99` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V962 |
| V4 | `IRQ=EXTI3 PRIO=3 GROUP=NVIC_2 LAT=34us FLAGS=0x78` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V815 |
| V5 | `IRQ=EXTI12 PRIO=1 GROUP=NVIC_1 LAT=28us FLAGS=0x5D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V673 |
| V6 | `IRQ=EXTI14 PRIO=8 GROUP=NVIC_3 LAT=42us FLAGS=0x74` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V798 |
| V7 | `IRQ=EXTI13 PRIO=10 GROUP=NVIC_3 LAT=1us FLAGS=0xDE` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V596 |
| V8 | `IRQ=EXTI7 PRIO=2 GROUP=NVIC_0 LAT=17us FLAGS=0xC8` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V476 |
| V9 | `IRQ=EXTI15 PRIO=13 GROUP=NVIC_2 LAT=5us FLAGS=0xD6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V844 |
| V10 | `IRQ=EXTI0 PRIO=13 GROUP=NVIC_2 LAT=37us FLAGS=0xD3` | 中断源/优先级/分组/延迟/标志记录模板 | R06-016-V504 |

## 来源与口径

- Raspberry Pi 4/CM4 Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2711 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-016-rpi-error-interrupt）：适用 Raspberry Pi CM4，主题「设备树中断映射与触发沿」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-017（同系列同表型）](./r06-rpi-error-017.md)
- [上一轮同类速查表 R05](./r05-rpi-error-016.md)
