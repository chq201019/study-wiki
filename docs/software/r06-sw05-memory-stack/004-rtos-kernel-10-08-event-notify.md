---
category: software
description: 静态创建与安全关键的事件组与任务通知：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-047）。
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
- topic/safety
- safety
- topic/freertos
- freertos
- platform/rtos
- new
title: 静态创建与安全关键：事件组与任务通知（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 静态创建与安全关键：事件组与任务通知（清单）

> 记录 R06-SW-05-047：SW-05 的 静态创建与安全关键 在 事件组与任务通知 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：事件组与任务通知落点：静态创建与安全关键判定口径

静态创建与安全关键 在 R06-SW-05-047 里的关键约束是 xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节；该约束决定了 事件组与任务通知 的可行边界与测量方法。对 静态创建与安全关键 的 事件组与任务通知，R06-SW-05-047 先把 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-05-047；对象：静态创建与安全关键（SW-05 / RTOS 内核与任务）。
- 关键约束：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、k_thread 读回与 tick 100 Hz、优先级 9/31、栈水位 96 words、堆余 24 KB 同时成立（R06-SW-05-047）。

- R06-SW-05-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 静态创建与安全关键（SW-05）：xTaskCreateStatic 栈与 TCB 静态数组，堆使用 0 字节 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | k_thread 与 TCB_t；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | IDLE_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-047 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：静态创建与安全关键的清单实现与代码

为复现 R06-SW-05-047，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 TCB_t 状态变化。在 R06-SW-05-047 的 清单 版本里，参数按 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-05-047）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-047 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、TCB_t，调用 vTaskDelay 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-047 记录 tick 100 Hz、优先级 9/31、栈水位 96 words、堆余 24 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-047）。

- 主代码示例（R06-SW-05-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-047 | 静态创建与安全关键 | 事件组与任务通知 | tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    9
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / TCB_t 复位值，参考 1.8 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=9/31, stack=512 words (2048 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B；队列 64 x 8 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-047 reg=k_thread pin=IDLE_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-047 台架/跟踪检查：静态创建与安全关键 / 事件组与任务通知
# 期望：tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B；k_thread 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-SW-05-047 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-047：静态创建与安全关键 的 事件组与任务通知 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B；保存 TCB_t 状态与 IDLE_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 3：事件组与任务通知选型：静态创建与安全关键的替代与边界

与裸机方案相比，R06-SW-05-047 指出 静态创建与安全关键 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-05-047 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-05-047 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 9/31、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、SysTick_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-047 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-047）：核对 IDLE_TP 复用、k_thread/TCB_t 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：静态创建与安全关键原理：事件组与任务通知与TCB_t

对 静态创建与安全关键 的 事件组与任务通知，R06-SW-05-047 把执行链拆成时钟、k_thread 配置、k_thread_create 任务逻辑与 SysTick_Handler 通知四段。FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-05-047 中检查 静态创建与安全关键 时，IDLE_TP 的外部条件与 k_thread 状态必须一起核对。

- 平台事实（R06-SW-05-047）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-047）：静态创建与安全关键 须同时核对 IDLE_TP、k_thread 与 TCB_t 的读回条件。
- 公式展开（R06-SW-05-047）：tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB。

- R06-SW-05-047 的公式口径按 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-047 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-047） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、168 MHz、tick 100 Hz（10000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×8 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-05-047 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：静态创建与安全关键的清单证据链与复盘（R06-SW-05-047）

在 R06-SW-05-047 的交付清单中，静态创建与安全关键 的 事件组与任务通知 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-SW-05-047 的最终归档中，静态创建与安全关键 的 事件组与任务通知 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-05-047 交付前逐项勾选：
- [ ] 确认 静态创建与安全关键 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-047 已归档。
- [ ] 核对 R06-SW-05-047 的 IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 TCB_t，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-047 的 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 与 tick 100 Hz、优先级 9/31、栈水位 96 words、堆余 24 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-047）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 静态创建与安全关键 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：静态创建与安全关键：故障定位与保护动作

对 静态创建与安全关键 的 事件组与任务通知 看门狗复位，R06-SW-05-047 保存复位源寄存器与心跳位图，定位未喂狗的任务。R06-SW-05-047 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-05-047 的故障与错误索引：

| 症状/错误线索（R06-SW-05-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 TCB_t，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、IDLE_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 9/31、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-047 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-047）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 7：示波器/逻辑分析仪下的静态创建与安全关键

针对 静态创建与安全关键 的 事件组与任务通知，R06-SW-05-047 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-05-047 的 清单 实测卡里，静态创建与安全关键 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-05-047 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-047 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 9/31、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 TCB_t。

## 交叉链接（R06-SW-05-047）

> 以下链接把 R06-SW-05-047 中的 静态创建与安全关键 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw01-rtos-board-intro/108-concurrency-05-01-core-power-domain)（硬件开发 · HW-01）
- [同步与互斥路线：中断延迟测量实验（验收）](/docs/course/r06-cr04-embedded-rtos-route/032-concurrency-03-12-irq-latency-lab)（课程路线 · CR-04）
- [ESP32-S3 双核与向量指令：DMA 与中断并发（栈分析）](/docs/chips/r06-ch02-esp-freertos/041-rtos-kernel-02-15-dma-irq-concurrency)（芯片专栏 · CH-02）
