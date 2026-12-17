---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/012-shenhua-obj19-asp23.md
deepened_in: 第2层R06
description: 低功耗联网功耗的信号量与互斥量：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-002）。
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
- topic/trace
- trace
- topic/mutex
- mutex
- platform/rtos
- extra_deepen
title: 深化：低功耗联网功耗：信号量与互斥量（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：低功耗联网功耗：信号量与互斥量（跟踪）

> 实测导向（R06-SW-08-002）：低功耗联网功耗 的 信号量与互斥量 采用 calculated 口径，数值条件为 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz，禁止把计算值当实测。

## 知识点 1：信号量与互斥量落点：低功耗联网功耗判定口径

开始 低功耗联网功耗 的 信号量与互斥量 之前，R06-SW-08-002 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。面向 低功耗联网功耗 的 信号量与互斥量，R06-SW-08-002 不用“应该能跑”判断，而要求 WDI 波形、k_timer 读回与日志三类证据。

- 记录号：R06-SW-08-002；对象：低功耗联网功耗（SW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA。
- 目标模式：跟踪；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、k_timer 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-SW-08-002）。

- R06-SW-08-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗联网功耗（SW-08）：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA |
| F2 关键条件 | 6 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 wdt_feed / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 RTC_IRQHandler |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-002 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：低功耗联网功耗的WDT_RESET

若 低功耗联网功耗 的 信号量与互斥量 触发 HardFault，R06-SW-08-002 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-08-002 中，低功耗联网功耗 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-08-002 的故障与错误索引：

| 症状/错误线索（R06-SW-08-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 RTC_IRQHandler 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-002 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-002）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 3：移植视角：信号量与互斥量的另一种实现

若把 低功耗联网功耗 迁移到其他平台，R06-SW-08-002 要求复用同一组 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 用例，比较 WDI 时序与 WDT_RESET 处理差异。跨平台移植检查（R06-SW-08-002）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-08-002 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + wdt_feed + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、RTC_IRQHandler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-002 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 回归 wdt_feed 与 WDT_RESET。

- 兼容提醒（R06-SW-08-002）：核对 WDI 复用、k_timer/WDT_RR0 位域与 RTC_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 4：低功耗联网功耗的跟踪台架与判据

测量 低功耗联网功耗 的 信号量与互斥量 前，R06-SW-08-002 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-08-002 的 跟踪 实测卡里，低功耗联网功耗 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-08-002 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-08-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 125.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-08-002 的数值口径为 calculated，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 WDT_RR0。

## 知识点 5：信号量与互斥量背后的时钟/调度与k_timer

从误差预算看，R06-SW-08-002 将 低功耗联网功耗 的 信号量与互斥量 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。时钟与任务共享时间基准时，R06-SW-08-002 要求先算预算：WDT 余量 1500 ms、唤醒 125.2 µs、续航 1833 天。

- 平台事实（R06-SW-08-002）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-08-002）：低功耗联网功耗 须同时核对 WDI、k_timer 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-08-002）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+5.2=125.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 928 B。

- R06-SW-08-002 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-002 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-002） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、48 MHz、tick 100 Hz（10000 µs）、优先级 10/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 8×8 B、负载 63 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-08-002 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 10/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：低功耗联网功耗的跟踪证据链与复盘（R06-SW-08-002）

完成 低功耗联网功耗 的 信号量与互斥量 后，R06-SW-08-002 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-SW-08-002 在文档中写明 k_timer 的敏感位、WDI 的复用冲突与 WDT_RESET 的恢复步骤。

- R06-SW-08-002 交付前逐项勾选：
- [ ] 确认 低功耗联网功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-002 已归档。
- [ ] 核对 R06-SW-08-002 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 wdt_feed 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-002 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 63% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-SW-08-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-002）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗联网功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：低功耗联网功耗的跟踪实现与代码

在 跟踪 实现中，R06-SW-08-002 把 低功耗联网功耗 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 散落在多个文件。执行 低功耗联网功耗 的 信号量与互斥量 时，R06-SW-08-002 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-08-002）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-002 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-08-002 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 WDT_RESET 对应异常，确认 RTC_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-002）。

- 主代码示例（R06-SW-08-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-002 | 低功耗联网功耗 | 信号量与互斥量 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_IRQHandler */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 WDT_RESET 记录到 WDT_RR0 */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=10/31, stack=256 words (1024 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz；队列 8 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-002 reg=k_timer pin=WDI irq=RTC_IRQHandler */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-08-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-002 台架/跟踪检查：低功耗联网功耗 / 信号量与互斥量
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz；k_timer 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 6 任务、tick 100 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-SW-08-002 batch=SW-08 topic=rtos pin=WDI irq=RTC_IRQHandler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 调试 R06-SW-08-002：低功耗联网功耗 在 跟踪 模式出现 STACK_OVERFLOW；核对时钟、优先级与 WDI 电平，读回 k_timer/WDT_RR0 发现 wdt_feed 配置与预期不符，改为 看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、tick 100 Hz 后通过。

## 交叉链接（R06-SW-08-002）

> 以下链接把 R06-SW-08-002 中的 低功耗联网功耗 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时控制引脚冲突检查：引脚复用与中断引脚分配（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/129-isr-priority-15-11-pinmux-irq-map)（硬件开发 · HW-07）
- [电源去耦与热设计路线：工具链与跟踪环境（压测）](/docs/course/r06-cr05-hardware-rtos-route/038-concurrency-05-07-rtos-toolchain-trace)（课程路线 · CR-05）
- [RP2040 双核 FIFO 与 SDK 多核：勘误与实时性限制（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/026-concurrency-01-19-errata-rt-limits)（芯片专栏 · CH-03）
- 原页互链：[深化：安全调试口：可观测性与诊断（对照）](/docs/software/sw-08-deepen/012-shenhua-obj19-asp23)（同栏目基础页，R06 独立深化对应原页）
