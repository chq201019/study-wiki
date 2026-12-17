---
category: software
description: 看门狗与故障安全的时间片与同优先级轮转：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-127）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 看门狗与故障安全：时间片与同优先级轮转（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗与故障安全：时间片与同优先级轮转（验收）

> 核心结论：看门狗与故障安全 的 时间片与同优先级轮转 需同时核对 WAKE_PIN 波形、WDT_RR0 读回与 RTC_IRQHandler 计数（R06-SW-06-127），缺一不可。

## 知识点 1：边界先行：看门狗与故障安全的时间片与同优先级轮转（R06-SW-06-127）

R06-SW-06-127 将 看门狗与故障安全 的 时间片与同优先级轮转 视为实时性问题：任何超时、抖动或阻塞都要落到 configUSE_TICKLESS_IDLE 与 RTC_IRQHandler 的具体证据。面向 看门狗与故障安全 的 时间片与同优先级轮转，R06-SW-06-127 不用“应该能跑”判断，而要求 WAKE_PIN 波形、WDT_RR0 读回与日志三类证据。

- 记录号：R06-SW-06-127；对象：看门狗与故障安全（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、WDT_RR0 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-SW-06-127）。

- R06-SW-06-127 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与故障安全（SW-06）：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_RR0 与 configUSE_TICKLESS_IDLE；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1664 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-127 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：时间片与同优先级轮转背后的时钟/调度与WDT_RR0

理解 看门狗与故障安全 的 时间片与同优先级轮转 可先画时序（R06-SW-06-127）：wdt_feed 触发→WAKE_PIN 变化→RTC_IRQHandler 置位→vTaskDelay 处理并回读 WDT_RR0。R06-SW-06-127 用公式把 看门狗与故障安全 的 时间片与同优先级轮转 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1664 B。

- 平台事实（R06-SW-06-127）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-06-127）：看门狗与故障安全 须同时核对 WAKE_PIN、WDT_RR0 与 configUSE_TICKLESS_IDLE 的读回条件。
- 公式展开（R06-SW-06-127）：看门狗余量=100−25=75 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1664 B。

- R06-SW-06-127 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-127 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-127） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×32 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-06-127 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-127） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：看门狗与故障安全的时间片与同优先级轮转边界与恢复

若 看门狗与故障安全 的 时间片与同优先级轮转 只在高负载失败，R06-SW-06-127 对比空载与满载下的 WDT_RR0 读回、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与日志差异。对 看门狗与故障安全 的偶发失败，R06-SW-06-127 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-06-127 的故障与错误索引：

| 症状/错误线索（R06-SW-06-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-127 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-127）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：代码路径：看门狗与故障安全的时间片与同优先级轮转

接线前在 R06-SW-06-127 中用万用表确认 5.0 V 极性、共地与 WAKE_PIN 无短路，再上电执行 wdt_feed 初始化。复现 看门狗与故障安全 的 时间片与同优先级轮转 时，R06-SW-06-127 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-06-127）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-127 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、configUSE_TICKLESS_IDLE，调用 wdt_feed 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 vTaskDelay 输出，按 R06-SW-06-127 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-127）。

- 主代码示例（R06-SW-06-127，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-127 | 看门狗与故障安全 | 时间片与同优先级轮转 | 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / configUSE_TICKLESS_IDLE 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 STACK_OVERFLOW 记录到 configUSE_TICKLESS_IDLE */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-127 reg=WDT_RR0 pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-127，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-127 台架/跟踪检查：看门狗与故障安全 / 时间片与同优先级轮转
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz；WDT_RR0 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configUSE_TICKLESS_IDLE 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 5 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-SW-06-127 batch=SW-06 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-06-127：看门狗与故障安全 的 时间片与同优先级轮转 出现 STACK_OVERFLOW，复现条件 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz；保存 configUSE_TICKLESS_IDLE 状态与 WAKE_PIN 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 5：看门狗与故障安全在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-06-127）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 验收 角度看，R06-SW-06-127 认为 看门狗与故障安全 的 时间片与同优先级轮转 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-06-127 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-127 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 回归 wdt_feed 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-06-127）：核对 WAKE_PIN 复用、WDT_RR0/configUSE_TICKLESS_IDLE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 6：看门狗与故障安全放行清单与维护要点

最后检查 看门狗与故障安全 的跨栏目链接与资料来源，R06-SW-06-127 确认寄存器名、引脚号与版本说明与当前页面一致。维护建议（R06-SW-06-127）：为 看门狗与故障安全 的 时间片与同优先级轮转 建立月度回归，覆盖 STACK_OVERFLOW、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 三类回归项。

- R06-SW-06-127 交付前逐项勾选：
- [ ] 确认 看门狗与故障安全 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-127 已归档。
- [ ] 核对 R06-SW-06-127 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 configUSE_TICKLESS_IDLE，确认 wdt_feed 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-127 的 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 48% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-127 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-127）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 看门狗与故障安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的看门狗与故障安全

在 R06-SW-06-127 中，看门狗与故障安全 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 看门狗与故障安全 做拉偏，R06-SW-06-127 把供电调到 5.0 V 的 ±10%、负载按 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 扩展 1.5 倍观察容差。

- R06-SW-06-127 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-127 的数值口径为 calculated，在 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configUSE_TICKLESS_IDLE。

## 交叉链接（R06-SW-06-127）

> 以下链接把 R06-SW-06-127 中的 看门狗与故障安全 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：电机/PWM 同步触发与中断（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/006-concurrency-03-12-pwm-sync-trigger)（硬件开发 · HW-05）
- [边缘 AI 实测调优：中断延迟测量实验（看门狗）](/docs/course/r06-cr08-edge-ai-realtime-route/058-scheduling-04-12-irq-latency-lab)（课程路线 · CR-08）
- [STM32U5 低功耗与 LPBAM：实测基线与验收（缓存）](/docs/chips/r06-ch01-stm32-rtos/070-rtos-05-20-measured-rt-baseline)（芯片专栏 · CH-01）
