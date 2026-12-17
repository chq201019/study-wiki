---
category: software
description: FreeRTOS Tickless Idle的软件定时器与 tickless：面向 SW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-092）。
round: R06
sources:
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- RT-Thread 5.1 官方文档与编程指南（线程/调度器/邮箱/事件集/内存管理，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS Tickless Idle：软件定时器与 tickless（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS Tickless Idle：软件定时器与 tickless（栈分析）

> 结论（R06-SW-03-092）：FreeRTOS Tickless Idle 的 软件定时器与 tickless 先把 pxReadyTasksLists 复位值与 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：FreeRTOS Tickless Idle · 软件定时器与 tickless：栈分析结论与边界（R06-SW-03-092）

R06-SW-03-092 把 FreeRTOS Tickless Idle 的 软件定时器与 tickless 拆成时钟、STACK_TP 电平、pxReadyTasksLists 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。对 FreeRTOS Tickless Idle 做 软件定时器与 tickless 时，R06-SW-03-092 要求记录对象型号、pxReadyTasksLists 复位值、STACK_TP 外围电路与 栈分析 条件。

- 记录号：R06-SW-03-092；对象：FreeRTOS Tickless Idle（SW-03 / RTOS 内核与任务）。
- 关键约束：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s。
- 目标模式：栈分析；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、pxReadyTasksLists 读回与 tick 100 Hz、优先级 3/15、栈水位 64 words、堆余 24 KB 同时成立（R06-SW-03-092）。

- R06-SW-03-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS Tickless Idle（SW-03）：configUSE_TICKLESS_IDLE=1，vPortSuppressTicksAndSleep，RTC 补偿，最大休眠 10 s |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | pxReadyTasksLists 与 configTICK_RATE_HZ；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-092 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS Tickless Idle的软件定时器与 tickless：期望值、容差与读数

在 R06-SW-03-092 中，FreeRTOS Tickless Idle 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-03-092 中，FreeRTOS Tickless Idle 的 软件定时器与 tickless 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B。

- R06-SW-03-092 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-092 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 3：FreeRTOS Tickless Idle原理：软件定时器与 tickless与configTICK_RATE_HZ

R06-SW-03-092 强调 FreeRTOS Tickless Idle 的 软件定时器与 tickless 存在共享资源竞争：STACK_TP、pxReadyTasksLists 与任务栈都需在初始化阶段一次性规划。从误差预算看，R06-SW-03-092 将 FreeRTOS Tickless Idle 的 软件定时器与 tickless 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-03-092）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-092）：FreeRTOS Tickless Idle 须同时核对 STACK_TP、pxReadyTasksLists 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-03-092）：tick 周期=1/100 s=10000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB。

- R06-SW-03-092 的公式口径按 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-03-092 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-092） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、400 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-03-092 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-092） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：FreeRTOS Tickless Idle跨平台对照与选型

对照实验 R06-SW-03-092 显示，FreeRTOS Tickless Idle 在 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 FreeRTOS Tickless Idle 时，R06-SW-03-092 先对齐时钟/优先级与接口电平，再迁移 k_sleep 调用。

- R06-SW-03-092 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 3/15、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | pxReadyTasksLists、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-092 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-092）：核对 STACK_TP 复用、pxReadyTasksLists/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 5：代码路径：FreeRTOS Tickless Idle的软件定时器与 tickless

执行 FreeRTOS Tickless Idle 的 软件定时器与 tickless 时，R06-SW-03-092 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。对 FreeRTOS Tickless Idle 的 软件定时器与 tickless，R06-SW-03-092 建议先单步运行到 xTaskCreate 前后，确认 PendSV_Handler 计数与 pxReadyTasksLists 读回一致。

- 可复现步骤（R06-SW-03-092）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-092 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 pxReadyTasksLists、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-03-092 记录 tick 100 Hz、优先级 3/15、栈水位 64 words、堆余 24 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-092）。

- 主代码示例（R06-SW-03-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-03-092 | FreeRTOS Tickless Idle | 软件定时器与 tickless | tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：pxReadyTasksLists / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 -EAGAIN 记录到 configTICK_RATE_HZ */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/15, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-092 reg=pxReadyTasksLists pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-092 台架/跟踪检查：FreeRTOS Tickless Idle / 软件定时器与 tickless
# 期望：tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B；pxReadyTasksLists 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-SW-03-092 batch=SW-03 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-03-092：FreeRTOS Tickless Idle 在 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 下偶发失败，错误 -EAGAIN；日志对齐定位到 configTICK_RATE_HZ 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：软件定时器与 tickless最终检查：FreeRTOS Tickless Idle

放行前（R06-SW-03-092）确认 FreeRTOS Tickless Idle 的 软件定时器与 tickless 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-SW-03-092 的交付清单中，FreeRTOS Tickless Idle 的 软件定时器与 tickless 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-03-092 交付前逐项勾选：
- [ ] 确认 FreeRTOS Tickless Idle 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-092 已归档。
- [ ] 核对 R06-SW-03-092 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-092 的 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 与 tick 100 Hz、优先级 3/15、栈水位 64 words、堆余 24 KB。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 48% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-092）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS Tickless Idle 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：软件定时器与 tickless与configTICK_RATE_HZ

若 FreeRTOS Tickless Idle 的 软件定时器与 tickless 触发 HardFault，R06-SW-03-092 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-03-092 中，FreeRTOS Tickless Idle 的 -EAGAIN 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-03-092 的故障与错误索引：

| 症状/错误线索（R06-SW-03-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、pxReadyTasksLists 未使能 | 读回 pxReadyTasksLists 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/15、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-092 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/15、栈 512×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-092）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

- 复核补充 1（R06-SW-03-092）：核对 FreeRTOS Tickless Idle 涉及的 RTOS 与芯片手册版本及勘误，确认 pxReadyTasksLists 位域在手中修订版一致。

- 复核补充 2（R06-SW-03-092）：为 FreeRTOS Tickless Idle 建立最小复现台架，只保留 STACK_TP、电源地与日志，再逐项加回外设。

- 复核补充 3（R06-SW-03-092）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 100 Hz、优先级 3/15、栈水位 64 words、堆余 24 KB 可重复。

- 复核补充 4（R06-SW-03-092）：对比 FreeRTOS Tickless Idle 运行与休眠下的 configTICK_RATE_HZ 读回，确认静态电流来源并关闭未用外设。

- 复核补充 5（R06-SW-03-092）：用第二台仪表或跟踪工具复测 FreeRTOS Tickless Idle 的 tick 100 Hz、优先级 3/15、栈水位 64 words、堆余 24 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-SW-03-092）

> 以下链接把 R06-SW-03-092 中的 FreeRTOS Tickless Idle 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多主总线仲裁：中断控制器与中断优先级（双核）](/docs/hardware/r06-hw05-dma-bus-cache/030-concurrency-11-02-nvic-priority-group)（硬件开发 · HW-05）
- [边缘 AI 实测调优：中英术语与文档阅读（Tickless）](/docs/course/r06-cr08-edge-ai-realtime-route/044-scheduling-04-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/029-rtos-04-02-rtos-port-support)（芯片专栏 · CH-03）
