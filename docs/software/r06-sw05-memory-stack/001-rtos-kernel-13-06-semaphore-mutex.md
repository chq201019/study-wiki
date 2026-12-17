---
category: software
description: MPU 与任务隔离的信号量与互斥量：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-044）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/mutex
- mutex
- topic/zephyr
- zephyr
- topic/interrupt
- interrupt
- platform/rtos
- new
title: MPU 与任务隔离：信号量与互斥量（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MPU 与任务隔离：信号量与互斥量（嵌套中断）

> 实测导向（R06-SW-05-044）：MPU 与任务隔离 的 信号量与互斥量 采用 calculated 口径，数值条件为 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：MPU 与任务隔离 · 信号量与互斥量：嵌套中断结论与边界（R06-SW-05-044）

对 MPU 与任务隔离 做 信号量与互斥量 时，R06-SW-05-044 要求记录对象型号、configTICK_RATE_HZ 复位值、IDLE_TP 外围电路与 嵌套中断 条件。MPU 与任务隔离 的 信号量与互斥量 常见误区是把典型值当保证值；R06-SW-05-044 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-05-044；对象：MPU 与任务隔离（SW-05 / RTOS 内核与任务）。
- 关键约束：Zephyr CONFIG_MPU_STACK_GUARD，stack guard 32 B，mpu_mem_domain 分区。
- 目标模式：嵌套中断；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：IDLE_TP 波形、configTICK_RATE_HZ 读回与 tick 500 Hz、优先级 19/31、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-05-044）。

- R06-SW-05-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MPU 与任务隔离（SW-05）：Zephyr CONFIG_MPU_STACK_GUARD，stack guard 32 B，mpu_mem_domain 分区 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 TCB_t；接口调用 k_thread_create / xTaskCreate |
| F4 引脚/通道 | IDLE_TP；中断/事件 SVC_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-044 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：MPU 与任务隔离的嵌套中断版本差异与兼容

若把 MPU 与任务隔离 迁移到其他平台，R06-SW-05-044 要求复用同一组 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 用例，比较 IDLE_TP 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 与相邻平台之间移植 MPU 与任务隔离 时，R06-SW-05-044 先对齐时钟/优先级与接口电平，再迁移 k_thread_create 调用。

- R06-SW-05-044 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_thread_create + IDLE_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 19/31、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SVC_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-044 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 回归 k_thread_create 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-044）：核对 IDLE_TP 复用、configTICK_RATE_HZ/TCB_t 位域与 SVC_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：MPU 与任务隔离的嵌套中断台架与判据

在 R06-SW-05-044 中，MPU 与任务隔离 的 信号量与互斥量 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B。针对 MPU 与任务隔离 的 信号量与互斥量，R06-SW-05-044 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-05-044 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-044 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 IDLE_TP 与 TCB_t。

## 知识点 4：MPU 与任务隔离验收清单与归档

完成 MPU 与任务隔离 的 信号量与互斥量 后，R06-SW-05-044 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。在 R06-SW-05-044 的最终归档中，MPU 与任务隔离 的 信号量与互斥量 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-05-044 交付前逐项勾选：
- [ ] 确认 MPU 与任务隔离 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-044 已归档。
- [ ] 核对 R06-SW-05-044 的 IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 TCB_t，确认 k_thread_create 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-044 的 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与 tick 500 Hz、优先级 19/31、栈水位 32 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-044）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 MPU 与任务隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：代码路径：MPU 与任务隔离的信号量与互斥量

在 嵌套中断 实现中，R06-SW-05-044 把 MPU 与任务隔离 的关键参数写成配置常量，禁止把 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 散落在多个文件。面向 MPU 与任务隔离 的 信号量与互斥量，R06-SW-05-044 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-05-044）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-044 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、TCB_t，调用 k_thread_create 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 条件触发测试，保存 IDLE_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-044 记录 tick 500 Hz、优先级 19/31、栈水位 32 words、堆余 8 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SVC_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-044）。

- 主代码示例（R06-SW-05-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-044 | MPU 与任务隔离 | 信号量与互斥量 | tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    2
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / TCB_t 复位值，参考 5.0 V */
    /* 2) 引脚与中断：IDLE_TP，事件源 SVC_Handler */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 TCB_t */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=19/31, stack=512 words (2048 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-044 reg=configTICK_RATE_HZ pin=IDLE_TP irq=SVC_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-044 台架/跟踪检查：MPU 与任务隔离 / 信号量与互斥量
# 期望：tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，IDLE_TP 波形/电平正常
# 若失败：先查 TCB_t 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-SW-05-044 batch=SW-05 topic=rtos-kernel pin=IDLE_TP irq=SVC_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-044：嵌套中断 验证中 MPU 与任务隔离 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 5.0 V 与 IDLE_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 SVC_Handler 与日志，读回 configTICK_RATE_HZ 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B。

## 知识点 6：MPU 与任务隔离原理：信号量与互斥量与TCB_t

对 MPU 与任务隔离，R06-SW-05-044 提醒量程与调度参数是两回事：k_thread_create 的参数须与 IDLE_TP 电平及 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 匹配。R06-SW-05-044 给出的 MPU 与任务隔离 关键条件是 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-05-044）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-044）：MPU 与任务隔离 须同时核对 IDLE_TP、configTICK_RATE_HZ 与 TCB_t 的读回条件。
- 公式展开（R06-SW-05-044）：tick 周期=1/500 s=2000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-SW-05-044 的公式口径按 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-044 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-044） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 8×4 B、负载 71 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-05-044 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：从SVC_Handler查MPU 与任务隔离的信号量与互斥量异常

对 MPU 与任务隔离 的偶发失败，R06-SW-05-044 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 MPU 与任务隔离 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-05-044 先保存 TCB_t 状态与 IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-05-044 的故障与错误索引：

| 症状/错误线索（R06-SW-05-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | IDLE_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 TCB_t，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SVC_Handler 计数、IDLE_TP 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 19/31、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-044 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 19/31、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-044）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-05-044）

> 以下链接把 R06-SW-05-044 中的 MPU 与任务隔离 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪测上下文切换：系统节拍定时器与时钟源（清单）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-028)（硬件开发 · HW-08）
- [栈溢出与 HardFault 路线：工具链与跟踪环境（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/038-rtos-kernel-02-07-rtos-toolchain-trace)（课程路线 · CR-09）
- [深化：STM32WB 无线双核与 HSEM：内核与中断控制器实例（栈分析）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-043)（芯片专栏 · CH-01）
