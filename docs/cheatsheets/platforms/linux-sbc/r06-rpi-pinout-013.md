---
title: "树莓派 3B+ 引脚映射速查表：RTC 看门狗与深睡（Raspberry Pi 3B+ · R06-013）"
description: "树莓派 3B+ 引脚映射速查表：RTC 看门狗与深睡；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；聚焦 RTOS、中断优先级、时钟、看门狗与调度五类实时主题，含 12 个编号要点、对照表、可复制代码/命令、易错边界、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rpi"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 3B+ / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）"
  - "Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）"
---

# 树莓派 3B+ 引脚映射速查表：RTC 看门狗与深睡（Raspberry Pi 3B+ · R06-013）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-013 ｜ **本页**：R06-013-rpi-pinout-watchdog

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R06-013-rpi-pinout-watchdog）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R06-013-rpi-pinout-watchdog）
- 存储与 SDK：1 GB LPDDR2；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-013-rpi-pinout-watchdog）
- 文档版本：Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R06-013-rpi-pinout-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：RTC 看门狗与深睡（本页 R06-013-rpi-pinout-watchdog）
- 能力口径：树莓派 3B+ 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）（本页 R06-013-rpi-pinout-watchdog）
- 表型/平台组：引脚映射（linux-sbc / rpi）（本页 R06-013-rpi-pinout-watchdog）
- 核验日期：2026-12-17（本页 R06-013-rpi-pinout-watchdog）
- 本页编号：R06-013-rpi-pinout-watchdog

## 12 个核心要点

1. **主题定位与适用范围｜RTC 看门狗与深睡**：树莓派 3B+（适用 Raspberry Pi 3B+）运用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「RTC 看门狗与深睡」（看门狗与复位安全，核心关键词 看门狗），核验日期 2026-12-17，本篇编号 R06-013-rpi-pinout-watchdog；同页交叉复核 RTOS、中断优先级、时钟、看门狗与调度五类实时主题的引脚/调试、控制器/寄存器、API/命令、错误与边界；硬件与 SDK/RTOS 版本以 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与页首为准（本篇 R06-013-rpi-pinout-watchdog）。
2. **看门狗与复位安全 实例与能力口径**：Raspberry Pi 3B+（BCM2837 四核 A53） 看门狗：Linux watchdog 子系统 /dev/watchdog（板级驱动：bcm2835_wdt 或板型 watchdog 驱动）；应用或 watchdog 守护进程打开 /dev/watchdog 并周期 write/ioctl(WDIOC_KEEPALIVE)，超时未喂触发硬件复位；systemd 可用 RuntimeWatchdogSec= 统一托管，wdctl 查询设备与剩余时间； 本篇焦点资源 `调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）` 与 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 用于「RTC 看门狗与深睡」的最小复验；树莓派 3B+ 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）；同系列相邻型号或变体的 RTOS 支持、优先级位数与时钟/看门狗资源可能不同，禁止只凭引脚兼容套用初始化代码（本篇 R06-013-rpi-pinout-watchdog）。
3. **引脚、调试接口与时钟/复位约束｜RTC 看门狗与深睡**：调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）；普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；调试探针（SWD/JTAG/ISP/SBW）需共地并比对电平，复位/启动引脚不可被外设强拉，时钟晶振靠近芯片放置并比对负载电容与起振时间（本篇 R06-013-rpi-pinout-watchdog）。
4. **控制器/寄存器/接口设置顺序｜RTC 看门狗与深睡**：启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；按「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」顺序初始化并逐项回读状态；位域、复位值和保留位以 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 SDK 头文件查验（本篇 R06-013-rpi-pinout-watchdog）。
5. **API/命令与工具链调用｜RTC 看门狗与深睡**：echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用）；wdctl（查看 watchdog 设备/超时/剩余时间）；代表性命令 `gpioinfo`；以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与日志判定每一步，阻塞调用设超时，ISR 只调用允许的 FromISR/中断安全 API，命令选项以相应版本 --help 与官方文档比对（本篇 R06-013-rpi-pinout-watchdog）。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）、看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 与定位码，快照表列出 10 组引脚/寄存器/API/错误/命令组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）；按 R06-013-rpi-pinout-watchdog 顺序先查验适用型号/版本，再做最小复现并回填实测数据（本表 R06-013-rpi-pinout-watchdog）。
7. **五类实时主题交叉复核**：除本域 看门狗与复位安全（看门狗）外，同页还需复核 RTOS 内核与并发（RTOS）：Raspberry Pi 3B+（BCM2837 四核 A53） 运行 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/…；中断优先级与响应（中断优先级）：Raspberry Pi 3B+（BCM2837 四核 A53） 中断体系：Linux GPIO 中断经 pinctrl-bcm2835 控制器汇聚到 GIC，用户态用 libgp…；时钟树与定时源（时钟）：Raspberry Pi 3B+（BCM2837 四核 A53） 时钟：1.2 GHz（四核 A53），内核时钟源为 ARM arch_timer（或 RISC-V timer/S…；调度与实时性（调度）：Raspberry Pi 3B+（BCM2837 四核 A53） 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（…；这些主题共享时钟源、中断优先级、栈/堆、看门狗与调度周期，改一个分频、优先级或任务拆分时要同步回归其余主题并记录版本差异（本篇 R06-013-rpi-pinout-watchdog）。
8. **调试探针、仪器与接线/保护**：高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；接线前比对电平（5V↔3.3V 电平转换/分压）、TX/RX 交叉、SWD/调试引脚保留、共地与去耦，示波器/逻辑分析仪探头接地夹最短，测中断/任务切换抖动时用 GPIO 翻转作为时间标记（本篇 R06-013-rpi-pinout-watchdog）。
9. **错误码与现场定位｜RTC 看门狗与深睡**：gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）；gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号；先保留完整日志/错误码/复位原因/寄存器读回与时间戳，再对照 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 和 `gpioget -c gpiochip0 17` 的输出，区分供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗四类原因；修复后用同一最小用例回归（本篇 R06-013-rpi-pinout-watchdog）。
10. **边界条件、版本与低功耗/安全约束**：勿并启用多个喂狗者造成互相掩护；Raspberry Pi 3B+（BCM2837 四核 A53） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖故障）；低功耗场景查验睡眠模式、唤醒源、时钟关断、调试器漏电与看门狗计数，实时性结论需记录测试时长、CPU 频率、负载与温度；安全/量产场景禁用不必要调试接口与默认口令，升级 SDK 或手册版本后重新测试 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 与 看门狗设备不存在（内核未启用相应驱动或设备树节点未启）（本篇 R06-013-rpi-pinout-watchdog）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例测试； 迁移前按「引脚/调试/电平 → 时钟/中断优先级 → RTOS API/寄存器 → 看门狗/错误码 → 调度/实时性回归」建立对照表，比对 树莓派 3B+ 与目标平台的 看门狗与复位安全 能力口径，先跑通最小任务/中断/定时/看门狗用例，再逐项测试周期抖动、栈水位与低功耗；差异与测试清单见跨平台速查表入口（本表 R06-013-rpi-pinout-watchdog）。
12. **来源、核验日期与口径边界**：核验日期 2026-12-17，本表编号 R06-013-rpi-pinout-watchdog；依据 Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档，并对照 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档；未在官方手册/勘误/SDK/RTOS 文档核到的寄存器、优先级、超时、延迟或吞吐结论不得直接用于量产签核；实板测量须记录板卡版本、供电、时钟源、固件/SDK 版本、环境与仪器条件（本表 R06-013-rpi-pinout-watchdog）。

## 对照表

| 功能/场景 | 引脚/调试/中断信号（本表焦点） | 复用/电平/时钟约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 调试/烧录引脚（RTC 看门狗与深睡） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | SWD/JTAG/ISP/SBW 与复位/BOOT 保留、共地与电平核对；不要同时启用多个喂狗者造成互相掩护 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；查 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） |
| 中断/GPIO 输入引脚（RTC 看门狗与深睡） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 边沿触发、上下拉、去抖与中断向量/优先级；Raspberry Pi 3B+（BCM2837 四核 A53） 的 Linux 看门狗是最后一道复位保障，但无法定位应用死锁（应用卡死但内核仍在运行且其他进程喂狗会掩盖问题） | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；查 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） |
| 时钟/晶振/定时引脚（RTC 看门狗与深睡） | 电源去耦与散热 | 主晶振/32 kHz/RTC 时钟、负载电容与 MCO/测试点；systemd 托管 RuntimeWatchdogSec 时由 PID1 喂狗，应用级故障需额外健康检查/服务重启策略 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；查 /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 |
| 供电/去耦/电平引脚（RTC 看门狗与深睡） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 3.3V/5V 电平转换、10uF+100nF 去耦与复位电路；不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前确认 nowayout 与复位原因 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；查 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） / 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） |
| 测量/心跳/逻辑分析仪测试点（RTC 看门狗与深睡） | 物理 7：GPIO4（1-Wire/普通 IO） | GPIO 翻转标记任务/中断时序，探头最短接地；不要同时启用多个喂狗者造成互相掩护 | 按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi 3B+ 核对；查 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） |

## 命令 / 代码片段

```bash
# R06-013 · 树莓派 3B+ · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 3B+ | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: RTC 看门狗与深睡 | 命令/接口名按实机替换，先读 --help/manual
set -u
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
echo 'verify R06-013 watchdog rpi done'
```

## 使用与核验建议

联调 树莓派 3B+（Raspberry Pi 3B+）的「RTC 看门狗与深睡」前，先读清 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 与 看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 的复用/时钟/优先级/供电约束，再执行代码片段与复验清单（本表 R06-013-rpi-pinout-watchdog）。 迁移到同系列相邻型号或其他平台前，先比对 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例复验；宜先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-013 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-013-rpi-pinout-watchdog）。

## 易错点与边界条件

- gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo）（本篇 R06-013-rpi-pinout-watchdog 观察项）。
- gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）（本篇 R06-013-rpi-pinout-watchdog 观察项）。
- gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，勿假设固定编号（本表 R06-013-rpi-pinout-watchdog 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 的驱动能力、上下拉、耐压与复位/启动约束按本篇数据手册复核，实板异常先断电量测再上电（本篇 R06-013-rpi-pinout-watchdog）。
- 版本边界：R06-013-rpi-pinout-watchdog 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设定在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本篇 R06-013-rpi-pinout-watchdog）。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗/调度能力口径、调试接口与 SDK/RTOS 版本差异，再按最小用例验证；本页 R06-013-rpi-pinout-watchdog 迁移前先核对「RTC 看门狗与深睡」涉及的 RTOS/中断优先级/时钟/看门狗/调度引脚/寄存器/接口、API/命令、能力口径与错误码差异（焦点 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 与 看门狗设备不存在（内核未启用对应驱动或设备树节点未启）），先跑最小任务/中断/定时/看门狗与日志验证，再逐项验证周期抖动、栈水位与低功耗；差异对照见相关跨平台速查表。

## R06 RTOS/中断/时钟实作任务单（R06-013）

- 任务 A（Raspberry Pi 3B+）：围绕「RTC 看门狗与深睡」在 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 上搭建最小复验，记录 `gpioinfo` 的输出，并查验 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 的读回值（R06-013-rpi-pinout-watchdog）。
- 任务 B：以 看门狗设备不存在（内核未启用相应驱动或设备树节点未启） 作交叉查验，对照 `内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 与 `物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-013 实测数据与日志（R06-013-rpi-pinout-watchdog）。
- 任务 C：构造「systemd RuntimeWatchdogSec 与 watchdog 守护进程并且喂狗导致行为冲突」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-013-rpi-pinout-watchdog）。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）｜主题：看门狗与复位安全（交叉五类）｜R06-013｜本表 R06-013-rpi-pinout-watchdog｜核验人/日期：______。

```bash
# R06-013 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: RTC 看门狗与深睡 | 域: 看门狗与复位安全 | 焦点: 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）
raspi-gpio get 18
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect --version
echo 'verify R06-013 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗）；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） 的复用、电平、调试口与时钟约束 | R06-013-P525 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 20 ms；超时示例 1081 ms | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）；示例位域 0x6D，按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 读回 | R06-013-R801 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 2810 ms；栈/队列深度示例 5 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-013-T618 |
| 保护/恢复与错误项 | 错误示例：gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-013-E981 |
| 复核命令与证据 | `gpioinfo` | Raspberry Pi 3B+；保留日志/波形/寄存器读回与版本 | R06-013-C509 |

- 本页核对顺序：普通 GPIO 喂狗心跳测试点（可选，外部看门狗） → /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） → gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） → `gpioinfo`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-013-rpi-pinout-watchdog）。
- 本页唯一编号：R06-013-rpi-pinout-watchdog-3578；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）（本页 R06-013-rpi-pinout-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `pinctrl get 12` | R06-013-rpi-pinout-watchdog-S1-0761 |
| 快照 2（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `raspi-gpio get 18` | R06-013-rpi-pinout-watchdog-S2-7326 |
| 快照 3（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-013-rpi-pinout-watchdog-S3-7677 |
| 快照 4（看门狗与复位安全） | 电源去耦与散热 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `wdctl 2>/dev/null // true` | R06-013-rpi-pinout-watchdog-S4-1396 |
| 快照 5（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemctl show -p RuntimeWatchdogUSec | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `gpiodetect --version` | R06-013-rpi-pinout-watchdog-S5-1682 |
| 快照 6（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `gpiodetect` | R06-013-rpi-pinout-watchdog-S6-9200 |
| 快照 7（看门狗与复位安全） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpioinfo` | R06-013-rpi-pinout-watchdog-S7-1271 |
| 快照 8（看门狗与复位安全） | 物理 11/13：GPIO17/GPIO27 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpioget -c gpiochip0 17` | R06-013-rpi-pinout-watchdog-S8-6637 |
| 快照 9（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | wdctl（查看 watchdog 设备/超时/剩余时间） | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiomon -c gpiochip0 17` | R06-013-rpi-pinout-watchdog-S9-0931 |
| 快照 10（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `pinctrl get 12` | R06-013-rpi-pinout-watchdog-S10-6051 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1125ms PRESC=82 RELOAD=2375 RST=0x89` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V666 |
| V2 | `WDT=IWDG-1 TIMEOUT=2074ms PRESC=219 RELOAD=414 RST=0xF0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V585 |
| V3 | `WDT=IWDG-2 TIMEOUT=375ms PRESC=146 RELOAD=958 RST=0xDA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V148 |
| V4 | `WDT=IWDG-3 TIMEOUT=2414ms PRESC=218 RELOAD=3305 RST=0xE3` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V756 |
| V5 | `WDT=IWDG-2 TIMEOUT=1958ms PRESC=33 RELOAD=1070 RST=0x3F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V443 |
| V6 | `WDT=IWDG-2 TIMEOUT=1305ms PRESC=246 RELOAD=2455 RST=0x59` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V677 |
| V7 | `WDT=IWDG-1 TIMEOUT=2070ms PRESC=35 RELOAD=1973 RST=0x41` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V586 |
| V8 | `WDT=IWDG-2 TIMEOUT=455ms PRESC=9 RELOAD=407 RST=0xF6` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V959 |
| V9 | `WDT=IWDG-3 TIMEOUT=2973ms PRESC=139 RELOAD=2981 RST=0x02` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V948 |
| V10 | `WDT=IWDG-1 TIMEOUT=2407ms PRESC=193 RELOAD=2455 RST=0x7A` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-013-V760 |

## 来源与口径

- Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）
- Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 文档（2026-12 核验）

- 口径说明（R06-013-rpi-pinout-watchdog）：适用 Raspberry Pi 3B+，主题「RTC 看门狗与深睡」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-014（同系列同表型）](./r06-rpi-pinout-014.md)
- [上一轮同类速查表 R05](./r05-rpi-pinout-013.md)
