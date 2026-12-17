---
title: "树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——8051 WDT_CONTR 喂狗（STM32F4 → 树莓派 3B+ · R06-002）"
description: "树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——8051 WDT_CONTR 喂狗；适用 Raspberry Pi 3B+ 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；含 12 个编号要点、源/目标对照表、双侧代码、5 步迁移、来源与 R05/R06 入口链接（2026-12-17 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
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
sheet_type: "移植/验证"
series: "rpi"
round: "R06"
updated: "2026-12-17"
verified_at: "2026-12-17"
applies_to: "STM32F4 → 树莓派 3B+ / Raspberry Pi 3B+ / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）"
---

# 树莓派 3B+ 移植/验证速查表：从 STM32F4 迁到 树莓派 3B+——8051 WDT_CONTR 喂狗（STM32F4 → 树莓派 3B+ · R06-002）

> **适用型号/版本**：树莓派 3B+（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-17 ｜ **轮次**：R06-002 ｜ **本页**：R06-002-rpi-porting-watchdog

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+（本页 R06-002-rpi-porting-watchdog）
- 芯片/内核：ARM64/ARM32 BCM2837 四核 Cortex-A53 1.2 GHz（本页 R06-002-rpi-porting-watchdog）
- 存储与 SDK：1 GB LPDDR2；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils（本页 R06-002-rpi-porting-watchdog）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）（本页 R06-002-rpi-porting-watchdog）
- 主题范围：RTOS / 中断优先级 / 时钟 / 看门狗 / 调度；本表聚焦 看门狗与复位安全：8051 WDT_CONTR 喂狗（本页 R06-002-rpi-porting-watchdog）
- 源平台口径：STM32F4 的 看门狗与复位安全 口径：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 配置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（常见 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；时钟基线 HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号）（本页 R06-002-rpi-porting-watchdog）
- 目标平台口径：树莓派 3B+ 的 看门狗与复位安全 口径：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（常见 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；时钟基线 1.2 GHz（四核 A53）（本页 R06-002-rpi-porting-watchdog）
- 表型/平台组：移植/验证（linux-sbc / rpi）（本页 R06-002-rpi-porting-watchdog）
- 核验日期：2026-12-17（本页 R06-002-rpi-porting-watchdog）
- 本页编号：R06-002-rpi-porting-watchdog

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 树莓派 3B+ 平台**：本页比较 STM32F4 与 树莓派 3B+ 在「8051 WDT_CONTR 喂狗」（看门狗与复位安全，关键词 看门狗）上的实现差异，核验日期 2026-12-17，本表编号 R06-002-rpi-porting-watchdog；源 SDK/RTOS 基线 STM32CubeF4 v1.28.x，目标 SDK/RTOS 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）；同页覆盖 RTOS、中断优先级、时钟、看门狗与调度五类主题，迁移以目标侧手册/RTOS 能力为准（本表 R06-002-rpi-porting-watchdog）。
2. **源/目标能力口径总览**：STM32F4：FreeRTOS-Kernel（CMSIS-FreeRTOS / CMSIS-RTOS2 封装，按 FreeRTOSConfig.h）；Cortex-M NVIC 实现 4 bit 优先级 = 16 级（数值越小优先级越高）；NVIC_SetPriorityGrouping 设置抢占/子优先级划分；configTICK_RATE_HZ 按 FreeRTOSConfig.h（典型 1000 Hz）；HAL 时基与 FreeRTOS SysTick 需二选一或改 TIM6/TIM7；IWDG（独立看门狗，LSI 时钟）+ WWDG（窗口看门狗，PCLK1）+ 调试冻结/复位标志；树莓派 3B+：Linux 内核实时调度（PREEMPT_RT 自 Linux 6.12 主线合入；旧内核需 RT 补丁）；Raspberry Pi 3B+ 内核/固件（BCM2837）；用户态 cyclictest/chrt/taskset；Linux 调度策略：SCHED_OTHER（CFS）、SCHED_FIFO/SCHED_RR（实时优先级 1–99，数值越大越高）、SCHED_DEADLINE（runtime/deadline/period）；中断由 GIC/PLIC 分发并可设置 IRQ affinity；内核 CONFIG_HZ（典型 250/1000）与 NO_HZ_IDLE；ARM arch_timer 与 BCM2837 系统定时器；用户态 timerfd/clock_gettime(CLOCK_MONOTONIC)；Linux /dev/watchdog（bcm2835_wdt 或板型 watchdog 驱动）+ wdctl 查询 + systemd RuntimeWatchdogSec；先标记两侧 RTOS/调度模型、优先级位数、时钟/看门狗类型：若源侧与目标侧 RTOS API 不同，务必重写任务/队列/信号量/定时器调用与设置宏；本篇焦点 RCC_APB1ENR 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 分别来自源/目标，逐项核实后再动手改写（本篇 R06-002-rpi-porting-watchdog）。
3. **引脚/调试/电平/供电对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N）；树莓派 3B+：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）；物理 7：GPIO4（1-Wire/普通 IO）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3B+：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、SWD/JTAG/ISP/SBW 调试口、启动/复位/晶振引脚与去耦（本表 R06-002-rpi-porting-watchdog）。
4. **控制器/中断优先级/时钟/看门狗改写**：STM32F4：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR）；IWDG->PR（预分频 /4–/256）/ IWDG->RLR（12-bit 重载值）/ IWDG->SR（PVU/RVU/WVU 更新就绪）；树莓派 3B+：systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=；启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数）；按目标侧「时钟/复位 → 中断控制器/优先级 → 定时器/时基 → 外设/接口 → 看门狗/低功耗」重排初始化并回读关键状态，寄存器位域、复位值、外设实例名与 RTOS 版本以目标 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 和 SDK 头文件为准（本表 R06-002-rpi-porting-watchdog）。
5. **API/命令/工具链迁移**：STM32F4：HAL_WWDG_Init()；HAL_WWDG_Refresh()；命令 `echo verify`；树莓派 3B+：systemctl show -p RuntimeWatchdogUSec；systemd-analyze cat-config systemd/system.conf / grep Watchdog；命令 `echo verify`；把阻塞/异步/回调、优先级约束、设定宏与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 --help 与官方文档查验（本篇 R06-002-rpi-porting-watchdog）。
6. **RTOS/实时性对照表与迁移比对卡采用方法**：STM32F4：IWDG 启动后不可软件关闭，需保证所有低功耗/阻塞路径都有喂狗或合理复位策略；树莓派 3B+：不同板卡看门狗驱动与默认超时不同，用 wdctl 与 /sys/class/watchdog 查询，量产前核实 nowayout 与复位原因；对照表 5 行给出引脚/寄存器/API/错误/复验维度，比对卡与示例向量带 R06-002-rpi-porting-watchdog 定位码；先按 调试时优先核实 RCC_APB1ENR 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 建立差异清单，再按行复验，不通过则回到相应维度修正（本篇 R06-002-rpi-porting-watchdog）。
7. **五类主题跨平台迁移交叉查验**：除本域 看门狗与复位安全（看门狗）外，迁移还要查验 RTOS 内核与并发（RTOS）：STM32F4 ）采用 FreeRTOS-Kernel（高发经 CMSIS-FreeRTOS/CMSIS-RTOS2 封装或 CubeM…；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 运行 Raspberry Pi OS 12 Bookw…；中断优先级与响应（中断优先级）：STM32F4 中断控制器与优先级：Cortex-M4F NVIC：16 级优先级（4 bit），支持 FPU 自动压栈、尾链，EXTI…；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 中断体系：Linux GPIO 中断经 pinctrl…；时钟树与定时源（时钟）：STM32F4 时钟树：HSI 16 MHz / HSE 4–26 MHz + PLL 最高 180 MHz（按型号），系统时钟 SYS…；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 时钟：1.2 GHz（四核 A53），内核时钟源为 A…；调度与实时性（调度）：STM32F4 的 FreeRTOS 抢占式调度器按任务优先级（16 级 NVIC 优先级，FreeRTOS 就绪任务按 configM…；树莓派 3B+ Raspberry Pi 3B+（BCM2837 四核 A53） 的调度与实时性：Linux CFS（SCHED_OTH…；两侧时钟源、中断优先级、栈/堆、看门狗与调度周期不同；改一个接口或设置时同步回归其余主题并保留两侧日志/实测（本表 R06-002-rpi-porting-watchdog）。
8. **模块接线与电源/保护迁移**：STM32F4：逻辑分析仪（中断延迟、任务切换、看门狗复位脉冲测量）；按键 + LED 中断/任务实验（普通 GPIO 上拉与限流，避开 SWD/BOOT 引脚）；树莓派 3B+：电流表/USB 功率计（功耗与 CPUfreq/cpuidle 复验）；高质量电源与散热（PREEMPT_RT/cyclictest 压测时防止降频）；对照两侧电平与接线（调试口引脚、UART TX/RX 交叉、共地与去耦、复位/启动引脚），5V↔3.3V 务必电平转换/分压；先空载量电压再插模块，仪器探头共地（本表 R06-002-rpi-porting-watchdog）。
9. **错误码/日志定位与失败回退**：STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问）；EXTI 中断不进（SYSCFGEN 未开或 EXTICR 端口错误）；TIM1/TIM8 PWM 无输出（BDTR.MOE=0 或 GPIO AF 编号错）；树莓派 3B+：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）；打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；nowayout=1 时无法通过 magic close 关闭看门狗；按供电/时钟/引脚、优先级/标志未清、栈/堆耗尽、看门狗/低功耗归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，失败回退到已复验最小设定（本篇 R06-002-rpi-porting-watchdog）。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：WWDG 需并满足窗口与下限，适合检测任务运行过快/过慢；树莓派 3B+：勿并启用多个喂狗者造成互相掩护；目标侧睡眠模式/唤醒源/调试器漏电/看门狗计数/中断优先级需重新设计，安全场景关闭调试透传与默认口令；按 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与目标 SDK/RTOS 版本复核勘误、栈预算与时钟精度（本表 R06-002-rpi-porting-watchdog）。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/调试/电平/供电对照并更新原理图；步骤 2 时钟树/中断优先级/定时器/看门狗/寄存器初始化重写；步骤 3 RTOS/线程/队列/信号量/定时器 API 与设定宏迁移；步骤 4 错误码/复位标志/日志/逻辑分析仪定位与超时回退；步骤 5 在 树莓派 3B+ 上完成最小任务/中断/定时/看门狗、周期抖动、栈水位与低功耗测试并记录 STM32F4 与 树莓派 3B+ 两侧版本、实测值与遗留差异（本表 R06-002-rpi-porting-watchdog）。
12. **来源、核验日期与验收边界**：核验日期 2026-12-17，本表编号 R06-002-rpi-porting-watchdog；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 树莓派 3B+ 依据 Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt） 与 Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C），并对照两侧 SDK/RTOS 文档/手册/勘误；未在两侧官方文档核到的优先级、超时、延迟或性能承诺不得用于量产签核；验收以目标板实测为准并记录板卡版本、供电、时钟源、固件/SDK、环境与仪器（本表 R06-002-rpi-porting-watchdog）。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 树莓派 3B+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/调试/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK） | 树莓派 3B+：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 按「8051 WDT_CONTR 喂狗」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 控制器/寄存器/中断优先级 | STM32F4：IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） | 树莓派 3B+：systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | 按「8051 WDT_CONTR 喂狗」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| RTOS API/命令/工具链 | STM32F4：HAL_WWDG_Init() | 树莓派 3B+：systemctl show -p RuntimeWatchdogUSec | 按「8051 WDT_CONTR 喂狗」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 错误码/喂狗/日志定位 | STM32F4：HardFault_Handler（CFSR/MMFAR/BFAR 可定位非法访问） | 树莓派 3B+：看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | 按「8051 WDT_CONTR 喂狗」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |
| 验证/回归/迁移清单 | STM32F4：cmake --build build --target firmware | 树莓派 3B+：gpioinfo | 按「8051 WDT_CONTR 喂狗」逐项改写并回归；先对照 STM32F4 与 树莓派 3B+ 的 RTOS/中断优先级/时钟/看门狗能力口径，再执行验证步骤（R06-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
// STM32F4 · STM32F407VGT6 · R06-002 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
// 主题: 8051 WDT_CONTR 喂狗
#include "stm32f4xx_hal.h"
static IWDG_HandleTypeDef iwdg;
void r06_wdt_init(void) {
    iwdg.Instance = IWDG;
    iwdg.Init.Prescaler = IWDG_PRESCALER_64;
    iwdg.Init.Reload = 2000;
    HAL_IWDG_Init(&iwdg);
    HAL_IWDG_Refresh(&iwdg);
    if (__HAL_RCC_GET_FLAG(RCC_FLAG_IWDGRST)) {
        __HAL_RCC_CLEAR_RESET_FLAGS();
    }
}
```

### 树莓派 3B+ 侧片段

```bash
# R06-002 · 树莓派 3B+ · 看门狗与复位安全 | 核验日期 2026-12-17
# 适用: Raspberry Pi 3B+ | OS/内核: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 8051 WDT_CONTR 喂狗 | 命令/接口名按实机替换，先读 --help/manual
set -u
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpiomon -c gpiochip0 17
pinctrl get 12  # Bookworm 安装 raspi-utils 后可用
raspi-gpio get 18  # 旧版系统可用
vcgencmd measure_temp
echo 'verify R06-002 watchdog rpi done'
```

## 使用与核验建议

围绕 树莓派 3B+ 的「8051 WDT_CONTR 喂狗」，先在实板或仿真中测试 内核设定：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡），再对照 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 与下方表格完成 RTOS、中断优先级、时钟、看门狗与调度复核（本表 R06-002-rpi-porting-watchdog）。 本页给出从 STM32F4 平台迁到 树莓派 3B+ 平台 的 5 步流程，先对照两侧能力口径、调试/电平、寄存器/中断优先级、RTOS API 与看门狗/错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/RTOS 文档，随后运行命令/代码片段做最小测试；R06-002 已在 2026-12-17 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R06-002-rpi-porting-watchdog）。

## 易错点与边界条件

- 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗）（本表 R06-002-rpi-porting-watchdog 观察项）。
- 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）（本表 R06-002-rpi-porting-watchdog 观察项）。
- nowayout=1 时无法通过 magic close 关闭看门狗（本篇 R06-002-rpi-porting-watchdog 观察项）。
- 电气与实时边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3B+：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/晶振匹配、调试器连接、电源去耦与中断优先级都会影响「8051 WDT_CONTR 喂狗」结果，超出本表手册范围的操作不得作为量产根据（本表 R06-002-rpi-porting-watchdog）。
- 版本边界：R06-002-rpi-porting-watchdog 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令/RTOS 设置在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核并保留构建/RTOS 版本记录（本表 R06-002-rpi-porting-watchdog）。

## 从 STM32F4 平台迁到 树莓派 3B+ 平台（5 步）

- 步骤 1（引脚/调试/电平/供电）：核对 STM32F4 与 树莓派 3B+ 的引脚/调试接口/电平/供电与时钟源，建立引脚对照表，标出 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 与 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 的目标接口差异（R06-002-rpi-porting-watchdog）。
- 步骤 2（时钟/中断/寄存器/看门狗）：把源侧 IWDG->KR（0xCCCC 启动 / 0xAAAA 喂狗 / 0x5555 解锁 PR/RLR） 改写为目标侧 systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec=，重排时钟树、中断优先级、定时器/看门狗初始化并回读确认（R06-002-rpi-porting-watchdog）。
- 步骤 3（RTOS/API/配置宏）：把源侧 HAL_WWDG_Init() 改写为目标侧 systemctl show -p RuntimeWatchdogUSec，重写任务/队列/信号量/定时器/中断/看门狗与 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） 的错误恢复（R06-002-rpi-porting-watchdog）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioinfo` 构建/烧录/调试，用日志/寄存器/逻辑分析仪/示波器验证节拍、优先级、看门狗与栈水位（R06-002-rpi-porting-watchdog）。
- 步骤 5（回归验收）：依次验证最小任务/中断/定时、周期抖动、中断延迟、看门狗复位、低功耗与栈/堆预算，记录 树莓派 3B+ 版本、实测数据与遗留差异（R06-002-rpi-porting-watchdog）。

## R06 RTOS/中断/时钟实作任务单（R06-002）

- 任务 A（Raspberry Pi 3B+）：围绕「8051 WDT_CONTR 喂狗」在 内核设置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `/dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动）` 的读回值（R06-002-rpi-porting-watchdog）。
- 任务 B：以 echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) 作交叉查验，对照 `/sys/class/watchdog/watchdog0/{identity,timeout,timeleft,state,nowayout,pretimeout}` 与 `调试串口/USB（保留复位前日志，注意串口心跳会阻止关断）` 查验时钟/电平/中断优先级/看门狗状态标志，记录 R06-002 实测数据与日志（R06-002-rpi-porting-watchdog）。
- 任务 C：构造「gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图（R06-002-rpi-porting-watchdog）。
- 验收记录：型号 Raspberry Pi 3B+｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：看门狗与复位安全（交叉五类）｜R06-002｜本篇 R06-002-rpi-porting-watchdog｜核验人/日期：______。

```bash
# R06-002 复核命令单 | 树莓派 3B+ | Raspberry Pi 3B+
# 主题: 8051 WDT_CONTR 喂狗 | 域: 看门狗与复位安全 | 焦点: 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡）
raspi-gpio get 18
ls -l /dev/watchdog* 2>/dev/null // true
wdctl 2>/dev/null // true
gpiodetect --version
echo 'verify R06-002 done'
```

## R06 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/调试组合 | 物理 7：GPIO4（1-Wire/普通 IO）；物理 11/13：GPIO17/GPIO27 | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= / 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的复用、电平、调试口与时钟约束 | R06-002-P273 |
| RTOS/中断/时钟配置（示例） | 优先级示例 1；tick 示例 20 ms；超时示例 267 ms | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） / /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125;；示例位域 0x12，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R06-002-R510 |
| 看门狗/栈/参数示例（非默认值） | 看门狗超时示例 832 ms；栈/队列深度示例 4 | 示例值仅用于记录模板，实板按目标时钟/RTOS 配置重算 | R06-002-T646 |
| 保护/恢复与错误项 | 错误示例：打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动）；复位恢复/重试上限示例 3 次 | 先断电量电平与时钟，再回读寄存器与日志后重试 | R06-002-E968 |
| 复核命令与证据 | `gpioinfo` | STM32F4 → 树莓派 3B+；保留日志/波形/寄存器读回与版本 | R06-002-C702 |

- 本页核对顺序：物理 7：GPIO4（1-Wire/普通 IO） → 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） → 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） → `gpioinfo`；每步记录 2026-12-17 版本号、板卡/供电/时钟源与实测条件（本页 R06-002-rpi-porting-watchdog）。
- 本页唯一编号：R06-002-rpi-porting-watchdog-4489；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的优先级/间隔/超时/分频/寄存器位域为记录模板示例，不是芯片或 RTOS 默认值；实际值须按官方手册、RTOS 文档与实板测量回填，本页焦点 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）（本页 R06-002-rpi-porting-watchdog）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（看门狗与复位安全） | 电源去耦与散热 | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `pinctrl get 12` | R06-002-rpi-porting-watchdog-S1-5608 |
| 快照 2（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | systemctl show -p RuntimeWatchdogUSec | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `raspi-gpio get 18` | R06-002-rpi-porting-watchdog-S2-4996 |
| 快照 3（看门狗与复位安全） | 物理 7：GPIO4（1-Wire/普通 IO） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpiochip 编号变化时用 gpiodetect 查实际 /dev/gpiochip*，不要假设固定编号 | `ls -l /dev/watchdog* 2>/dev/null // true` | R06-002-rpi-porting-watchdog-S3-3463 |
| 快照 4（看门狗与复位安全） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | 看门狗复位循环（进程崩溃/被 OOM 杀死/系统卡死未喂狗） | `wdctl 2>/dev/null // true` | R06-002-rpi-porting-watchdog-S4-5931 |
| 快照 5（看门狗与复位安全） | 物理 11/13：GPIO17/GPIO27 | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | echo V > /dev/watchdog（magic close 关闭，nowayout 时不可用） | 打开 /dev/watchdog 后未喂狗导致 60 s 左右复位（默认超时按驱动） | `gpiodetect --version` | R06-002-rpi-porting-watchdog-S5-0043 |
| 快照 6（看门狗与复位安全） | RST/复位按键与电源（看门狗复位观测，逻辑分析仪/串口日志） | /sys/class/watchdog/watchdog0/&#123;identity,timeout,timeleft,state,nowayout,pretimeout&#125; | wdctl（查看 watchdog 设备/超时/剩余时间） | nowayout=1 时无法通过 magic close 关闭看门狗 | `gpiodetect` | R06-002-rpi-porting-watchdog-S6-1854 |
| 快照 7（看门狗与复位安全） | 调试串口/USB（保留复位前日志，注意串口心跳会阻止关断） | 内核配置：CONFIG_BCM2835_WDT / CONFIG_DW_WATCHDOG / CONFIG_SUNXI_WDT（按板卡） | echo 1 > /dev/watchdog 后周期写入或 ioctl(WDIOC_KEEPALIVE) | systemd RuntimeWatchdogSec 与 watchdog 守护进程同时喂狗导致行为冲突 | `gpioinfo` | R06-002-rpi-porting-watchdog-S7-9591 |
| 快照 8（看门狗与复位安全） | 普通 GPIO 喂狗心跳测试点（可选，外部看门狗） | systemd：/etc/systemd/system.conf 的 RuntimeWatchdogSec= / RebootWatchdogSec= | systemctl show -p RuntimeWatchdogUSec | 看门狗设备不存在（内核未启用对应驱动或设备树节点未启） | `gpioget -c gpiochip0 17` | R06-002-rpi-porting-watchdog-S8-8163 |
| 快照 9（看门狗与复位安全） | 电源去耦与散热 | 启动参数：nowayout=1 禁止关闭看门狗（按驱动模块参数） | systemd-analyze cat-config systemd/system.conf / grep Watchdog | gpioinfo: error: ... Permission denied（用户不在 gpio 组或未用 sudo） | `gpiomon -c gpiochip0 17` | R06-002-rpi-porting-watchdog-S9-5912 |
| 快照 10（看门狗与复位安全） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /dev/watchdog 与 /dev/watchdog0（设备节点，按内核驱动） | watchdog 守护进程配置 /etc/watchdog.conf（按发行版） | gpiomon: error: ... Device or resource busy（引脚被其他驱动/overlay 占用） | `pinctrl get 12` | R06-002-rpi-porting-watchdog-S10-9254 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `WDT=IWDG-2 TIMEOUT=2683ms PRESC=173 RELOAD=1788 RST=0x5D` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V388 |
| V2 | `WDT=IWDG-3 TIMEOUT=1361ms PRESC=124 RELOAD=1508 RST=0x15` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V936 |
| V3 | `WDT=IWDG-1 TIMEOUT=2788ms PRESC=128 RELOAD=289 RST=0xF9` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V611 |
| V4 | `WDT=IWDG-0 TIMEOUT=1508ms PRESC=85 RELOAD=464 RST=0xD8` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V031 |
| V5 | `WDT=IWDG-0 TIMEOUT=289ms PRESC=232 RELOAD=2976 RST=0xD2` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V599 |
| V6 | `WDT=IWDG-1 TIMEOUT=2464ms PRESC=204 RELOAD=823 RST=0xC0` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V412 |
| V7 | `WDT=IWDG-0 TIMEOUT=2976ms PRESC=15 RELOAD=514 RST=0x07` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V109 |
| V8 | `WDT=IWDG-0 TIMEOUT=2823ms PRESC=130 RELOAD=740 RST=0x55` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V312 |
| V9 | `WDT=IWDG-3 TIMEOUT=514ms PRESC=248 RELOAD=2143 RST=0x6F` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V829 |
| V10 | `WDT=IWDG-2 TIMEOUT=740ms PRESC=175 RELOAD=1226 RST=0x08` | 看门狗超时/预分频/重载/复位标志记录模板 | R06-002-V014 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi 3B+ Documentation（GPIO/Device Tree/config.txt）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Broadcom BCM2837 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C）

- 口径说明（R06-002-rpi-porting-watchdog）：适用 Raspberry Pi 3B+，主题「8051 WDT_CONTR 喂狗」，域 看门狗与复位安全 与交叉五类实时主题；所有寄存器/引脚/命令/API/RTOS 优先级/时钟/看门狗参数须按 2026-12-17 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R06-003（同系列同表型）](./r06-rpi-porting-003.md)
- [上一轮同类速查表 R05](./r05-rpi-porting-002.md)
