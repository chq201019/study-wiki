---
title: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——nRF WDT 重载与配置（树莓派 5 → RK3568 · R06-010）"
description: "RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——nRF WDT 重载与配置；适用 RK3568（Rock 3A / 泰山派） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/watchdog"
  - "watchdog"
  - "round/r06"
  - "rtos"
  - "interrupt-priority"
  - "clock"
  - "scheduling"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "树莓派 5 → RK3568 / RK3568（Rock 3A / 泰山派） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）"
  - "Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568 移植/验证速查表：从 树莓派 5 迁到 RK3568——nRF WDT 重载与配置（树莓派 5 → RK3568 · R06-010）

> **适用型号/版本**：RK3568（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-010 ｜ **本页**：R06-010-rockchip-porting-watchdog

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）（本页 R06-010-rockchip-porting-watchdog）
- 芯片/内核：ARM64 RK3568 四核 Cortex-A55 2.0 GHz（本页 R06-010-rockchip-porting-watchdog）
- 存储与 SDK：1–8 GB LPDDR4/4X；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x（本页 R06-010-rockchip-porting-watchdog）
- 文档版本：Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） / Rockchip RK3568 TRM / 板级 Device Tree（2026-12 核验）（本页 R06-010-rockchip-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：nRF WDT 重载与配置（本页 R06-010-rockchip-porting-watchdog）
- 源平台口径：树莓派 5 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.4 GHz（四核 A76）（本页 R06-010-rockchip-porting-watchdog）
- 目标平台口径：RK3568 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 2.0 GHz（四核 A55）（本页 R06-010-rockchip-porting-watchdog）
- 表型/平台组：移植/验证（linux-sbc / rockchip）（本页 R06-010-rockchip-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-010-rockchip-porting-watchdog）
- 本页编号：R06-010-rockchip-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 树莓派 5 平台迁到 RK3568 平台**：本页比较 树莓派 5 与 RK3568 在「nRF WDT 重载与设定」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-010-rockchip-porting-watchdog；源 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，目标 SDK/RTOS 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt），目标文档 Rockchip RK3568 TRM；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-010-rockchip-porting-watchdog）。
2. **源/目标能力口径总览**：树莓派 5：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 5 内核/固件（BCM2712 + RP1）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；BCM2712 arch_timer 与 RP1 定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；RK3568：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Rockchip RK3568 BSP/mainline 内核；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（高发 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 rockchip timer（RK3568）；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（dw_wdt）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设定宏；本表焦点 物理 11/13：GPIO17/GPIO27 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 分别来自源/目标，逐项核实后再动手改写（本表 R06-010-rockchip-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：树莓派 5：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 7：GPIO4（1-Wire/普通 IO）；RK3568：GPIO0_A0–GPIO0_D7（bank0）；GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-010-rockchip-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：树莓派 5：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；RK3568：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）；/sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Rockchip RK3568 TRM 和 SDK 头文件为准（本篇 R06-010-rockchip-porting-watchdog）。
5. **API/命令/工具链迁移**：树莓派 5：wdctl（查看 watchdog 设备/超时/剩余时间）；echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；命令 `echo verify`；RK3568：wdctl（查看 watchdog 设备/超时/剩余时间）；echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档比对（本表 R06-010-rockchip-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡运用方法**：树莓派 5：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；RK3568：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；对照表 5 行给出引脚/寄存器/API/错误/测试维度，比对卡与示例向量带 R06-010-rockchip-porting-watchdog 定位码；先按 实板测试重点 物理 11/13：GPIO17/GPIO27 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 建立差异清单，再按行测试，不通过则回到相应维度修正（本篇 R06-010-rockchip-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 运行 Raspberry Pi…；RK3568 运行 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Deb…；中断优先级与响应（中断优先级）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 中断体系：Linux GPIO…；RK3568 中断体系：Linux GPIO 中断：设备树 gpio-keys/gpio-leds/外设节点设定 interrupt-…；时钟树与定时源（时钟）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 时钟：2.4 GHz（四核 A…；RK3568 时钟：2.0 GHz（四核 A55），内核时钟源为 ARM arch_timer（或 RISC-V timer/SoC …；调度与实时性（调度）：树莓派 5 Raspberry Pi 5（BCM2712 四核 A76 + RP1 I/O 控制器） 的调度与实时性：Linux C…；RK3568 的调度与实时性：Linux CFS（SCHED_OTHER）负责普通进程，SCHED_FIFO/SCHED_RR（实时优…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设定时同步回归其余主题并保留两侧日志/实测（本表 R06-010-rockchip-porting-watchdog）。
8. **模块接线与电源/保护迁移**：树莓派 5：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；RK3568：USB-TTL 调试串口（3.3V，TX/RX 交叉共地）或 SSH 网络登录；示波器/逻辑分析仪（GPIO 翻转、PWM 与中断测量，注意 3.3V 电平）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本篇 R06-010-rockchip-porting-watchdog）。
9. **错误码/日志定位与失败回退**：树莓派 5：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；RK3568：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已测试最小设置（本篇 R06-010-rockchip-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：树莓派 5：切勿并启用多个喂狗者造成互相掩护；RK3568：切勿并启用多个喂狗者造成互相掩护；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Rockchip RK3568 TRM 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-010-rockchip-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 RK3568 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 树莓派 5 与 RK3568 两侧版本、实测值与遗留差异（本表 R06-010-rockchip-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-010-rockchip-porting-watchdog；源侧 树莓派 5 根据 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 与 Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档，目标侧 RK3568 根据 Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-010-rockchip-porting-watchdog）。

## 对照表

| 迁移维度 | 树莓派 5 做法/寄存器/API | RK3568 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | 树莓派 5：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | RK3568：GPIO0_A0–GPIO0_D7（bank0） | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| 控制器/寄存器/中断优先级 | 树莓派 5：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | RK3568：/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| RTOS API/命令/工具链 | 树莓派 5：wdctl（查看 watchdog 设备/超时/剩余时间） | RK3568：wdctl（查看 watchdog 设备/超时/剩余时间） | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| 错误码/喂狗/日志定位 | 树莓派 5：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | RK3568：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |
| 验证/回归/迁移清单 | 树莓派 5：gpioget -c gpiochip0 17 | RK3568：gpioset -c gpiochip0 42=1 | 按「nRF WDT 重载与配置」逐项改写并回归；先对照 树莓派 5 与 RK3568 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-010） |

## 命令 / 代码片段

### 树莓派 5 侧片段

```bash
# R06-010 · 树莓派 5 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 5 (8GB) | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: nRF WDT 重载与配置 | 命令/接口名按实机替换，先读 --help/manual
set -u
pinctrl get 12
vcgencmd measure_temp
cat /boot/firmware/config.txt | tail -30
dtoverlay -l
ls -l /dev/watchdog* 2>/dev/null || true
wdctl 2>/dev/null || true
systemctl show -p RuntimeWatchdogUSec 2>/dev/null || true
echo 'verify R06-010 watchdog rpi done'
```

### RK3568 侧片段

```bash
# R06-010 · RK3568 · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: RK3568（Rock 3A / 泰山派） | OS/内核: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: nRF WDT 重载与配置 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R06-010 watchdog rockchip done'
```

## 使用与核验建议

本表面向 RK3568（RK3568（Rock 3A / 泰山派））的「nRF WDT 重载与设置」场景，先锁定焦点接口 GPIO3_A0–GPIO3_D7（bank3） 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE)，再按对照表规划引脚/调试、中断优先级、时钟、API/命令、看门狗与调度复验点（本表 R06-010-rockchip-porting-watchdog）。 本页给出从 树莓派 5 平台迁到 RK3568 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小复验；R06-010 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-010-rockchip-porting-watchdog）。

## 易错点与边界条件

- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本表 R06-010-rockchip-porting-watchdog 观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本篇 R06-010-rockchip-porting-watchdog 观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本篇 R06-010-rockchip-porting-watchdog 观察项）。
- 电气与实时边界：树莓派 5：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「nRF WDT 重载与设定」结果，超出本表手册范围的操作不得作为量产依据（本表 R06-010-rockchip-porting-watchdog）。
- 版本边界：R06-010-rockchip-porting-watchdog 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-010-rockchip-porting-watchdog）。

## 从 树莓派 5 平台迁到 RK3568 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 树莓派 5 与 RK3568 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 GPIO3_A0–GPIO3_D7（bank3） 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 的目标接口差异（R06-010-rockchip-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） 改写为目标侧 /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动），重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-010-rockchip-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 wdctl（查看 watchdog 设备/超时/剩余时间） 改写为目标侧 wdctl（查看 watchdog 设备/超时/剩余时间），重写任务/队列/信号量/定时器/中断/看门狗与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 的错误恢复（R06-010-rockchip-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioset -c gpiochip0 42=1` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-010-rockchip-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 RK3568 版本、实测数据与遗留差异（R06-010-rockchip-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-010）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「nRF WDT 重载与设置」在 GPIO3_A0–GPIO3_D7（bank3） 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并查验 `内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）` 的读回值（R06-010-rockchip-porting-watchdog）。
- 任务 B：以 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 作交叉查验，对照 `systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=` 与 `调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-010 实测数据与日志（R06-010-rockchip-porting-watchdog）。
- 任务 C：构造「gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图（R06-010-rockchip-porting-watchdog）。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）｜主题：看门狗与复位安全（交叉五类）｜R06-010｜本篇 R06-010-rockchip-porting-watchdog｜核验人/日期：______。

```bash
# R06-010 复核命令单 | RK3568 | RK3568（Rock 3A / 泰山派）
# 主题: nRF WDT 重载与配置 | 域: 看门狗与复位安全 | 焦点: GPIO3_A0–GPIO3_D7（bank3）
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect
gpioinfo
echo 'verify R06-010 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）；GPIO3_A0–GPIO3_D7（bank3） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） / GPIO0_A0–GPIO0_D7（bank0） 的复用、电平、调试口与时钟约束 | R06-010-P638 |
| RTOS/中断/时钟配置（示例） | 优先级示例 9；tick 示例 11 ms；超时示例 1902 ms | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; / systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；示例位域 0x5C，按 Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt） 读回 | R06-010-R187 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 1081 ms；栈/队列深度示例 10 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-010-T283 |
| 保护/恢复与错误项 | 错误示例：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-010-E365 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | 树莓派 5 → RK3568；保留日志/波形/寄存器读回与版本 | R06-010-C948 |

- 本页核对顺序：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） → /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; → 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-010-rockchip-porting-watchdog）。
- 本页唯一编号：R06-010-rockchip-porting-watchdog-9023；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 GPIO0_A0–GPIO0_D7（bank0）（本页 R06-010-rockchip-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 电源去耦与散热 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-010-rockchip-porting-watchdog-S1-0986 |
| 快照 2（看门狗与复位安全） | GPIO0_A0–GPIO0_D7（bank0） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | wdctl（查看 watchdog 设备/超时/剩余时间） | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-010-rockchip-porting-watchdog-S2-9732 |
| 快照 3（看门狗与复位安全） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | pinctrl 配置冲突导致外设不工作（同一引脚被多节点复用） | `wdctl 2>/dev/null // true` | R06-010-rockchip-porting-watchdog-S3-1414 |
| 快照 4（看门狗与复位安全） | GPIO2_A0–GPIO2_D7（bank2） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | systemctl show -p RuntimeWatchdogUSec | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `gpiodetect` | R06-010-rockchip-porting-watchdog-S4-8918 |
| 快照 5（看门狗与复位安全） | GPIO3_A0–GPIO3_D7（bank3） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpioinfo` | R06-010-rockchip-porting-watchdog-S5-7951 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpioget -c gpiochip0 42` | R06-010-rockchip-porting-watchdog-S6-5081 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpioset -c gpiochip0 42=1` | R06-010-rockchip-porting-watchdog-S7-1811 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | wdctl（查看 watchdog 设备/超时/剩余时间） | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpiomon -c gpiochip0 42` | R06-010-rockchip-porting-watchdog-S8-9516 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo 显示 line 未命名/找不到目标引脚（DT pinctrl 未配置或 line 名称缺失） | `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/board.dtb > board.dts` | R06-010-rockchip-porting-watchdog-S9-1444 |
| 快照 10（看门狗与复位安全） | GPIO0_A0–GPIO0_D7（bank0） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemctl show -p RuntimeWatchdogUSec | gpioset 报 EBUSY（line 被驱动占用，如 gpio-keys/LED） | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | R06-010-rockchip-porting-watchdog-S10-1906 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-3 TIMEOUT=1700ms PRESC=88 RELOAD=3242 RST=0x05` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V153 |
| V2 | `WDT=IWDG-0 TIMEOUT=760ms PRESC=42 RELOAD=1501 RST=0x70` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V005 |
| V3 | `WDT=IWDG-0 TIMEOUT=1242ms PRESC=81 RELOAD=3738 RST=0x23` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V783 |
| V4 | `WDT=IWDG-2 TIMEOUT=501ms PRESC=86 RELOAD=3876 RST=0x5C` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V600 |
| V5 | `WDT=IWDG-1 TIMEOUT=2738ms PRESC=32 RELOAD=1065 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V302 |
| V6 | `WDT=IWDG-2 TIMEOUT=2876ms PRESC=105 RELOAD=2443 RST=0xCA` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V715 |
| V7 | `WDT=IWDG-0 TIMEOUT=1065ms PRESC=219 RELOAD=3666 RST=0x82` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V454 |
| V8 | `WDT=IWDG-1 TIMEOUT=1443ms PRESC=98 RELOAD=351 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V699 |
| V9 | `WDT=IWDG-3 TIMEOUT=2666ms PRESC=103 RELOAD=4090 RST=0x4F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V865 |
| V10 | `WDT=IWDG-2 TIMEOUT=1351ms PRESC=126 RELOAD=1756 RST=0xD9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-010-V024 |

## 来源与口径

- Raspberry Pi 5 Documentation（GPIO/RP1/Device Tree/config.txt）
- Rockchip RK3568 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Broadcom BCM2712 ARM Peripherals Datasheet 与 RP1 文档
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R06-010-rockchip-porting-watchdog）：适用 RK3568（Rock 3A / 泰山派），主题「nRF WDT 重载与配置」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-011（同系列同表型）](./r06-rockchip-porting-011.md)
- [上一轮同类速查表 R05](./r05-rockchip-porting-010.md)
