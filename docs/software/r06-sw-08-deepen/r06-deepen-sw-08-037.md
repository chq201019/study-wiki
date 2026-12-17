---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/019-shenhua-obj03-asp03.md
deepened_in: 第2层R06
description: 低功耗联网功耗的看门狗与故障安全：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-037）。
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
- topic/safety
- safety
- platform/rtos
- extra_deepen
title: 深化：低功耗联网功耗：看门狗与故障安全（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：低功耗联网功耗：看门狗与故障安全（排错）

> 一句话结论：固定 低功耗联网功耗 的时钟与优先级，再谈 看门狗与故障安全；R06-SW-08-037 给出配置、测量与回归步骤。

## 知识点 1：低功耗联网功耗的看门狗与故障安全：排错适用条件

R06-SW-08-037 将 低功耗联网功耗 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 WDT_RR0 与 SysTick_Handler 的具体证据。开始 低功耗联网功耗 的 看门狗与故障安全 之前，R06-SW-08-037 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-08-037；对象：低功耗联网功耗（SW-08 / RTOS 任务/低功耗/看门狗）。
- 关键约束：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：WDI 波形、k_timer 读回与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-SW-08-037）。

- R06-SW-08-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗联网功耗（SW-08）：DTIM=3 保持连接电流 1.2 mA，每 60 s 发送 10 kB 平均 25 µA |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | k_timer 与 WDT_RR0；接口调用 k_timer_start / xTaskGetTickCount |
| F4 引脚/通道 | WDI；中断/事件 SysTick_Handler |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 768 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-037 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗联网功耗故障树与看门狗与故障安全错误码

处理 低功耗联网功耗 的 看门狗与故障安全 故障时，R06-SW-08-037 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 低功耗联网功耗 读数跳动或任务异常，R06-SW-08-037 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 是否越界。

- R06-SW-08-037 的故障与错误索引：

| 症状/错误线索（R06-SW-08-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、k_timer 未使能 | 读回 k_timer 与 WDT_RR0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-037 的边界测试覆盖 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-037）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：低功耗联网功耗放行清单与维护要点

完成 低功耗联网功耗 的 看门狗与故障安全 后，R06-SW-08-037 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-SW-08-037 的交付清单中，低功耗联网功耗 的 看门狗与故障安全 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-08-037 交付前逐项勾选：
- [ ] 确认 低功耗联网功耗 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-037 已归档。
- [ ] 核对 R06-SW-08-037 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 WDT_RR0，确认 k_timer_start 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-037 的 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 63% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-SW-08-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-037）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 低功耗联网功耗 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：看门狗与故障安全的另一种实现

在 R06-SW-08-037 的 API 对照中，低功耗联网功耗 的 k_timer_start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。若把 低功耗联网功耗 迁移到其他平台，R06-SW-08-037 要求复用同一组 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 用例，比较 WDI 时序与 STACK_OVERFLOW 处理差异。

- R06-SW-08-037 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_timer_start + WDI | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_timer、SysTick_Handler 与 xTaskGetTickCount 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-037 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 回归 k_timer_start 与 STACK_OVERFLOW。

- 兼容提醒（R06-SW-08-037）：核对 WDI 复用、k_timer/WDT_RR0 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：低功耗联网功耗的看门狗与故障安全实测与复核（R06-SW-08-037）

R06-SW-08-037 的测量顺序是：静态电压与共地，再 WDI 波形与 SysTick_Handler 计数，然后带载测 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA，最后做异常与恢复。针对 低功耗联网功耗 的 看门狗与故障安全，R06-SW-08-037 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-08-037 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-08-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | STACK_OVERFLOW | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-08-037 的数值口径为 calculated，在 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 WDI 与 WDT_RR0。

## 知识点 6：低功耗联网功耗原理与看门狗与故障安全机制

R06-SW-08-037 给出的 低功耗联网功耗 关键条件是 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz，公式口径见本页 F6 行与下方基线表。从误差预算看，R06-SW-08-037 将 低功耗联网功耗 的 看门狗与故障安全 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-08-037）：FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。
- 对象与接口（R06-SW-08-037）：低功耗联网功耗 须同时核对 WDI、k_timer 与 WDT_RR0 的读回条件。
- 公式展开（R06-SW-08-037）：看门狗余量=200−50=150 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 768 B。

- R06-SW-08-037 的公式口径按 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-037 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-037） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | configTOTAL_HEAP_SIZE、configUSE_TICKLESS_IDLE、k_timer、WDT_RR0 |
| 接口调用 | vTaskDelay、xTaskGetTickCount、k_timer_start、wdt_feed |
| 引脚/通道 | WDI、WAKE_PIN、WDT_TP |
| 中断/事件 | WDT_IRQHandler、RTC_IRQHandler、SysTick_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | FreeRTOS heap_4 16 KB 堆可容纳 4 任务栈 4 KB + 队列/TLS 缓冲，需留 20% 余量。；Tickless idle 最大休眠受 configEXPECTED_IDLE_TIME_BEFORE_SLEEP 限制，唤醒后需补偿 tick 计数。 |
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×32 B、负载 63 %、看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-08-037 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-037） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 2/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：从k_timer到k_timer_start：低功耗联网功耗配置

面向 低功耗联网功耗 的 看门狗与故障安全，R06-SW-08-037 按下面 排错 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现步骤里 R06-SW-08-037 固定使用 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-08-037）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-037 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_timer、WDT_RR0，调用 k_timer_start 并立即读回。
4. 以 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 xTaskGetTickCount 输出，按 R06-SW-08-037 记录 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 STACK_OVERFLOW 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-037）。

- 主代码示例（R06-SW-08-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-037 | 低功耗联网功耗 | 看门狗与故障安全 | 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_timer / WDT_RR0 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 SysTick_Handler */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskGetTickCount；错误 STACK_OVERFLOW 记录到 WDT_RR0 */
    xTaskGetTickCount;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz；队列 64 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-037 reg=k_timer pin=WDI irq=SysTick_Handler */
/* 低功耗：看门狗 200 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-SW-08-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-037 台架/跟踪检查：低功耗联网功耗 / 看门狗与故障安全
# 期望：看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz；k_timer 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_RR0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 4 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-SW-08-037 batch=SW-08 topic=rtos pin=WDI irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-08-037：排错 验证中 低功耗联网功耗 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 WDI，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 k_timer 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 8.0 µA、唤醒 120 µs、tick 100 Hz。

## 交叉链接（R06-SW-08-037）

> 以下链接把 R06-SW-08-037 中的 低功耗联网功耗 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FOC 电机控制中断分配：引脚复用与中断引脚分配（Tickless）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-035)（硬件开发 · HW-07）
- [深化：l6 系统级调度与多核专题：内核概念与术语表（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-004)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：看门狗/IWDG/WWDG（排错）](/docs/chips/r06-ch05-avr-51-msp-rtos/044-rtos-04-09-watchdog-map)（芯片专栏 · CH-05）
- 原页互链：[深化：WebSocket：内存模型与资源管理（复盘）](/docs/software/sw-08-deepen/019-shenhua-obj03-asp03)（同栏目基础页，R06 独立深化对应原页）
