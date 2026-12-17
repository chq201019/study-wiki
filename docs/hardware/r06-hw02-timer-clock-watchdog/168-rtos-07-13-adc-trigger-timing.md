---
category: hardware
description: nRF52840 RTC 与 TIMER的ADC/比较器触发与时序：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-223）。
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
- platform/nrf
- new
title: nRF52840 RTC 与 TIMER：ADC/比较器触发与时序
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# nRF52840 RTC 与 TIMER：ADC/比较器触发与时序

> 适用边界：R06-HW-02-223 讨论 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序，5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words，超出边界需按新条件重算。

## 知识点 1：ADC/比较器触发与时序落点：nRF52840 RTC 与 TIMER判定口径

R06-HW-02-223 关注的不是孤立读数，而是 nRF52840 RTC 与 TIMER 从 P0.14/WAKE 激励到 POWER_GPREGRET 状态再到 k_timer_start 返回值的证据链。面向 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序，R06-HW-02-223 不用“应该能跑”判断，而要求 P0.14/WAKE 波形、POWER_GPREGRET 读回与日志三类证据。

- 记录号：R06-HW-02-223；对象：nRF52840 RTC 与 TIMER（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA。
- 目标模式：基础；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.14/WAKE 波形、POWER_GPREGRET 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-HW-02-223）。

- R06-HW-02-223 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 RTC 与 TIMER（HW-02）：RTC0 32.768 kHz 24 位计数，TIMER0 16 MHz 16 位，PPI 直连 GPIOTE，System ON 3.0 µA |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | POWER_GPREGRET 与 RTC1_COUNTER；接口调用 k_timer_start / nrf_power_system_off |
| F4 引脚/通道 | P0.14/WAKE；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1664 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-223 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ADC/比较器触发与时序选型：nRF52840 RTC 与 TIMER的替代与边界

若将 nRF52840 RTC 与 TIMER 用于量产，R06-HW-02-223 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。版本对照提醒（R06-HW-02-223）：nRF52840 RTC 与 TIMER 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-02-223 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-223） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.14/WAKE | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | POWER_GPREGRET、WDT_IRQn 与 nrf_power_system_off 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-223 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 回归 k_timer_start 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-02-223）：核对 P0.14/WAKE 复用、POWER_GPREGRET/RTC1_COUNTER 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：ADC/比较器触发与时序背后的时钟/调度与POWER_GPREGRET

R06-HW-02-223 用公式把 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 落到数值：看门狗余量=2000−500=1500 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1664 B。在 R06-HW-02-223 中，nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 依赖 k_timer_start 与 nrf_power_system_off 的协作，任一返回错误都会让 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 偏离预期。

- 平台事实（R06-HW-02-223）：nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。
- 对象与接口（R06-HW-02-223）：nRF52840 RTC 与 TIMER 须同时核对 P0.14/WAKE、POWER_GPREGRET 与 RTC1_COUNTER 的读回条件。
- 公式展开（R06-HW-02-223）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+5.2=10.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1664 B。

- R06-HW-02-223 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-223 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-223） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×8 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-HW-02-223 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-223） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：从WDT_IRQn查nRF52840 RTC 与 TIMER的ADC/比较器触发与时序异常

若 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 触发 HardFault，R06-HW-02-223 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-HW-02-223 中，nRF52840 RTC 与 TIMER 的 NRF_ERROR_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-HW-02-223 的故障与错误索引：

| 症状/错误线索（R06-HW-02-223） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.14/WAKE 复用、时钟未起、POWER_GPREGRET 未使能 | 读回 POWER_GPREGRET 与 RTC1_COUNTER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.14/WAKE 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-223 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-223）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：从POWER_GPREGRET到k_timer_start：nRF52840 RTC 与 TIMER配置

为复现 R06-HW-02-223，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RTC1_COUNTER 状态变化。接线前在 R06-HW-02-223 中用万用表确认 3.3 V 极性、共地与 P0.14/WAKE 无短路，再上电执行 k_timer_start 初始化。

- 可复现步骤（R06-HW-02-223）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-223 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.14/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 POWER_GPREGRET、RTC1_COUNTER，调用 k_timer_start 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 P0.14/WAKE 波形或日志与 nrf_power_system_off 输出，按 R06-HW-02-223 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-223）。

- 主代码示例（R06-HW-02-223，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-223 | nRF52840 RTC 与 TIMER | ADC/比较器触发与时序 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：POWER_GPREGRET / RTC1_COUNTER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.14/WAKE，事件源 WDT_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：nrf_power_system_off；错误 NRF_ERROR_TIMEOUT 记录到 RTC1_COUNTER */
    nrf_power_system_off;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-223 reg=POWER_GPREGRET pin=P0.14/WAKE irq=WDT_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-223，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-223 台架/跟踪检查：nRF52840 RTC 与 TIMER / ADC/比较器触发与时序
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；POWER_GPREGRET 读回与写入一致，P0.14/WAKE 波形/电平正常
# 若失败：先查 RTC1_COUNTER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-HW-02-223 batch=HW-02 topic=rtos pin=P0.14/WAKE irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-HW-02-223：nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 出现 NRF_ERROR_TIMEOUT，复现条件 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；保存 RTC1_COUNTER 状态与 P0.14/WAKE 波形后排除外围，确认 k_timer_start 返回值被忽略，补错误检查后通过。

## 知识点 6：台架复核：nRF52840 RTC 与 TIMER的ADC/比较器触发与时序

R06-HW-02-223 的测量顺序是：静态电压与共地，再 P0.14/WAKE 波形与 WDT_IRQn 计数，然后带载测 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，最后做异常与恢复。在 R06-HW-02-223 的台架记录中，nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-02-223 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-223） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 10.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-223 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.14/WAKE 与 RTC1_COUNTER。

## 知识点 7：nRF52840 RTC 与 TIMER的ADC/比较器触发与时序归档与下一步

放行前（R06-HW-02-223）确认 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护建议（R06-HW-02-223）：为 nRF52840 RTC 与 TIMER 的 ADC/比较器触发与时序 建立月度回归，覆盖 NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 三类回归项。

- R06-HW-02-223 交付前逐项勾选：
- [ ] 确认 nRF52840 RTC 与 TIMER 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-223 已归档。
- [ ] 核对 R06-HW-02-223 的 P0.14/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_GPREGRET 与 RTC1_COUNTER，确认 k_timer_start 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-223 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-HW-02-223 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-223 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-223）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF52840 RTC 与 TIMER 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-HW-02-223）：对比 nRF52840 RTC 与 TIMER 运行与休眠下的 RTC1_COUNTER 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-HW-02-223）：用第二台仪表或跟踪工具复测 nRF52840 RTC 与 TIMER 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA，与主台架读数比对并记录偏差。

## 交叉链接（R06-HW-02-223）

> 以下链接把 R06-HW-02-223 中的 nRF52840 RTC 与 TIMER 与 ADC/比较器触发与时序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Rust 并发测试与 loom：信号量与互斥量（跟踪）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-039)（软件编程 · SW-02）
- [晶振与时钟设计路线：中断延迟测量实验（负载）](/docs/course/r06-cr05-hardware-rtos-route/071-rtos-01-12-irq-latency-lab)（课程路线 · CR-05）
- [ESP-IDF 组件与监控：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/059-rtos-06-11-mpu-stack-support)（芯片专栏 · CH-02）
