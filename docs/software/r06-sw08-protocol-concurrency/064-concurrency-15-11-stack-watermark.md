---
category: software
description: 协议并发死锁定位的栈水位与溢出检测：面向 SW-08 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-08-101）。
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
- topic/concurrency
- concurrency
- topic/stack
- stack
- topic/queue
- queue
- platform/rtos
- new
title: 协议并发死锁定位：栈水位与溢出检测（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 协议并发死锁定位：栈水位与溢出检测（清单）

> 实测导向（R06-SW-08-101）：协议并发死锁定位 的 栈水位与溢出检测 采用 calculated 口径，数值条件为 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs，禁止把计算值当实测。

## 知识点 1：边界先行：协议并发死锁定位的栈水位与溢出检测（R06-SW-08-101）

对 协议并发死锁定位 做 栈水位与溢出检测 时，R06-SW-08-101 要求记录对象型号、k_sem 复位值、SPIN_TP 外围电路与 清单 条件。对 协议并发死锁定位 的 栈水位与溢出检测，R06-SW-08-101 先把 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-08-101；对象：协议并发死锁定位（SW-08 / 并发同步与通信）。
- 关键约束：tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：SPIN_TP 波形、k_sem 读回与 队列 64×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-08-101）。

- R06-SW-08-101 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 协议并发死锁定位（SW-08）：tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | k_sem 与 EventGroup_t；接口调用 k_sem_take / xSemaphoreTake |
| F4 引脚/通道 | SPIN_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -ETIMEDOUT；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-08-101 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：协议并发死锁定位的栈水位与溢出检测

若把 协议并发死锁定位 的 栈水位与溢出检测 写成初始化序列，R06-SW-08-101 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-SW-08-101）：协议并发死锁定位 的 栈水位与溢出检测 要覆盖创建、就绪、阻塞、恢复四类事件，-ETIMEDOUT 只是可观测表象之一。

- 平台事实（R06-SW-08-101）：FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。
- 对象与接口（R06-SW-08-101）：协议并发死锁定位 须同时核对 SPIN_TP、k_sem 与 EventGroup_t 的读回条件。
- 公式展开（R06-SW-08-101）：队列容量=64×4=256 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-08-101 的公式口径按 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-08-101 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-08-101） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | Queue_t、k_sem、k_mutex、EventGroup_t |
| 接口调用 | xQueueCreate、xSemaphoreTake、k_sem_take、k_mutex_lock |
| 引脚/通道 | MUTEX_TP、QUEUE_TP、SPIN_TP |
| 中断/事件 | PendSV_Handler、DMA_IRQHandler、UART_IRQHandler |
| 错误/边界 | errQUEUE_FULL、pdFALSE、-ETIMEDOUT |
| 平台事实 | FreeRTOS 队列/信号量/互斥量全部基于队列机制，互斥量带优先级继承，ISR 使用 FromISR API。；Zephyr k_sem 计数上限 0–UINT_MAX，k_mutex 支持优先级继承与递归锁定，k_msgq 定长消息队列。 |
| 关键数值 | 1.8 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×4 B、负载 63 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-08-101 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-08-101） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 16/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：协议并发死锁定位的清单证据链与复盘（R06-SW-08-101）

维护窗口内复核 协议并发死锁定位 的 栈水位与溢出检测，R06-SW-08-101 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。量产前复核 协议并发死锁定位，R06-SW-08-101 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-08-101 交付前逐项勾选：
- [ ] 确认 协议并发死锁定位 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-08-101 已归档。
- [ ] 核对 R06-SW-08-101 的 SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sem 与 EventGroup_t，确认 k_sem_take 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-08-101 的 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 64×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 63% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存 R06-SW-08-101 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-08-101 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-08-101）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 协议并发死锁定位 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：协议并发死锁定位的清单版本差异与兼容

把 协议并发死锁定位 的 栈水位与溢出检测 与其他方案对照时，R06-SW-08-101 比较 k_sem、k_sem_take、延迟、功耗与物料成本，而非只看引脚数。从选型看，R06-SW-08-101 认为 协议并发死锁定位 适合 清单 场景的前提是 tcpip_thread 等应用回调阻塞 1.2 s，拆分工作队列解耦；条件变化需重算 队列 64×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 余量。

- R06-SW-08-101 的跨平台与替代方案对照：

| 对照维度（R06-SW-08-101） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sem_take + SPIN_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 队列 64×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sem、PendSV_Handler 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-08-101 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 回归 k_sem_take 与 -ETIMEDOUT。

- 兼容提醒（R06-SW-08-101）：核对 SPIN_TP 复用、k_sem/EventGroup_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的协议并发死锁定位

测 协议并发死锁定位 的 栈水位与溢出检测 时，R06-SW-08-101 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-08-101 中，协议并发死锁定位 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-08-101 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-08-101） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-08-101 的数值口径为 calculated，在 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 SPIN_TP 与 EventGroup_t。

## 知识点 6：栈水位与溢出检测实操：协议并发死锁定位接线与初始化

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 k_sem_take 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-08-101）。R06-SW-08-101 提供的命令仅用于教学台架，运行前核对 FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-08-101）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-08-101 的 SW-08 基线与 2026-12-17 资料版本。
2. 核对 SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sem、EventGroup_t，调用 k_sem_take 并立即读回。
4. 以 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 SPIN_TP 波形或日志与 xSemaphoreTake 输出，按 R06-SW-08-101 记录 队列 64×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-08-101）。

- 主代码示例（R06-SW-08-101，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-08-101 | 协议并发死锁定位 | 栈水位与溢出检测 | 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    16
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sem / EventGroup_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：SPIN_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sem_take */
k_sem_take;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xSemaphoreTake；错误 -ETIMEDOUT 记录到 EventGroup_t */
    xSemaphoreTake;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=16/31, stack=384 words (1536 B) */
    /* 条件：队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / errQUEUE_FULL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-08-101 reg=k_sem pin=SPIN_TP irq=PendSV_Handler */
/* 同步：队列 64x4 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-SW-08-101，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-08-101 台架/跟踪检查：协议并发死锁定位 / 栈水位与溢出检测
# 期望：队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs；k_sem 读回与写入一致，SPIN_TP 波形/电平正常
# 若失败：先查 EventGroup_t 状态位、-ETIMEDOUT 与 errQUEUE_FULL，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-08-101 batch=SW-08 topic=concurrency pin=SPIN_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-08-101：清单 验证中 协议并发死锁定位 触发“-ETIMEDOUT”；现场先量 1.8 V 与 SPIN_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_sem 发现配置位未生效，修正后恢复 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs。

## 知识点 7：异常定位：协议并发死锁定位的-ETIMEDOUT

若 协议并发死锁定位 的 栈水位与溢出检测 触发 HardFault，R06-SW-08-101 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-08-101 中，协议并发死锁定位 的 栈水位与溢出检测 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-08-101 的故障与错误索引：

| 症状/错误线索（R06-SW-08-101） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | SPIN_TP 复用、时钟未起、k_sem 未使能 | 读回 k_sem 与 EventGroup_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、SPIN_TP 波形与 k_sem_take 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-08-101 的边界测试覆盖 队列 64×4 B、锁持有 4.0 ms、临界区 8.0 µs 与 -ETIMEDOUT / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-08-101）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 -ETIMEDOUT 与 errQUEUE_FULL；修复前后写回复盘表。

## 交叉链接（R06-SW-08-101）

> 以下链接把 R06-SW-08-101 中的 协议并发死锁定位 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK Zephyr 中断与 RTC：晶振频偏与时钟抖动（负载）](/docs/hardware/r06-hw01-rtos-board-intro/122-isr-priority-08-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [l5–l7 系统与实时性导学：栈溢出与故障实验（Tickless）](/docs/course/r06-cr03-level-rtos-guides/012-scheduling-03-13-stack-fault-lab)（课程路线 · CR-03）
- [深化：STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-028)（芯片专栏 · CH-01）
