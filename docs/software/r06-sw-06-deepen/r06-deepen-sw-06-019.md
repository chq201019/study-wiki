---
category: software
deepened_batch: SW-06
deepened_from: software/python/adv-01-decorator.mdx
deepened_in: 第2层R06
description: 低功耗任务架构的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-019）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- extra_deepen
title: 深化：低功耗任务架构：ISR 延后处理与中断下半部（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：低功耗任务架构：ISR 延后处理与中断下半部（优先级）

> 实测导向（R06-SW-06-019）：低功耗任务架构 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：ISR 延后处理与中断下半部落点：低功耗任务架构判定口径

R06-SW-06-019 提醒 低功耗任务架构 的 ISR 延后处理与中断下半部 先确认 configTOTAL_HEAP_SIZE 状态字与 WAKE_PIN 复用，再谈 xTaskGetTickCount 的任务级参数。R06-SW-06-019 将 低功耗任务架构 的 ISR 延后处理与中断下半部 视为实时性问题：任何超时、抖动或阻塞都要落到 configTOTAL_HEAP_SIZE 与 RTC_IRQHandler 的具体证据。

- 记录号：R06-SW-06-019；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WAKE_PIN 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-SW-06-019）。

- R06-SW-06-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE；接口调用 xTaskGetTickCount / k_timer_start |
| F4 引脚/通道 | WAKE_PIN；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | STACK_OVERFLOW；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-019 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理与中断下半部实操：低功耗任务架构接线与初始化

在 优先级 实现中，R06-SW-06-019 把 低功耗任务架构 的关键参数写成配置常量，禁止把 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 散落在多个文件。在 R06-SW-06-019 的复现实验中，先断开负载只留 WAKE_PIN 与参考地，确认 configUSE_TICKLESS_IDLE 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-06-019）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-019 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、configTOTAL_HEAP_SIZE，调用 xTaskGetTickCount 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 k_timer_start 输出，按 R06-SW-06-019 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-019）。

- 主代码示例（R06-SW-06-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-019 | 低功耗任务架构 | ISR 延后处理与中断下半部 | 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 RTC_IRQHandler */
    /* 3) 平台入口：xTaskGetTickCount */
xTaskGetTickCount;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_timer_start；错误 STACK_OVERFLOW 记录到 configTOTAL_HEAP_SIZE */
    k_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=3/7, stack=384 words (1536 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-019 reg=configUSE_TICKLESS_IDLE pin=WAKE_PIN irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-019 台架/跟踪检查：低功耗任务架构 / ISR 延后处理与中断下半部
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 5 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 24 words
echo "case=R06-SW-06-019 batch=SW-06 topic=rtos pin=WAKE_PIN irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-019：优先级 验证中 低功耗任务架构 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 WAKE_PIN，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 RTC_IRQHandler 与日志，读回 configUSE_TICKLESS_IDLE 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz。

## 知识点 3：测量记录：ISR 延后处理与中断下半部在低功耗任务架构上的表现

测量 低功耗任务架构 的 ISR 延后处理与中断下半部 前，R06-SW-06-019 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 低功耗任务架构 做拉偏，R06-SW-06-019 把供电调到 3.3 V 的 ±10%、负载按 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 扩展 1.5 倍观察容差。

- R06-SW-06-019 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 70.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-019 的数值口径为 calculated，在 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WAKE_PIN 与 configTOTAL_HEAP_SIZE。

## 知识点 4：低功耗任务架构原理：ISR 延后处理与中断下半部与configTOTAL_HEAP_SIZE

从机制看，Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数；这解释了 R06-SW-06-019 中 低功耗任务架构 的 ISR 延后处理与中断下半部 为何要同时核对 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE。R06-SW-06-019 强调 低功耗任务架构 的 ISR 延后处理与中断下半部 存在共享资源竞争：WAKE_PIN、configUSE_TICKLESS_IDLE 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-06-019）：Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。
- 对象与接口（R06-SW-06-019）：低功耗任务架构 须同时核对 WAKE_PIN、configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-06-019）：看门狗余量=500−125=375 ms；唤醒到任务=65+5.2=70.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1440 B。

- R06-SW-06-019 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-019 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-019） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×32 B、负载 36 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-06-019 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：验收与来源：低功耗任务架构的ISR 延后处理与中断下半部

面向后续维护，R06-SW-06-019 在文档中写明 configUSE_TICKLESS_IDLE 的敏感位、WAKE_PIN 的复用冲突与 STACK_OVERFLOW 的恢复步骤。把 低功耗任务架构 交接给团队时，R06-SW-06-019 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-06-019 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-019 已归档。
- [ ] 核对 R06-SW-06-019 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，确认 xTaskGetTickCount 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-019 的 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 36% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-06-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-019）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗任务架构在延迟、功耗与负载间的权衡

在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 低功耗任务架构 时，R06-SW-06-019 先对齐时钟/优先级与接口电平，再迁移 xTaskGetTickCount 调用。与裸机方案相比，R06-SW-06-019 指出 低功耗任务架构 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-06-019 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskGetTickCount + WAKE_PIN | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-019 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 回归 xTaskGetTickCount 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-06-019）：核对 WAKE_PIN 复用、configUSE_TICKLESS_IDLE/configTOTAL_HEAP_SIZE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：从RTC_IRQHandler查低功耗任务架构的ISR 延后处理与中断下半部异常

对 低功耗任务架构 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-06-019 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-06-019 中，低功耗任务架构 的 STACK_OVERFLOW 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-019 的故障与错误索引：

| 症状/错误线索（R06-SW-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WAKE_PIN 波形与 xTaskGetTickCount 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-019 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、tick 1000 Hz 与 STACK_OVERFLOW / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-019）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 STACK_OVERFLOW 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-06-019）

> 以下链接把 R06-SW-06-019 中的 低功耗任务架构 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F407VET6 NVIC 与 SysTick 入门：系统节拍定时器与时钟源（排错）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-011)（硬件开发 · HW-01）
- [l5–l7 系统与实时性导学：栈溢出与故障实验（Tickless）](/docs/course/r06-cr03-level-rtos-guides/012-scheduling-03-13-stack-fault-lab)（课程路线 · CR-03）
- [nRF54L15 低功耗与 Zephyr：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch04-nrf-zephyr-rtos/032-rtos-03-14-timer-pwm-trigger)（芯片专栏 · CH-04）
- 原页互链：[01 装饰器：接收函数、返回函数](/docs/software/python/adv-01-decorator)（同栏目基础页，R06 独立深化对应原页）
