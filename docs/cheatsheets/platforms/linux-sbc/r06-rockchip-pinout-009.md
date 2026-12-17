---
title: "RK3588/RK3588S 引脚映射速查表：中断延迟测量与抖动（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-009）"
description: "RK3588/RK3588S 引脚映射速查表：中断延迟测量与抖动；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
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
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "RK3588/RK3588S / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3588/RK3588S 引脚映射速查表：中断延迟测量与抖动（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R06-009）

> **适用型号/版本**：RK3588/RK3588S（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-009 ｜ **本页**：R06-009-rockchip-pinout-interrupt

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）（本页 R06-009-rockchip-pinout-interrupt）
- 芯片/内核：ARM64 RK3588/RK3588S 四核 Cortex-A76 + 四核 Cortex-A55（本页 R06-009-rockchip-pinout-interrupt）
- 存储与 SDK：4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-009-rockchip-pinout-interrupt）
- 文档版本：Rockchip RK3588/RK3588S TRM / 板级 Device Tree（2026-12 核验）（本页 R06-009-rockchip-pinout-interrupt）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 中断优先级与响应：中断延迟测量与抖动（本页 R06-009-rockchip-pinout-interrupt）
- 能力口径：RK3588/RK3588S 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）（本页 R06-009-rockchip-pinout-interrupt）
- 表型/平台组：引脚映射（linux-sbc / rockchip）（本页 R06-009-rockchip-pinout-interrupt）
- 核验日期：2026-12-17（本页 R06-009-rockchip-pinout-interrupt）
- 本页编号：R06-009-rockchip-pinout-interrupt

## 12 个核心要点

1. **主题定位与适用范围｜中断延迟测量与抖动**：RK3588/RK3588S（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「中断延迟测量与抖动」（中断优先级与响应，核心关键词 中断优先级），核验日期 2026-12-17，本表编号 R06-009-rockchip-pinout-interrupt；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Rockchip RK3588/RK3588S TRM 与页首为准（本表 R06-009-rockchip-pinout-interrupt）。
2. **中断优先级与响应 实例与能力口径**：中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 `interrupt-parent = <&gpioX>; interrupts = <RK_Pxy IRQ_TYPE_EDGE_FALLING>;`；GIC 接收 GPIO 控制器汇聚中断；用户态 libgpiod gpiomon 监控边沿事件；中断需在 pinctrl 中设为 GPIO 功能并设定上下拉，防止悬浮抖动； 用户态 GPIO 中断用 libgpiod 边沿事件（gpiomon/gpionotify 或 libgpiod API），内核驱动用设备树 interrupts 属性与 request_threaded_irq；中断亲和通过 /proc/irq/&lt;n>/smp_affinity_list 设置，/proc/interrupts 查看各 CPU 中断计数； 本篇焦点资源 `GPIO0_A0–GPIO0_D7（bank0）` 与 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 用于「中断延迟测量与抖动」的最小测试；RK3588/RK3588S 的 中断优先级与响应 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3588/RK3588S BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3588）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（A76）+ 1.8 GHz（A55）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-009-rockchip-pinout-interrupt）。
3. **引脚、调试接口与时钟/复位约束｜中断延迟测量与抖动**：GPIO0_A0–GPIO0_D7（bank0）；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本表 R06-009-rockchip-pinout-interrupt）。
4. **控制器/寄存器/接口设定顺序｜中断延迟测量与抖动**：/sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用）；libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll；内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Rockchip RK3588/RK3588S TRM 与 SDK 头文件查验（本表 R06-009-rockchip-pinout-interrupt）。
5. **API/命令与工具链调用｜中断延迟测量与抖动**：request_threaded_irq()（内核驱动，线程化中断）；irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list；代表性命令 `gpioset -c gpiochip0 42=1`；以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档查验（本篇 R06-009-rockchip-pinout-interrupt）。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO2_A0–GPIO2_D7（bank2）、用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-009-rockchip-pinout-interrupt 顺序先比对适用型号/版本，再做最小复现并回填实测数据（本篇 R06-009-rockchip-pinout-interrupt）。
7. **五类实时主题交叉比对**：除本域 中断优先级与响应（中断优先级）外，同页还需比对 RTOS 内核与并发（RTOS）：运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot…；时钟树与定时源（时钟）：时钟：2.4 GHz（A76）+ 1.8 GHz（A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC timer），当前与可用时钟源见 /s…；看门狗与复位安全（看门狗）：看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：dw_wdt），应用或 watchdog 守护进程打开 /dev/watchdog 并周期 wr…；调度与实时性（调度）：的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优先级 1–99）与 SCHED_DEADLINE 用于实时线…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本表 R06-009-rockchip-pinout-interrupt）。
8. **调试探针、仪器与接线/保护**：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；接线前查验电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本表 R06-009-rockchip-pinout-interrupt）。
9. **错误码与现场定位｜中断延迟测量与抖动**：IRQ 亲和未生效或中断集中在 CPU0 导致抖动；用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；中断风暴（按键抖动/电平触发未清或硬件毛刺）；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `内核设置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 和 `gpiomon -c gpiochip0 42` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本表 R06-009-rockchip-pinout-interrupt）。
10. **边界条件、版本与低功耗/安全约束**：MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划；RK3588/RK3588S（四核 A76 + 四核 A55） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响；低功耗场景复核睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新复验 GPIO2_A0–GPIO2_D7（bank2） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本表 R06-009-rockchip-pinout-interrupt）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 RK3588/RK3588S 与目标平台的 中断优先级与响应 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-009-rockchip-pinout-interrupt）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-009-rockchip-pinout-interrupt；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图，并对照 Rockchip RK3588/RK3588S TRM 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-009-rockchip-pinout-interrupt）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（中断延迟测量与抖动） | GPIO0_A0–GPIO0_D7（bank0） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；查 /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / IRQ 亲和未生效或中断集中在 CPU0 导致抖动 |
| 中断/GPIO 输入引脚（中断延迟测量与抖动） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 边沿触发、上下拉、去抖与中断向量/优先级；RK3588/RK3588S（四核 A76 + 四核 A55） 的 Linux GPIO 中断经由 SoC GPIO 控制器汇聚到 GIC/PLIC，系统延迟受中断亲和、线程调度与内核抢占影响 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；查 libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll / 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） |
| 时钟/晶振/定时引脚（中断延迟测量与抖动） | GPIO2_A0–GPIO2_D7（bank2） | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；实时测试时用 /proc/interrupts 对比 IRQ 计数与 CPU 分布，用逻辑分析仪测硬件引脚到用户态时间戳的端到端延迟 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；查 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV / 中断风暴（按键抖动/电平触发未清或硬件毛刺） |
| 供电/去耦/电平引脚（中断延迟测量与抖动） | GPIO3_A0–GPIO3_D7（bank3） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；按键/编码器输入在设备树用 gpio-keys 或 libgpiod 边沿事件，软件去抖（时间戳过滤或驱动 debounce） | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；查 /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） / 设备树中断号/触发类型写错导致 probe 失败 |
| 测量/心跳/逻辑分析仪测试点（中断延迟测量与抖动） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | GPIO 翻转标记任务/中断时序，探头最短接地；MCU 的中断向量优先级概念不能直接套到 Linux 用户态，需按线程优先级与 IRQ 亲和规划 | 按 Rockchip RK3588/RK3588S TRM 与 RK3588S（Orange Pi 5 / Radxa Rock 5A） 核对；查 /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） / gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） |

## 命令 / 代码片段

```bash
# R06-009 · RK3588/RK3588S · 中断优先级与响应 | 核验日期 2026-12-17
# 适用: RK3588S（Orange Pi 5 / Radxa Rock 5A） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 中断延迟测量与抖动 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
echo 'verify R06-009 interrupt rockchip done'
```

## 使用与核验建议

围绕 RK3588/RK3588S 的「中断延迟测量与抖动」，先在实板或仿真中复验 GPIO2_A0–GPIO2_D7（bank2），再对照 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本篇 R06-009-rockchip-pinout-interrupt）。 迁移到同系列相邻型号或其他平台前，先复核 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；推荐先按适用范围与版本复核数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-009 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R06-009-rockchip-pinout-interrupt）。

## 易错点与边界条件

- IRQ 亲和未生效或中断集中在 CPU0 导致抖动（本篇 R06-009-rockchip-pinout-interrupt 观察项）。
- 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）（本篇 R06-009-rockchip-pinout-interrupt 观察项）。
- 中断风暴（按键抖动/电平触发未清或硬件毛刺）（本表 R06-009-rockchip-pinout-interrupt 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO2_A0–GPIO2_D7（bank2） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册查验，实板异常先断电量测再上电（本篇 R06-009-rockchip-pinout-interrupt）。
- 版本边界：R06-009-rockchip-pinout-interrupt 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-009-rockchip-pinout-interrupt）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3588/RK3588S 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-009-rockchip-pinout-interrupt 迁移前先核对「中断延迟测量与抖动」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 GPIO2_A0–GPIO2_D7（bank2） 与 用户态 gpiomon 权限不足（无 gpio 组/udev 规则）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-009）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「中断延迟测量与抖动」在 GPIO2_A0–GPIO2_D7（bank2） 上搭建最小测试，记录 `gpioget -c gpiochip0 42` 的输出，并比对 `libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll` 的读回值（R06-009-rockchip-pinout-interrupt）。
- 任务 B：以 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） 作交叉核对，对照 `内核设定：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV` 与 `板级 40-pin 排针（按各板引脚图）` 核对时钟/电平/中断优先级/看门狗状态标志，记录 R06-009 实测数据与日志（R06-009-rockchip-pinout-interrupt）。
- 任务 C：构造「pinctrl 设定冲突导致外设不工作（同一引脚被多节点复用）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图（R06-009-rockchip-pinout-interrupt）。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3588/RK3588S TRM｜主题：中断优先级与响应（交叉五类）｜R06-009｜本表 R06-009-rockchip-pinout-interrupt｜核验人/日期：______。

```bash
# R06-009 复核命令单 | RK3588/RK3588S | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 中断延迟测量与抖动 | 域: 中断优先级与响应 | 焦点: GPIO2_A0–GPIO2_D7（bank2）
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
cat /proc/interrupts / head -30
gpiomon -c gpiochip0 17 2>/dev/null // true
echo 'verify R06-009 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地）；GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） / GPIO0_A0–GPIO0_D7（bank0） 的复用、电平、调试口与时钟约束 | R06-009-P953 |
| RTOS/中断/时钟配置（示例） | 优先级示例 12；tick 示例 9 ms；超时示例 724 ms | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） / 设备树：interrupt-parent / interrupts 属性与触发类型；示例位域 0x44，按 Rockchip RK3588/RK3588S TRM 读回 | R06-009-R489 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1556 ms；栈/队列深度示例 12 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-009-T870 |
| 保护/恢复与错误项 | 错误示例：用户态 gpiomon 权限不足（无 gpio 组/udev 规则）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-009-E932 |
| 复核命令与证据 | `gpiodetect` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/波形/寄存器读回与版本 | R06-009-C814 |

- 本页核对顺序：示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） → /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） → 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） → `gpiodetect`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-009-rockchip-pinout-interrupt）。
- 本页唯一编号：R06-009-rockchip-pinout-interrupt-9653；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0_A0–GPIO0_D7（bank0）（本页 R06-009-rockchip-pinout-interrupt）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（中断优先级与响应） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpioget -c gpiochip0 42` | R06-009-rockchip-pinout-interrupt-S1-0531 |
| 快照 2（中断优先级与响应） | 板级 40-pin 排针（按各板引脚图） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioset -c gpiochip0 42=1` | R06-009-rockchip-pinout-interrupt-S2-2475 |
| 快照 3（中断优先级与响应） | GPIO 中断输入（3.3V 电平，按键需上拉与去抖） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | 中断未触发（GPIO 未配置中断触发沿/引脚被外设驱动占用） | `gpiomon -c gpiochip0 42` | R06-009-rockchip-pinout-interrupt-S3-0633 |
| 快照 4（中断优先级与响应） | 调试串口/USB（保留，不与目标 GPIO 冲突） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | IRQ 亲和未生效或中断集中在 CPU0 导致抖动 | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-009-rockchip-pinout-interrupt-S4-0482 |
| 快照 5（中断优先级与响应） | 示波器/逻辑分析仪（测中断响应与 ISR 翻转，共地） | libgpiod v2：gpiod_line_settings_new() / gpiod_line_request() / event fd + epoll | libgpiod v2：gpiod_chip_open() / gpiod_line_request() / gpiod_line_event_wait() | 用户态 gpiomon 权限不足（无 gpio 组/udev 规则） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-009-rockchip-pinout-interrupt-S5-8143 |
| 快照 6（中断优先级与响应） | GPIO0_A0–GPIO0_D7（bank0） | 内核配置：CONFIG_GPIO_SYSFS（已弃用）/ CONFIG_GPIO_CDEV | libgpiod 命令行：gpiomon -c gpiochip0 &lt;line> / gpionotify | 中断风暴（按键抖动/电平触发未清或硬件毛刺） | `ls /sys/class/pwm/` | R06-009-rockchip-pinout-interrupt-S6-2210 |
| 快照 7（中断优先级与响应） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /proc/interrupts（中断控制器、IRQ 号与各 CPU 计数） | gpio_keys（设备树输入子系统，wakeup-source） | 设备树中断号/触发类型写错导致 probe 失败 | `cat /proc/interrupts / head -30` | R06-009-rockchip-pinout-interrupt-S7-2642 |
| 快照 8（中断优先级与响应） | GPIO2_A0–GPIO2_D7（bank2） | /proc/irq/&lt;irq>/smp_affinity_list（IRQ 亲和性） | request_threaded_irq()（内核驱动，线程化中断） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `gpiomon -c gpiochip0 17 2>/dev/null // true` | R06-009-rockchip-pinout-interrupt-S8-1899 |
| 快照 9（中断优先级与响应） | GPIO3_A0–GPIO3_D7（bank3） | 设备树：interrupt-parent / interrupts 属性与触发类型 | irq_set_affinity_hint() / echo &lt;cpu> > /proc/irq/N/smp_affinity_list | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `gpiodetect` | R06-009-rockchip-pinout-interrupt-S9-6696 |
| 快照 10（中断优先级与响应） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | /sys/kernel/debug/gpio 与 pinctrl pinmux-pins（引脚占用/复用） | epoll_wait() 监听 GPIO event fd | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `gpioinfo` | R06-009-rockchip-pinout-interrupt-S10-7562 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `IRQ=EXTI12 PRIO=1 GROUP=NVIC_1 LAT=6us FLAGS=0x67` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V777 |
| V2 | `IRQ=EXTI2 PRIO=10 GROUP=NVIC_1 LAT=6us FLAGS=0xA7` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V400 |
| V3 | `IRQ=EXTI1 PRIO=6 GROUP=NVIC_3 LAT=19us FLAGS=0x51` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V321 |
| V4 | `IRQ=EXTI1 PRIO=8 GROUP=NVIC_0 LAT=29us FLAGS=0x51` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V500 |
| V5 | `IRQ=EXTI15 PRIO=5 GROUP=NVIC_2 LAT=6us FLAGS=0x9D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V356 |
| V6 | `IRQ=EXTI4 PRIO=13 GROUP=NVIC_1 LAT=11us FLAGS=0x2D` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V012 |
| V7 | `IRQ=EXTI2 PRIO=2 GROUP=NVIC_2 LAT=38us FLAGS=0xA6` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V950 |
| V8 | `IRQ=EXTI13 PRIO=3 GROUP=NVIC_1 LAT=4us FLAGS=0x9C` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V472 |
| V9 | `IRQ=EXTI10 PRIO=4 GROUP=NVIC_3 LAT=42us FLAGS=0x2B` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V942 |
| V10 | `IRQ=EXTI13 PRIO=2 GROUP=NVIC_1 LAT=20us FLAGS=0x5A` | 中断源/优先级/分组/延迟/标志记录模板 | R06-009-V872 |

## 来源与口径

- Rockchip RK3588/RK3588S TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R06-009-rockchip-pinout-interrupt）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「中断延迟测量与抖动」，域 中断优先级与响应 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-010（同系列同表型）](./r06-rockchip-pinout-010.md)
- [上一轮同类速查表 R05](./r05-rockchip-pinout-009.md)
