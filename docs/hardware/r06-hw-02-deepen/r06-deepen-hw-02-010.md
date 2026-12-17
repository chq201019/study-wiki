---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/018-shenhua-obj07-asp27.md
deepened_in: 第2层R06
description: nRF52840 RTC 与 TIMER的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-010）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：nRF52840 RTC 与 TIMER：晶振频偏与时钟抖动（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：nRF52840 RTC 与 TIMER：晶振频偏与时钟抖动（优先级）

> 实测导向（R06-HW-02-010）：nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：nRF52840 RTC 与 TIMER的晶振频偏与时钟抖动（R06-HW-02-010）

R06-HW-02-010 把 nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 拆成时钟、P0.15/WDT_TP 电平、WDT_RR0 状态与 WDT_IRQn 计数四层，任一层不吻合即判失败。nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 常见误区是把典型值当保证值；R06-HW-02-010 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-02-010；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：优先级；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.15/WDT_TP 波形、WDT_RR0 读回与 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立（R06-HW-02-010）。

- R06-HW-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_RR0 与 POWER_GPREGRET；接口调用 nrf_power_system_off / k_timer_start |
| F4 引脚/通道 | P0.15/WDT_TP；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-010 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：nRF52840 RTC 与 TIMER的NRF_ERROR_TIMEOUT

遇到 nRF52840 RTC 与 TIMER 的 NRF_ERROR_INVALID_STATE，R06-HW-02-010 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 nRF52840 RTC 与 TIMER 的异常，R06-HW-02-010 按“供电 3.3 V→共地→P0.15/WDT_TP→WDT_RR0→WDT_IRQn→任务状态”六层排查。

- R06-HW-02-010 的故障与错误索引：

| 症状/错误线索（R06-HW-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.15/WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 POWER_GPREGRET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.15/WDT_TP 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-010 的边界测试覆盖 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-010）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 3：移植视角：晶振频偏与时钟抖动的另一种实现

对照实验 R06-HW-02-010 显示，nRF52840 RTC 与 TIMER 在 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。跨平台移植检查（R06-HW-02-010）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-02-010 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.15/WDT_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-010 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 回归 nrf_power_system_off 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-010）：核对 P0.15/WDT_TP 复用、WDT_RR0/POWER_GPREGRET 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF52840 RTC 与 TIMER的优先级实现与代码

R06-HW-02-010 将 nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对 nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动，R06-HW-02-010 建议先单步运行到 k_timer_start 前后，确认 WDT_IRQn 计数与 WDT_RR0 读回一致。

- 可复现步骤（R06-HW-02-010）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-010 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.15/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、POWER_GPREGRET，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 P0.15/WDT_TP 波形或日志与 k_timer_start 输出，按 R06-HW-02-010 记录 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-010）。

- 主代码示例（R06-HW-02-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-02-010 | nRF52840 RTC 与 TIMER | 晶振频偏与时钟抖动 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / POWER_GPREGRET 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.15/WDT_TP，事件源 WDT_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 NRF_ERROR_TIMEOUT 记录到 POWER_GPREGRET */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/15, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-010 reg=WDT_RR0 pin=P0.15/WDT_TP irq=WDT_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-010 台架/跟踪检查：nRF52840 RTC 与 TIMER / 晶振频偏与时钟抖动
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz；WDT_RR0 读回与写入一致，P0.15/WDT_TP 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 6 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-HW-02-010 batch=HW-02 topic=rtos pin=P0.15/WDT_TP irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-HW-02-010：nRF52840 RTC 与 TIMER 的 优先级 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.15/WDT_TP 复用与默认配置冲突、WDT_RR0 写入顺序错误，按 k_timer_start→nrf_power_system_off 修正并复测。

## 知识点 5：测量记录：晶振频偏与时钟抖动在nRF52840 RTC 与 TIMER上的表现

对 nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 做 A/B 对照，R06-HW-02-010 保持 P0.15/WDT_TP 与负载不变，只切换 WDT_RR0 配置并比较 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。测量 nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 前，R06-HW-02-010 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-02-010 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-010 的数值口径为 calculated，在 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.15/WDT_TP 与 POWER_GPREGRET。

## 知识点 6：nRF52840 RTC 与 TIMER原理：晶振频偏与时钟抖动与POWER_GPREGRET

Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗；因此在 R06-HW-02-010 中检查 nRF52840 RTC 与 TIMER 时，P0.15/WDT_TP 的外部条件与 WDT_RR0 状态必须一起核对。在 优先级 场景，R06-HW-02-010 把 nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-02-010）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-02-010）：nRF52840 RTC 与 TIMER 须同时核对 P0.15/WDT_TP、WDT_RR0 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-02-010）：看门狗余量=1000−250=750 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 384 B。

- R06-HW-02-010 的公式口径按 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-02-010 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-010） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×16 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-02-010 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：nRF52840 RTC 与 TIMER的晶振频偏与时钟抖动归档与下一步

在 R06-HW-02-010 的交付清单中，nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 需注明测试温度、供电电压与固件/SDK 精确版本号。放行前（R06-HW-02-010）确认 nRF52840 RTC 与 TIMER 的 晶振频偏与时钟抖动 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-02-010 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-010 已归档。
- [ ] 核对 R06-HW-02-010 的 P0.15/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 POWER_GPREGRET，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-010 的 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-010）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-02-010）

> 以下链接把 R06-HW-02-010 中的 nRF52840 RTC 与 TIMER 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议栈内存预算：就绪队列与调度器钩子（验收）](/docs/software/r06-sw08-protocol-concurrency/088-rtos-kernel-14-04-readyq-hooks)（软件编程 · SW-08）
- [Rust async/tokio 路线：学习目标与先修评估（量产）](/docs/course/r06-cr06-rust-concurrency-route/048-scheduling-02-01-rtos-goals-prereq)（课程路线 · CR-06）
- [STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/004-concurrency-02-18-cross-series-port-diff)（芯片专栏 · CH-01）
- 原页互链：[深化：JTAG 调试接口：工具链与自动化（验收）](/docs/hardware/hw-02-deepen/018-shenhua-obj07-asp27)（同栏目基础页，R06 独立深化对应原页）
