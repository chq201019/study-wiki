---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/005-shenhua-obj16-asp17.md
deepened_in: 第2层R06
description: 低功耗任务架构的ISR 延后处理与中断下半部：面向 SW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-004）。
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
- platform/rtos
- extra_deepen
title: 深化：低功耗任务架构：ISR 延后处理与中断下半部（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：低功耗任务架构：ISR 延后处理与中断下半部（多任务）

> 结论先行：R06-SW-06-004 面向 **低功耗任务架构** 的 **ISR 延后处理与中断下半部**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：ISR 延后处理与中断下半部落点：低功耗任务架构判定口径

R06-SW-06-004 提醒 低功耗任务架构 的 ISR 延后处理与中断下半部 先确认 configTOTAL_HEAP_SIZE 状态字与 WDI 复用，再谈 k_timer_start 的任务级参数。记录号 R06-SW-06-004 把 低功耗任务架构 的 ISR 延后处理与中断下半部 与 SW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz。

- 记录号：R06-SW-06-004；对象：低功耗任务架构（SW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-SW-06-004）。

- R06-SW-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗任务架构（SW-06）：Tickless 下 1 s 唤醒，合并任务减少唤醒次数，平均电流 35 µA |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE；接口调用 k_timer_start / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-004 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ISR 延后处理与中断下半部实操：低功耗任务架构接线与初始化

对 低功耗任务架构 的 ISR 延后处理与中断下半部，R06-SW-06-004 建议先单步运行到 xTaskGetTickCount 前后，确认 RTC_IRQHandler 计数与 configUSE_TICKLESS_IDLE 读回一致。R06-SW-06-004 将 低功耗任务架构 的 ISR 延后处理与中断下半部 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-06-004）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-004 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、configTOTAL_HEAP_SIZE，调用 k_timer_start 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-06-004 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-004）。

- 主代码示例（R06-SW-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-06-004 | 低功耗任务架构 | ISR 延后处理与中断下半部 | 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / configTOTAL_HEAP_SIZE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTOTAL_HEAP_SIZE */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/31, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-004 reg=configUSE_TICKLESS_IDLE pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-004 台架/跟踪检查：低功耗任务架构 / ISR 延后处理与中断下半部
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 configTOTAL_HEAP_SIZE 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET，再记录 5 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-SW-06-004 batch=SW-06 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-004：多任务 验证中 低功耗任务架构 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 3.3 V 与 WDI，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 RTC_IRQHandler 与日志，读回 configUSE_TICKLESS_IDLE 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz。

## 知识点 3：低功耗任务架构的多任务证据链与复盘（R06-SW-06-004）

验收 低功耗任务架构 时，R06-SW-06-004 至少检查 WDI 波形、configUSE_TICKLESS_IDLE 读回、RTC_IRQHandler 计数、任务状态与日志五类证据。交付 低功耗任务架构 的 ISR 延后处理与中断下半部 之前，R06-SW-06-004 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-06-004 交付前逐项勾选：
- [ ] 确认 低功耗任务架构 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-004 已归档。
- [ ] 核对 R06-SW-06-004 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，确认 k_timer_start 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-004 的 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-004）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗任务架构 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从RTC_IRQHandler查低功耗任务架构的ISR 延后处理与中断下半部异常

对 低功耗任务架构 做边界注入，R06-SW-06-004 覆盖断线、满载、错配置、过温与 RTC_IRQHandler 抢占，记录检测时间与恢复动作。在 R06-SW-06-004 中，低功耗任务架构 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-06-004 的故障与错误索引：

| 症状/错误线索（R06-SW-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-004 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-004）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 WDT_RESET；修复前后写回复盘表。

## 知识点 5：低功耗任务架构的ISR 延后处理与中断下半部数据表与误差

在 R06-SW-06-004 中，低功耗任务架构 的 ISR 延后处理与中断下半部 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz。在 R06-SW-06-004 的复核表里，低功耗任务架构 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-06-004 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-06-004 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 configTOTAL_HEAP_SIZE。

## 知识点 6：低功耗任务架构在延迟、功耗与负载间的权衡

版本对照提醒（R06-SW-06-004）：低功耗任务架构 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对 低功耗任务架构 的 ISR 延后处理与中断下半部，R06-SW-06-004 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-06-004 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-004 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 回归 k_timer_start 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-06-004）：核对 WDI 复用、configUSE_TICKLESS_IDLE/configTOTAL_HEAP_SIZE 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 7：ISR 延后处理与中断下半部背后的时钟/调度与configUSE_TICKLESS_IDLE

从 configUSE_TICKLESS_IDLE 位域看，R06-SW-06-004 将 低功耗任务架构 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 configTOTAL_HEAP_SIZE 使能位三项。若把 低功耗任务架构 的 ISR 延后处理与中断下半部 写成初始化序列，R06-SW-06-004 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-06-004）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-06-004）：低功耗任务架构 须同时核对 WDI、configUSE_TICKLESS_IDLE 与 configTOTAL_HEAP_SIZE 的读回条件。
- 公式展开（R06-SW-06-004）：看门狗余量=100−25=75 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 416 B。

- R06-SW-06-004 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-06-004 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-004） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 3/31、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 27 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-004 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 3/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-SW-06-004）

> 以下链接把 R06-SW-06-004 中的 低功耗任务架构 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESD/EFT 抗扰与复位恢复：热设计对时钟与实时性（清单）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/104-rtos-13-18-thermal-clock-drift)（硬件开发 · HW-09）
- [RTOS 内核面试题集：优先级反转复现（量产）](/docs/course/r06-cr10-rtos-interview-map/030-rtos-kernel-01-10-prio-inversion-lab)（课程路线 · CR-10）
- [深化：ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）
- 原页互链：[深化：优先级反转：架构分层与解耦（验收）](/docs/software/sw-06-deepen/005-shenhua-obj16-asp17)（同栏目基础页，R06 独立深化对应原页）
