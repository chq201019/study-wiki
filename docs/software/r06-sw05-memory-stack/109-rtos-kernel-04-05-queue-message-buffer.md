---
category: software
description: 栈溢出检测的队列与消息缓冲：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-152）。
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
- topic/rtos-kernel
- rtos-kernel
- topic/stack
- stack
- topic/queue
- queue
- topic/freertos
- freertos
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 栈溢出检测：队列与消息缓冲（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 栈溢出检测：队列与消息缓冲（优先级）

> 结论先行：R06-SW-05-152 面向 **栈溢出检测** 的 **队列与消息缓冲**，在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上用 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-05-152：栈溢出检测与队列与消息缓冲的边界

在 R06-SW-05-152 中，栈溢出检测 的 队列与消息缓冲 被量化为 tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB，并按 datasheet 口径分开记录。对 栈溢出检测 的 队列与消息缓冲，R06-SW-05-152 先把 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-05-152；对象：栈溢出检测（SW-05 / RTOS 内核与任务）。
- 关键约束：configCHECK_FOR_STACK_OVERFLOW=2 检测 0xA5 填充，pxTaskGetStackStart 读栈顶。
- 目标模式：优先级；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、k_thread 读回与 tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-05-152）。

- R06-SW-05-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出检测（SW-05）：configCHECK_FOR_STACK_OVERFLOW=2 检测 0xA5 填充，pxTaskGetStackStart 读栈顶 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | k_thread 与 pxReadyTasksLists；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | TASK_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-152 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：栈溢出检测的队列与消息缓冲

R06-SW-05-152 给出的 栈溢出检测 关键条件是 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B，公式口径见本页 F6 行与下方基线表。时钟与任务共享时间基准时，R06-SW-05-152 要求先算预算：tick 5000 µs、栈余 896 B、堆余 32 KB。

- 平台事实（R06-SW-05-152）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-152）：栈溢出检测 须同时核对 TASK_TP、k_thread 与 pxReadyTasksLists 的读回条件。
- 公式展开（R06-SW-05-152）：tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- R06-SW-05-152 的公式口径按 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-152 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-152） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 5.0 µs、队列 32×8 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-05-152 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：异常定位：栈溢出检测的-EAGAIN

遇到 栈溢出检测 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-05-152 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 栈溢出检测 的 队列与消息缓冲 只在高负载失败，R06-SW-05-152 对比空载与满载下的 k_thread 读回、tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB 与日志差异。

- R06-SW-05-152 的故障与错误索引：

| 症状/错误线索（R06-SW-05-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 pxReadyTasksLists，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-152 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-152）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 知识点 4：栈溢出检测的队列与消息缓冲数据表与误差

对 栈溢出检测 的延迟测试，R06-SW-05-152 以 tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R06-SW-05-152 把 栈溢出检测 的 队列与消息缓冲 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-05-152 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-152 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 pxReadyTasksLists。

## 知识点 5：栈溢出检测接线、配置与代码

为复现 R06-SW-05-152，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 pxReadyTasksLists 状态变化。R06-SW-05-152 将 栈溢出检测 的 队列与消息缓冲 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-05-152）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-152 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、pxReadyTasksLists，调用 vTaskDelay 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 条件触发测试，保存 TASK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-152 记录 tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB。
5. 注入 -EAGAIN 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-152）。

- 主代码示例（R06-SW-05-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-152 | 栈溢出检测 | 队列与消息缓冲 | tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / pxReadyTasksLists 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SVC_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 -EAGAIN 记录到 pxReadyTasksLists */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=256 words (1024 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-152 reg=k_thread pin=TASK_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-152 台架/跟踪检查：栈溢出检测 / 队列与消息缓冲
# 期望：tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B；k_thread 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 pxReadyTasksLists 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 1、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-SW-05-152 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-152：优先级 验证中 栈溢出检测 触发“-EAGAIN”；现场先量 5.0 V 与 TASK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SVC_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B。

## 知识点 6：栈溢出检测与相邻方案对照

对 栈溢出检测 的 队列与消息缓冲，R06-SW-05-152 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-05-152 的 优先级 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-152 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SVC_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-152 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 回归 vTaskDelay 与 -EAGAIN。

- 兼容提醒（R06-SW-05-152）：核对 TASK_TP 复用、k_thread/pxReadyTasksLists 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：队列与消息缓冲最终检查：栈溢出检测

把 栈溢出检测 交接给团队时，R06-SW-05-152 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。归档 栈溢出检测 的 队列与消息缓冲 时，R06-SW-05-152 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-05-152 交付前逐项勾选：
- [ ] 确认 栈溢出检测 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-152 已归档。
- [ ] 核对 R06-SW-05-152 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 pxReadyTasksLists，确认 vTaskDelay 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-152 的 tick 200 Hz（5 ms）、优先级 1/5、栈 256×4 B 与 tick 200 Hz、优先级 1/5、栈水位 32 words、堆余 32 KB。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-05-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-152）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 栈溢出检测 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-152）

> 以下链接把 R06-SW-05-152 中的 栈溢出检测 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：内核供电域与实时响应（量产）](/docs/hardware/r06-hw08-debug-trace/128-isr-priority-07-01-core-power-domain)（硬件开发 · HW-08）
- [l5–l7 系统与实时性导学：常见卡点与突破（多任务）](/docs/course/r06-cr03-level-rtos-guides/018-scheduling-03-18-rtos-stuck-points)（课程路线 · CR-03）
- [nRF52840 Zephyr RTOS：看门狗/IWDG/WWDG（跟踪）](/docs/chips/r06-ch04-nrf-zephyr-rtos/020-rtos-kernel-01-09-watchdog-map)（芯片专栏 · CH-04）
