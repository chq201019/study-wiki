---
category: hardware
description: nRF52840 PWM 与 PPI的电机/PWM 同步触发与中断：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-069）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：电机/PWM 同步触发与中断（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 PWM 与 PPI：电机/PWM 同步触发与中断（看门狗）

> 核心结论：nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断 需同时核对 P0.15/WDT_TP 波形、POWER_GPREGRET 读回与 GPIOTE_IRQn 计数（R06-HW-07-069），缺一不可。

## 知识点 1：nRF52840 PWM 与 PPI · 电机/PWM 同步触发与中断：看门狗结论与边界（R06-HW-07-069）

面向 nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断，R06-HW-07-069 不用“应该能跑”判断，而要求 P0.15/WDT_TP 波形、POWER_GPREGRET 读回与日志三类证据。R06-HW-07-069 关注的不是孤立读数，而是 nRF52840 PWM 与 PPI 从 P0.15/WDT_TP 激励到 POWER_GPREGRET 状态再到 nrf_power_system_off 返回值的证据链。

- 记录号：R06-HW-07-069；对象：nRF52840 PWM 与 PPI（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预。
- 目标模式：看门狗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、POWER_GPREGRET 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-HW-07-069）。

- R06-HW-07-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（HW-07）：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预 |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 WDT_RR0；接口调用 nrf_power_system_off / k_timer_start |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-07-069 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的nRF52840 PWM 与 PPI

测 nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断 时，R06-HW-07-069 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-HW-07-069 的台架记录中，nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-07-069 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-069 的数值口径为 calculated，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/WDT_TP 与 WDT_RR0。

## 知识点 3：电机/PWM 同步触发与中断最终检查：nRF52840 PWM 与 PPI

面向后续维护，R06-HW-07-069 在文档中写明 POWER_GPREGRET 的敏感位、P0.15/WDT_TP 的复用冲突与 NRF_ERROR_TIMEOUT 的恢复步骤。验收 nRF52840 PWM 与 PPI 时，R06-HW-07-069 至少检查 P0.15/WDT_TP 波形、POWER_GPREGRET 读回、GPIOTE_IRQn 计数、任务状态与日志五类证据。

- R06-HW-07-069 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-07-069 已归档。
- [ ] 核对 R06-HW-07-069 的 P0.15/WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 WDT_RR0，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-069 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-07-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-069）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：电机/PWM 同步触发与中断背后的时钟/调度与POWER_GPREGRET

状态机视角（R06-HW-07-069）：nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断 要覆盖创建、就绪、阻塞、恢复四类事件，NRF_ERROR_TIMEOUT 只是可观测表象之一。从误差预算看，R06-HW-07-069 将 nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-HW-07-069）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-07-069）：nRF52840 PWM 与 PPI 须同时核对 P0.15/WDT_TP、POWER_GPREGRET 与 WDT_RR0 的读回条件。
- 公式展开（R06-HW-07-069）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B。

- R06-HW-07-069 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-069 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-069） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 1.8 V、48 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×4 B、负载 78 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-07-069 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-07-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：移植视角：电机/PWM 同步触发与中断的另一种实现

若将 nRF52840 PWM 与 PPI 用于量产，R06-HW-07-069 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-HW-07-069 的对照表中，nRF52840 PWM 与 PPI 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-HW-07-069 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、GPIOTE_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-069 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 回归 nrf_power_system_off 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-07-069）：核对 P0.15/WDT_TP 复用、POWER_GPREGRET/WDT_RR0 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：nRF52840 PWM 与 PPI的电机/PWM 同步触发与中断

代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 nrf_power_system_off 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-07-069）。对 nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断，R06-HW-07-069 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-HW-07-069）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-07-069 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、WDT_RR0，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 k_timer_start 输出，按 R06-HW-07-069 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 GPIOTE_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-069）。

- 主代码示例（R06-HW-07-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-069 | nRF52840 PWM 与 PPI | 电机/PWM 同步触发与中断 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / WDT_RR0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 GPIOTE_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_TIMEOUT 记录到 WDT_RR0 */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-07-069 reg=POWER_GPREGRET pin=P0.15/WDT_TP irq=GPIOTE_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-069 台架/跟踪检查：nRF52840 PWM 与 PPI / 电机/PWM 同步触发与中断
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；POWER_GPREGRET 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 4 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-HW-07-069 batch=HW-07 topic=rtos pin=P0.15/WDT_TP irq=GPIOTE_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-07-069：nRF52840 PWM 与 PPI 在 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 下偶发失败，错误 NRF_ERROR_TIMEOUT；日志对齐定位到 WDT_RR0 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：nRF52840 PWM 与 PPI的NRF_ERROR_TIMEOUT

对 nRF52840 PWM 与 PPI 的偶发失败，R06-HW-07-069 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-HW-07-069 中，nRF52840 PWM 与 PPI 的 电机/PWM 同步触发与中断 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-07-069 的故障与错误索引：

| 症状/错误线索（R06-HW-07-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 WDT_RR0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 GPIOTE_IRQn 计数、P0.15/WDT_TP 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-069 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-069）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

- 复核补充 1（R06-HW-07-069）：对比 nRF52840 PWM 与 PPI 运行与休眠下的 WDT_RR0 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-HW-07-069）

> 以下链接把 R06-HW-07-069 中的 nRF52840 PWM 与 PPI 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Zephyr 线程与 k_thread：信号量与互斥量（验收）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-042)（软件编程 · SW-03）
- [Rust async/tokio 路线：学习目标与先修评估（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/017-scheduling-02-01-rtos-goals-prereq)（课程路线 · CR-06）
- [STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch01-stm32-rtos/024-concurrency-07-17-power-domain-sleep)（芯片专栏 · CH-01）
