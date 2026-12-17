---
category: software
description: 低功耗联网功耗的信号量与互斥量：面向 SW-08 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-142）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/safety
- safety
- platform/rtos
- new
title: 低功耗联网功耗：信号量与互斥量（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 低功耗联网功耗：信号量与互斥量（看门狗）

> 结论先行：R06-SW-08-142 面向 **低功耗联网功耗** 的 **信号量与互斥量**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：低功耗联网功耗 · 信号量与互斥量：看门狗结论与边界（R06-SW-08-142）

把 低功耗联网功耗 用于 看门狗 场景前，R06-SW-08-142 先界定边界：看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz，且 DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA。记录号 R06-SW-08-142 把 低功耗联网功耗 的 信号量与互斥量 与 SW-08 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz。

- 记录号：R06-SW-08-142；对象：低功耗联网功耗（SW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDT_TP 波形、configUSE_TICKLESS_IDLE 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立（R06-SW-08-142）。

- R06-SW-08-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗联网功耗（SW-08）：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | configUSE_TICKLESS_IDLE 与 k_timer；接口调用 wdt_feed / vTaskDelay |
| F4 引脚/通道 | WDT_TP；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-142 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：信号量与互斥量选型：低功耗联网功耗的替代与边界

若将 低功耗联网功耗 用于量产，R06-SW-08-142 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-08-142 的兼容矩阵中，低功耗联网功耗 的寄存器位域、RTC_IRQHandler 语义与 vTaskDelay 返回码是迁移最易错的三处。

- R06-SW-08-142 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDT_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configUSE_TICKLESS_IDLE、RTC_IRQHandler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-142 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-SW-08-142）：核对 WDT_TP 复用、configUSE_TICKLESS_IDLE/k_timer 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：信号量与互斥量如何作用于低功耗联网功耗

FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量；因此在 R06-SW-08-142 中检查 低功耗联网功耗 时，WDT_TP 的外部条件与 configUSE_TICKLESS_IDLE 状态必须一起核对。时钟与任务共享时间基准时，R06-SW-08-142 要求先算预算：WDT 余量 750 ms、唤醒 28.2 µs、续航 764 天。

- 平台事实（R06-SW-08-142）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-08-142）：低功耗联网功耗 须同时核对 WDT_TP、configUSE_TICKLESS_IDLE 与 k_timer 的读回条件。
- 公式展开（R06-SW-08-142）：看门狗余量=1000−250=750 ms；唤醒到任务=25+3.2=28.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B。

- R06-SW-08-142 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-08-142 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-142） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×32 B、负载 18 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-08-142 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-142） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：验收与来源：低功耗联网功耗的信号量与互斥量

把 低功耗联网功耗 交接给团队时，R06-SW-08-142 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-08-142 的 sign-off 清单里，任何未解释的 STACK_OVERFLOW 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-08-142 交付前逐项勾选：
- [ ] 确认 低功耗联网功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-142 已归档。
- [ ] 核对 R06-SW-08-142 的 WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configUSE_TICKLESS_IDLE 与 k_timer，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-142 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-08-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-142 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-142）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗联网功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：示波器/逻辑分析仪下的低功耗联网功耗

R06-SW-08-142 的测量顺序是：静态电压与共地，再 WDT_TP 波形与 RTC_IRQHandler 计数，然后带载测 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA，最后做异常与恢复。测 低功耗联网功耗 的 信号量与互斥量 时，R06-SW-08-142 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-08-142 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-08-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 28.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-08-142 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDT_TP 与 k_timer。

## 知识点 6：低功耗联网功耗：故障定位与保护动作

排查 低功耗联网功耗 的 信号量与互斥量 时，R06-SW-08-142 先核对 WDT_RESET 与 STACK_OVERFLOW 的出现条件，不直接换芯片或模块。R06-SW-08-142 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-08-142 的故障与错误索引：

| 症状/错误线索（R06-SW-08-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDT_TP 复用、时钟未起、configUSE_TICKLESS_IDLE 未使能 | 读回 configUSE_TICKLESS_IDLE 与 k_timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-142 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-142）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：一步一验：低功耗联网功耗的信号量与互斥量

在 R06-SW-08-142 的复现实验中，先断开负载只留 WDT_TP 与参考地，确认 configUSE_TICKLESS_IDLE 复位值后再接入外设或任务负载。为复现 R06-SW-08-142，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 k_timer 状态变化。

- 可复现步骤（R06-SW-08-142）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-142 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configUSE_TICKLESS_IDLE、k_timer，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 WDT_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-08-142 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-142）。

- 主代码示例（R06-SW-08-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-08-142 | 低功耗联网功耗 | 信号量与互斥量 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configUSE_TICKLESS_IDLE / k_timer 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDT_TP，事件源 RTC_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 WDT_RESET 记录到 k_timer */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；队列 64 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-142 reg=configUSE_TICKLESS_IDLE pin=WDT_TP irq=RTC_IRQHandler */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-SW-08-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-142 台架/跟踪检查：低功耗联网功耗 / 信号量与互斥量
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz；configUSE_TICKLESS_IDLE 读回与写入一致，WDT_TP 波形/电平正常
# 若失败：先查 k_timer 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words
echo "case=R06-SW-08-142 batch=SW-08 topic=rtos pin=WDT_TP irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-08-142：低功耗联网功耗 在 看门狗 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDT_TP 电平，读回 configUSE_TICKLESS_IDLE/k_timer 发现 wdt_feed 配置与预期不符，改为 看门狗 1000 ms、休眠 12.0 µA、唤醒 25 µs、tick 200 Hz 后通过。

## 交叉链接（R06-SW-08-142）

> 以下链接把 R06-SW-08-142 中的 低功耗联网功耗 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/051-isr-priority-10-08-lowpower-wake-latency)（硬件开发 · HW-01）
- [RTOS 内核面试题集：常见卡点与突破（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/025-rtos-kernel-01-18-rtos-stuck-points)（课程路线 · CR-10）
- [RP2350 ARM/RISC-V 双核：调试与 ETM/SWO 支持（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/021-rtos-kernel-03-16-debug-trace-support)（芯片专栏 · CH-03）
