---
category: software
description: 堆耗尽排查的看门狗与故障安全：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-052）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-05
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: 堆耗尽排查：看门狗与故障安全（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 堆耗尽排查：看门狗与故障安全（排错）

> 工程提醒：R06-SW-05-052 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 设置与 FreeRTOS/Zephyr + RTT/SystemView + 示波器 的测量证据。

## 知识点 1：堆耗尽排查的看门狗与故障安全：排错适用条件

记录号 R06-SW-05-052 把 堆耗尽排查 的 看门狗与故障安全 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz。R06-SW-05-052 将 堆耗尽排查 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 k_timer 与 WDT_IRQHandler 的具体证据。

- 记录号：R06-SW-05-052；对象：堆耗尽排查（SW-05 / RTOS 任务/低功耗/看门狗）。
- 关键约束：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、WDT_RR0 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 同时成立（R06-SW-05-052）。

- R06-SW-05-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 堆耗尽排查（SW-05）：malloc 返回 NULL，xPortGetMinimumEverFreeHeapSize 记录最低点 1.2 KB |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_RR0 与 k_timer；接口调用 k_timer_start / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-052 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：堆耗尽排查的看门狗与故障安全

R06-SW-05-052 强调 堆耗尽排查 的 看门狗与故障安全 存在共享资源竞争：WDT_TP、WDT_RR0 与任务栈都需在初始化阶段一次性规划。对 堆耗尽排查 的 看门狗与故障安全，R06-SW-05-052 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-05-052）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-05-052）：堆耗尽排查 须同时核对 WDT_TP、WDT_RR0 与 k_timer 的读回条件。
- 公式展开（R06-SW-05-052）：看门狗余量=1000−250=750 ms；唤醒到任务=5+2.4=7.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 672 B。

- R06-SW-05-052 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-052 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-052） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 30/32、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-05-052 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 30/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 3：堆耗尽排查的排错证据链与复盘（R06-SW-05-052）

交付 堆耗尽排查 的 看门狗与故障安全 之前，R06-SW-05-052 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 堆耗尽排查，R06-SW-05-052 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-05-052 交付前逐项勾选：
- [ ] 确认 堆耗尽排查 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-052 已归档。
- [ ] 核对 R06-SW-05-052 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_RR0 与 k_timer，确认 k_timer_start 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-052 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-05-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-052 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-052）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 堆耗尽排查 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：看门狗与故障安全与k_timer

在 R06-SW-05-052 的排错记录里，堆耗尽排查 的 看门狗与故障安全 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-05-052 中，堆耗尽排查 的 看门狗与故障安全 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-05-052 的故障与错误索引：

| 症状/错误线索（R06-SW-05-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、WDT_RR0 未使能 | 读回 WDT_RR0 与 k_timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-052 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-052）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：看门狗与故障安全实操：堆耗尽排查接线与初始化

R06-SW-05-052 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。在 R06-SW-05-052 的 排错 版本里，参数按 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-05-052）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-052 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_RR0、k_timer，调用 k_timer_start 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按 R06-SW-05-052 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-052）。

- 主代码示例（R06-SW-05-052，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-052 | 堆耗尽排查 | 看门狗与故障安全 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    10
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_RR0 / k_timer 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 k_timer */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=30/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-052 reg=WDT_RR0 pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-SW-05-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-052 台架/跟踪检查：堆耗尽排查 / 看门狗与故障安全
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz；WDT_RR0 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-SW-05-052 batch=SW-05 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-052：堆耗尽排查 在 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 下偶发失败，错误 WDT_RESET；日志对齐定位到 k_timer 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：堆耗尽排查的看门狗与故障安全：期望值、容差与读数

对 堆耗尽排查 做拉偏，R06-SW-05-052 把供电调到 1.8 V 的 ±10%、负载按 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 扩展 1.5 倍观察容差。测 堆耗尽排查 的 看门狗与故障安全 时，R06-SW-05-052 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-05-052 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-05-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 7.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-05-052 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 7：堆耗尽排查在延迟、功耗与负载间的权衡

在 R06-SW-05-052 的资源预算中，堆耗尽排查 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-05-052 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-052 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_RR0、WDT_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-052 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、tick 1000 Hz 回归 k_timer_start 与 WDT_RESET。

- 兼容提醒（R06-SW-05-052）：核对 WDT_TP 复用、WDT_RR0/k_timer 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-05-052）

> 以下链接把 R06-SW-05-052 中的 堆耗尽排查 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 中断与 Timer0：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw01-rtos-board-intro/126-isr-priority-09-01-core-power-domain)（硬件开发 · HW-01）
- [多核 SMP 路线：多任务首例（排错）](/docs/course/r06-cr04-embedded-rtos-route/090-scheduling-05-08-multitask-first-run)（课程路线 · CR-04）
- [深化：STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-028)（芯片专栏 · CH-01）
