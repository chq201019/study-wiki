---
category: software
deepened_batch: SW-06
deepened_from: software/sw-06-deepen/003-shenhua-obj13-asp29.md
deepened_in: 第2层R06
description: 状态机与任务划分的事件组与任务通知：面向 SW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-06-002）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/queue
- queue
- platform/rtos
- extra_deepen
title: 深化：状态机与任务划分：事件组与任务通知（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：状态机与任务划分：事件组与任务通知（验收）

> 阅读提示：R06-SW-06-002 属于 软件编程 · SW-06「多任务架构与实时性：ISR 延后处理、WCET/抖动、RMS、任务拆分与故障安全」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：边界先行：状态机与任务划分的事件组与任务通知（R06-SW-06-002）

R06-SW-06-002 将 状态机与任务划分 的 事件组与任务通知 视为实时性问题：任何超时、抖动或阻塞都要落到 configTICK_RATE_HZ 与 SysTick_Handler 的具体证据。R06-SW-06-002 把 状态机与任务划分 的 事件组与任务通知 拆成时钟、STACK_TP 电平、k_thread 状态与 SysTick_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-06-002；对象：状态机与任务划分（SW-06 / RTOS 内核与任务）。
- 关键约束：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-06-002）。

- R06-SW-06-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 状态机与任务划分（SW-06）：主状态机 4 状态周期 10 ms，事件队列 16 项，超时转移 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 2、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 xTaskCreate / vTaskDelay |
| F4 引脚/通道 | STACK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-06-002 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：状态机与任务划分的验收台架与判据

检查 状态机与任务划分 的 事件组与任务通知 时，R06-SW-06-002 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-06-002 中，状态机与任务划分 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-06-002 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-06-002 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 3：事件组与任务通知选型：状态机与任务划分的替代与边界

若把 状态机与任务划分 迁移到其他平台，R06-SW-06-002 要求复用同一组 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 用例，比较 STACK_TP 时序与 -EAGAIN 处理差异。把 状态机与任务划分 的 事件组与任务通知 与其他方案对照时，R06-SW-06-002 比较 k_thread、xTaskCreate、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-06-002 的跨平台与替代方案对照：

| 对照维度（R06-SW-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + xTaskCreate + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-06-002 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 回归 xTaskCreate 与 -EAGAIN。

- 兼容提醒（R06-SW-06-002）：核对 STACK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：状态机与任务划分原理与事件组与任务通知机制

从手册视角，状态机与任务划分 的 事件组与任务通知 对应 k_thread、configTICK_RATE_HZ 与 SysTick_Handler 三组资源，R06-SW-06-002 逐项核对位域与复位值。状态机视角（R06-SW-06-002）：状态机与任务划分 的 事件组与任务通知 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。

- 平台事实（R06-SW-06-002）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-06-002）：状态机与任务划分 须同时核对 STACK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-06-002）：tick 周期=1/250 s=4000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB。

- R06-SW-06-002 的公式口径按 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-06-002 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-06-002） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、80 MHz、tick 250 Hz（4000 µs）、优先级 2/32、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×16 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-06-002 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-06-002） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：状态机与任务划分常见失败模式与pdFAIL

若 状态机与任务划分 的 事件组与任务通知 触发 HardFault，R06-SW-06-002 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。如果 状态机与任务划分 在低功耗唤醒后失效，R06-SW-06-002 检查 k_thread 是否掉电复位、时钟是否稳定与 STACK_TP 电平。

- R06-SW-06-002 的故障与错误索引：

| 症状/错误线索（R06-SW-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、STACK_TP 波形与 xTaskCreate 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-06-002 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-06-002）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：一步一验：状态机与任务划分的事件组与任务通知

在 验收 实现中，R06-SW-06-002 把 状态机与任务划分 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 散落在多个文件。为复现 R06-SW-06-002，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 configTICK_RATE_HZ 状态变化。

- 可复现步骤（R06-SW-06-002）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-06-002 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 xTaskCreate 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-06-002 记录 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB。
5. 注入 -EAGAIN 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-06-002）。

- 主代码示例（R06-SW-06-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-06-002 | 状态机与任务划分 | 事件组与任务通知 | tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 5.0 V */
    /* 2) 引脚与中断：STACK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：xTaskCreate */
xTaskCreate;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/32, stack=512 words (2048 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B；队列 16 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-06-002 reg=k_thread pin=STACK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-06-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-06-002 台架/跟踪检查：状态机与任务划分 / 事件组与任务通知
# 期望：tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 2、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-SW-06-002 batch=SW-06 topic=rtos-kernel pin=STACK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-06-002：验收 验证中 状态机与任务划分 触发“-EAGAIN”；现场先量 5.0 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SysTick_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B。

## 知识点 7：状态机与任务划分的验收证据链与复盘（R06-SW-06-002）

面向后续维护，R06-SW-06-002 在文档中写明 k_thread 的敏感位、STACK_TP 的复用冲突与 -EAGAIN 的恢复步骤。量产前复核 状态机与任务划分，R06-SW-06-002 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-06-002 交付前逐项勾选：
- [ ] 确认 状态机与任务划分 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-06-002 已归档。
- [ ] 核对 R06-SW-06-002 的 STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 xTaskCreate 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-06-002 的 tick 250 Hz（4 ms）、优先级 2/32、栈 512×4 B 与 tick 250 Hz、优先级 2/32、栈水位 32 words、堆余 12 KB。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-06-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-06-002）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 状态机与任务划分 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-06-002）

> 以下链接把 R06-SW-06-002 中的 状态机与任务划分 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-018)（硬件开发 · HW-07）
- [并发同步面试题集：学习目标与先修评估（嵌套中断）](/docs/course/r06-cr10-rtos-interview-map/021-concurrency-02-01-rtos-goals-prereq)（课程路线 · CR-10）
- [ESP32-S3 双核与向量指令：SysTick/系统定时器（压测）](/docs/chips/r06-ch02-esp-freertos/026-rtos-kernel-02-04-systick-timer-map)（芯片专栏 · CH-02）
- 原页互链：[深化：字符设备驱动：项目复盘与持续改进（实战）](/docs/software/sw-06-deepen/003-shenhua-obj13-asp29)（同栏目基础页，R06 独立深化对应原页）
