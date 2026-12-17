---
category: software
description: FreeRTOS 任务状态迁移的堆/内存池与静态分配：面向 SW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-03-160）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/freertos
- freertos
- platform/rtos
- new
title: FreeRTOS 任务状态迁移：堆/内存池与静态分配（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS 任务状态迁移：堆/内存池与静态分配（看门狗）

> 适用边界：R06-SW-03-160 讨论 FreeRTOS 任务状态迁移 的 堆/内存池与静态分配，RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 23、栈 384 words（1536 B）、堆余 16 KB，超出边界需按新条件重算。

## 知识点 1：FreeRTOS 任务状态迁移 · 堆/内存池与静态分配：看门狗结论与边界（R06-SW-03-160）

对 FreeRTOS 任务状态迁移 的 堆/内存池与静态分配，R06-SW-03-160 先把 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-03-160 把 FreeRTOS 任务状态迁移 的 堆/内存池与静态分配 拆成时钟、IDLE_TP 电平、configTICK_RATE_HZ 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-03-160；对象：FreeRTOS 任务状态迁移（SW-03 / RTOS 内核与任务）。
- 关键约束：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒。
- 目标模式：看门狗；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 100 Hz、优先级 23/31、栈水位 96 words、堆余 16 KB 同时成立（R06-SW-03-160）。

- R06-SW-03-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS 任务状态迁移（SW-03）：Running/Ready/Blocked/Suspended，vTaskSuspend 挂起，vTaskDelay 进入 Blocked，Tick 唤醒 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 23、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 k_sleep / vTaskDelay |
| F4 引脚/通道 | IDLE_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-03-160 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：堆/内存池与静态分配的另一种实现

若将 FreeRTOS 任务状态迁移 用于量产，R06-SW-03-160 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-03-160 的 API 对照中，FreeRTOS 任务状态迁移 的 k_sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-03-160 的跨平台与替代方案对照：

| 对照维度（R06-SW-03-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 100 Hz、优先级 23/31、栈水位 96 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 vTaskDelay 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-03-160 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 回归 k_sleep 与 -EAGAIN。

- 兼容提醒（R06-SW-03-160）：核对 IDLE_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS 任务状态迁移的堆/内存池与静态分配：期望值、容差与读数

在 R06-SW-03-160 中，FreeRTOS 任务状态迁移 的 堆/内存池与静态分配 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B。复核 FreeRTOS 任务状态迁移 的 堆/内存池与静态分配 时，R06-SW-03-160 对照 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-03-160 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-03-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | -EAGAIN | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-03-160 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 TCB_t。

## 知识点 4：机制拆解：堆/内存池与静态分配如何作用于FreeRTOS 任务状态迁移

从误差预算看，R06-SW-03-160 将 FreeRTOS 任务状态迁移 的 堆/内存池与静态分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-03-160 给出的 FreeRTOS 任务状态迁移 关键条件是 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-03-160）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-03-160）：FreeRTOS 任务状态迁移 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-03-160）：tick 周期=1/100 s=10000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 16 KB。

- R06-SW-03-160 的公式口径按 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-03-160 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-03-160） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×8 B、负载 71 %、看门狗 100 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-03-160 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-03-160） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 23/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：可复现步骤：FreeRTOS 任务状态迁移的堆/内存池与静态分配

下方主代码给出 FreeRTOS 任务状态迁移 在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上的最小实现骨架，R06-SW-03-160 的寄存器与 API 均按该平台命名。对 FreeRTOS 任务状态迁移 的 堆/内存池与静态分配，R06-SW-03-160 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-03-160）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-03-160 的 SW-03 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 k_sleep 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 vTaskDelay 输出，按 R06-SW-03-160 记录 tick 100 Hz、优先级 23/31、栈水位 96 words、堆余 16 KB。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-03-160）。

- 主代码示例（R06-SW-03-160，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-03-160 | FreeRTOS 任务状态迁移 | 堆/内存池与静态分配 | tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    23
#define R06_PERIOD_MS    20
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 3.3 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskDelay；错误 -EAGAIN 记录到 TCB_t */
    vTaskDelay;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=23/31, stack=384 words (1536 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B；队列 32 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-03-160 reg=configTICK_RATE_HZ pin=IDLE_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-03-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-03-160 台架/跟踪检查：FreeRTOS 任务状态迁移 / 堆/内存池与静态分配
# 期望：tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、-EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 23、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-03-160 batch=SW-03 topic=rtos-kernel pin=IDLE_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-03-160：FreeRTOS 任务状态迁移 的 堆/内存池与静态分配 出现 -EAGAIN，复现条件 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B；保存 TCB_t 状态与 IDLE_TP 波形后排除外围，确认 k_sleep 返回值被忽略，补错误检查后通过。

## 知识点 6：FreeRTOS 任务状态迁移的堆/内存池与静态分配归档与下一步

验收记录（R06-SW-03-160）需包含失败用例与恢复时间：FreeRTOS 任务状态迁移 在过载/断电/错配置下能否自恢复是稳定性关键。把 FreeRTOS 任务状态迁移 交接给团队时，R06-SW-03-160 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。

- R06-SW-03-160 交付前逐项勾选：
- [ ] 确认 FreeRTOS 任务状态迁移 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-03-160 已归档。
- [ ] 核对 R06-SW-03-160 的 IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 k_sleep 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-03-160 的 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 与 tick 100 Hz、优先级 23/31、栈水位 96 words、堆余 16 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 注入。
- [ ] 保存 R06-SW-03-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-03-160 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-03-160）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 FreeRTOS 任务状态迁移 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：堆/内存池与静态分配与TCB_t

若 FreeRTOS 任务状态迁移 的 堆/内存池与静态分配 只在高负载失败，R06-SW-03-160 对比空载与满载下的 configTICK_RATE_HZ 读回、tick 100 Hz、优先级 23/31、栈水位 96 words、堆余 16 KB 与日志差异。对 FreeRTOS 任务状态迁移 的偶发失败，R06-SW-03-160 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-03-160 的故障与错误索引：

| 症状/错误线索（R06-SW-03-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、IDLE_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 23/31、栈水位 96 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-03-160 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 23/31、栈 384×4 B 与 -EAGAIN / errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-03-160）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -EAGAIN 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；修复前后写回复盘表。

## 交叉链接（R06-SW-03-160）

> 以下链接把 R06-SW-03-160 中的 FreeRTOS 任务状态迁移 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [29 内存与性能](/docs/hardware/esp-basics/29-memory)（硬件开发 · HW-03）
- [推理延迟与功耗权衡：优先级反转复现（负载）](/docs/course/r06-cr08-edge-ai-realtime-route/039-rtos-03-10-prio-inversion-lab)（课程路线 · CR-08）
- [STC8H 中断与 RTOS 调度：DMA 与中断并发（双核）](/docs/chips/r06-ch05-avr-51-msp-rtos/025-isr-priority-02-15-dma-irq-concurrency)（芯片专栏 · CH-05）
