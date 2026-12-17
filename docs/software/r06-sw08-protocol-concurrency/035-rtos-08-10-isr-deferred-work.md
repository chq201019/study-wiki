---
category: software
description: 低功耗联网功耗的ISR 延后处理与中断下半部：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-072）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-08
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/rtos
- new
title: 低功耗联网功耗：ISR 延后处理与中断下半部（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 低功耗联网功耗：ISR 延后处理与中断下半部（压测）

> 实测导向（R06-SW-08-072）：低功耗联网功耗 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：低功耗联网功耗的ISR 延后处理与中断下半部（R06-SW-08-072）

从工程判定看，低功耗联网功耗 的 ISR 延后处理与中断下半部 在 R06-SW-08-072 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。开始 低功耗联网功耗 的 ISR 延后处理与中断下半部 之前，R06-SW-08-072 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-08-072；对象：低功耗联网功耗（SW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA。
- 目标模式：压测；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configTOTAL_HEAP_SIZE 读回与 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 同时成立（R06-SW-08-072）。

- R06-SW-08-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗联网功耗（SW-08）：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 96 words |
| F3 寄存器/配置 | configTOTAL_HEAP_SIZE 与 WDT_RR0；接口调用 vTaskDelay / wdt_feed |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-072 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：ISR 延后处理与中断下半部如何作用于低功耗联网功耗

对 低功耗联网功耗 的 ISR 延后处理与中断下半部，R06-SW-08-072 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 压测 场景，R06-SW-08-072 把 低功耗联网功耗 的 ISR 延后处理与中断下半部 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-08-072）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-08-072）：低功耗联网功耗 须同时核对 WDT_TP、configTOTAL_HEAP_SIZE 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-08-072）：看门狗余量=500−125=375 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 384 B。

- R06-SW-08-072 的公式口径按 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-072 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-072） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 1.8 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 4.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-08-072 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：一步一验：低功耗联网功耗的ISR 延后处理与中断下半部

在 R06-SW-08-072 中，vTaskDelay 调用后必须检查返回值；失败按 WDT_RESET 分支记录 WDT_RR0 与 WDT_TP 状态。复现 低功耗联网功耗 的 ISR 延后处理与中断下半部 时，R06-SW-08-072 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-08-072）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-072 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTOTAL_HEAP_SIZE、WDT_RR0，调用 vTaskDelay 并立即读回。
4. 以 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 条件触发测试，保存 WDT_TP 波形或日志与 wdt_feed 输出，按 R06-SW-08-072 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-072）。

- 主代码示例（R06-SW-08-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-072 | 低功耗联网功耗 | ISR 延后处理与中断下半部 | 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTOTAL_HEAP_SIZE / WDT_RR0 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 WDT_RR0 */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=6/31, stack=192 words (768 B) */
    /* 条件：看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-072 reg=configTOTAL_HEAP_SIZE pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 500 ms，休眠 8.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-SW-08-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-072 台架/跟踪检查：低功耗联网功耗 / ISR 延后处理与中断下半部
# 期望：看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz；configTOTAL_HEAP_SIZE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 6 任务、tick 1000 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 8.0 µA、唤醒 40 µs、栈水位 96 words
echo "case=R06-SW-08-072 batch=SW-08 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-08-072：低功耗联网功耗 的 压测 版本首次运行报 WDT_RESET；检查发现 WDT_TP 复用与默认配置冲突、configTOTAL_HEAP_SIZE 写入顺序错误，按 wdt_feed→vTaskDelay 修正并复测。

## 知识点 4：低功耗联网功耗的压测台架与判据

在 R06-SW-08-072 中，低功耗联网功耗 的 ISR 延后处理与中断下半部 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz。R06-SW-08-072 的测量顺序是：静态电压与共地，再 WDT_TP 波形与 RTC_IRQHandler 计数，然后带载测 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA，最后做异常与恢复。

- R06-SW-08-072 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-08-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-08-072 的数值口径为 calculated，在 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 WDT_RR0。

## 知识点 5：ISR 延后处理与中断下半部最终检查：低功耗联网功耗

量产前复核 低功耗联网功耗，R06-SW-08-072 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-SW-08-072 的交付清单中，低功耗联网功耗 的 ISR 延后处理与中断下半部 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-08-072 交付前逐项勾选：
- [ ] 确认 低功耗联网功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-072 已归档。
- [ ] 核对 R06-SW-08-072 的 WDT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，确认 vTaskDelay 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-072 的 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 与 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 57% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-08-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-072）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗联网功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：低功耗联网功耗的WDT_RESET

对 低功耗联网功耗 做边界注入，R06-SW-08-072 覆盖断线、满载、错配置、过温与 RTC_IRQHandler 抢占，记录检测时间与恢复动作。面对 低功耗联网功耗 的异常，R06-SW-08-072 按“供电 1.8 V→共地→WDT_TP→configTOTAL_HEAP_SIZE→RTC_IRQHandler→任务状态”六层排查。

- R06-SW-08-072 的故障与错误索引：

| 症状/错误线索（R06-SW-08-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configTOTAL_HEAP_SIZE 未使能 | 读回 configTOTAL_HEAP_SIZE 与 WDT_RR0，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-072 的边界测试覆盖 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 与 WDT_RESET / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-072）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 7：低功耗联网功耗在延迟、功耗与负载间的权衡

在 R06-SW-08-072 的对照表中，低功耗联网功耗 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，R06-SW-08-072 指出 低功耗联网功耗 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-08-072 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTOTAL_HEAP_SIZE、RTC_IRQHandler 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-072 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 8.0 µA、唤醒 40 µs、tick 1000 Hz 回归 vTaskDelay 与 WDT_RESET。

- 兼容提醒（R06-SW-08-072）：核对 WDT_TP 复用、configTOTAL_HEAP_SIZE/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-08-072）

> 以下链接把 R06-SW-08-072 中的 低功耗联网功耗 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino UNO R3（板卡页）](/docs/hardware/boards/mcu/arduino-uno)（硬件开发 · HW-02）
- [边缘 AI 实测调优：低功耗与 tickless 实验（量产）](/docs/course/r06-cr08-edge-ai-realtime-route/020-scheduling-04-11-tickless-power-lab)（课程路线 · CR-08）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内核与中断控制器实例（排错）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-034)（芯片专栏 · CH-01）
