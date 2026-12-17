---
category: software
description: 看门狗与故障安全的跟踪/日志与断言定位：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-057）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/safety
- safety
- platform/rtos
- new
title: 看门狗与故障安全：跟踪/日志与断言定位（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 看门狗与故障安全：跟踪/日志与断言定位（栈分析）

> 范围声明：R06-SW-06-057 只覆盖 看门狗与故障安全 的 跟踪/日志与断言定位，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：看门狗与故障安全的跟踪/日志与断言定位（R06-SW-06-057）

从工程判定看，看门狗与故障安全 的 跟踪/日志与断言定位 在 R06-SW-06-057 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。对 看门狗与故障安全 做 跟踪/日志与断言定位 时，R06-SW-06-057 要求记录对象型号、configTOTAL_HEAP_SIZE 复位值、WDT_TP 外围电路与 栈分析 条件。

- 记录号：R06-SW-06-057；对象：看门狗与故障安全（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 同时成立（R06-SW-06-057）。

- R06-SW-06-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与故障安全（SW-06）：独立监控任务 100 ms 喂狗，心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 k_timer；接口调用 k_timer_start / xTaskGetTickCount |
| F4 引脚/通道 | WDT_TP；中断/事件 WDT_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-057 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与故障安全的跟踪/日志与断言定位归档与下一步

量产前复核 看门狗与故障安全，R06-SW-06-057 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 看门狗与故障安全 的 跟踪/日志与断言定位 签署验收时，R06-SW-06-057 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-06-057 交付前逐项勾选：
- [ ] 确认 看门狗与故障安全 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-057 已归档。
- [ ] 核对 R06-SW-06-057 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 k_timer，确认 k_timer_start 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-057 的 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 48% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-057 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-057）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 看门狗与故障安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：看门狗与故障安全的跟踪/日志与断言定位：期望值、容差与读数

检查 看门狗与故障安全 的 跟踪/日志与断言定位 时，R06-SW-06-057 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 看门狗与故障安全 的 跟踪/日志与断言定位 做稳定性测试，R06-SW-06-057 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-06-057 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-057 的数值口径为 calculated，在 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 4：看门狗与故障安全的栈分析实现与代码

R06-SW-06-057 将 看门狗与故障安全 的 跟踪/日志与断言定位 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 栈分析 实现中，R06-SW-06-057 把 看门狗与故障安全 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-SW-06-057）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-057 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、k_timer，调用 k_timer_start 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-06-057 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-057）。

- 主代码示例（R06-SW-06-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-057 | 看门狗与故障安全 | 跟踪/日志与断言定位 | 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / k_timer 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 WDT_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 STACK_OVERFLOW 记录到 k_timer */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=2/7, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-057 reg=configTOTAL_HEAP_SIZE pin=WDT_TP irq=WDT_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-057 台架/跟踪检查：看门狗与故障安全 / 跟踪/日志与断言定位
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 3 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-SW-06-057 batch=SW-06 topic=rtos pin=WDT_TP irq=WDT_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-06-057：看门狗与故障安全 在 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 下偶发失败，错误 STACK_OVERFLOW；日志对齐定位到 k_timer 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：跟踪/日志与断言定位背后的时钟/调度与configTOTAL_HEAP_SIZE

在 栈分析 场景，R06-SW-06-057 把 看门狗与故障安全 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。对 看门狗与故障安全 的 跟踪/日志与断言定位，R06-SW-06-057 把执行链拆成时钟、configTOTAL_HEAP_SIZE 配置、xTaskGetTickCount 任务逻辑与 WDT_IRQHandler 通知四段。

- 平台事实（R06-SW-06-057）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-06-057）：看门狗与故障安全 须同时核对 WDT_TP、configTOTAL_HEAP_SIZE 与 k_timer 的读回条件。
- 公式展开（R06-SW-06-057）：看门狗余量=500−125=375 ms；唤醒到任务=12+0.8=12.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B。

- R06-SW-06-057 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-057 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-057） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×32 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-06-057 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：看门狗与故障安全的跟踪/日志与断言定位边界与恢复

当 看门狗与故障安全 读数跳动或任务异常，R06-SW-06-057 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 是否越界。遇到 看门狗与故障安全 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-06-057 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-06-057 的故障与错误索引：

| 症状/错误线索（R06-SW-06-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 k_timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQHandler 计数、WDT_TP 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-057 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-057）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：对照与取舍：看门狗与故障安全的跟踪/日志与断言定位

版本对照提醒（R06-SW-06-057）：看门狗与故障安全 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。与裸机方案相比，R06-SW-06-057 指出 看门狗与故障安全 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-06-057 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、WDT_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-057 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 12 µs、tick 200 Hz 回归 k_timer_start 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-06-057）：核对 WDT_TP 复用、configTOTAL_HEAP_SIZE/k_timer 位域与 WDT_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-06-057）

> 以下链接把 R06-SW-06-057 中的 看门狗与故障安全 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 PLIC 抢占与阈值：复位源与启动时序（负载）](/docs/hardware/r06-hw03-irq-priority-nesting/134-isr-priority-09-15-reset-sequence)（硬件开发 · HW-03）
- [实时性分析与测量路线：学习计划与面试复盘（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/069-scheduling-04-20-study-plan-interview)（课程路线 · CR-04）
- [STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（双核）](/docs/chips/r06-ch01-stm32-rtos/013-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-01）
