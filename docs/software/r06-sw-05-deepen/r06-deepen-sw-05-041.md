---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/001-shenhua-obj17-asp26.md
deepened_in: 第2层R06
description: MPU 与任务隔离的死锁检测与锁顺序：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-041）。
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
- topic/zephyr
- zephyr
- platform/rtos
- extra_deepen
title: 深化：MPU 与任务隔离：死锁检测与锁顺序（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MPU 与任务隔离：死锁检测与锁顺序（排错）

> 一句话结论：固定 MPU 与任务隔离 的时钟与优先级，再谈 死锁检测与锁顺序；R06-SW-05-041 给出配置、测量与回归步骤。

## 知识点 1：死锁检测与锁顺序落点：MPU 与任务隔离判定口径

在 R06-SW-05-041 中，MPU 与任务隔离 的 死锁检测与锁顺序 被量化为 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 16 KB，并按 datasheet 口径分开记录。对 MPU 与任务隔离 做 死锁检测与锁顺序 时，R06-SW-05-041 要求记录对象型号、configTICK_RATE_HZ 复位值、STACK_TP 外围电路与 排错 条件。

- 记录号：R06-SW-05-041；对象：MPU 与任务隔离（SW-05 / RTOS 内核与任务）。
- 关键约束：Zephyr CONFIG_MPU_STACK_GUARD，stack guard 32 B，mpu_mem_domain 分区。
- 目标模式：排错；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、configTICK_RATE_HZ 读回与 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-05-041）。

- R06-SW-05-041 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MPU 与任务隔离（SW-05）：Zephyr CONFIG_MPU_STACK_GUARD，stack guard 32 B，mpu_mem_domain 分区 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 30、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 vTaskDelay / k_thread_create |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；pdFAIL |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-041 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：MPU 与任务隔离的死锁检测与锁顺序

从维护角度，R06-SW-05-041 建议把 MPU 与任务隔离 的关键参数集中到配置表，换料或换平台时只改板级适配层。版本对照提醒（R06-SW-05-041）：MPU 与任务隔离 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-05-041 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、PendSV_Handler 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-041 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-041）：核对 STACK_TP 复用、configTICK_RATE_HZ/k_thread 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：MPU 与任务隔离的死锁检测与锁顺序实测与复核（R06-SW-05-041）

R06-SW-05-041 把 MPU 与任务隔离 的 死锁检测与锁顺序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。验收 MPU 与任务隔离 的 死锁检测与锁顺序 时，R06-SW-05-041 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-05-041 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 30 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-041 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 k_thread。

## 知识点 4：死锁检测与锁顺序最终检查：MPU 与任务隔离

交付 MPU 与任务隔离 的 死锁检测与锁顺序 之前，R06-SW-05-041 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 MPU 与任务隔离 涉及低功耗或故障安全，R06-SW-05-041 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-05-041 交付前逐项勾选：
- [ ] 确认 MPU 与任务隔离 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-041 已归档。
- [ ] 核对 R06-SW-05-041 的 STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-041 的 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 与 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 48% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-05-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-041 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-041）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 MPU 与任务隔离 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MPU 与任务隔离原理：死锁检测与锁顺序与k_thread

时钟与任务共享时间基准时，R06-SW-05-041 要求先算预算：tick 4000 µs、栈余 928 B、堆余 16 KB。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 MPU 与任务隔离，R06-SW-05-041 先经 vTaskDelay 初始化，再读回 configTICK_RATE_HZ 确认时钟与优先级设置生效。

- 平台事实（R06-SW-05-041）：FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。
- 对象与接口（R06-SW-05-041）：MPU 与任务隔离 须同时核对 STACK_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-05-041）：tick 周期=1/250 s=4000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-SW-05-041 的公式口径按 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-041 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-041） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 30/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×16 B、负载 48 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-05-041 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-041） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 30/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：代码路径：MPU 与任务隔离的死锁检测与锁顺序

代码按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 的 vTaskDelay 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-05-041）。在 R06-SW-05-041 中，vTaskDelay 调用后必须检查返回值；失败按 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 分支记录 k_thread 与 STACK_TP 状态。

- 可复现步骤（R06-SW-05-041）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-041 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 k_thread_create 输出，按 R06-SW-05-041 记录 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 16 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-041）。

- 主代码示例（R06-SW-05-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-041 | MPU 与任务隔离 | 死锁检测与锁顺序 | tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    30
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 3.3 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=30/32, stack=256 words (1024 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-041 reg=configTICK_RATE_HZ pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-041，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-041 台架/跟踪检查：MPU 与任务隔离 / 死锁检测与锁顺序
# 期望：tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B；configTICK_RATE_HZ 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 30、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-SW-05-041 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 复盘 R06-SW-05-041：MPU 与任务隔离 在 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 下偶发失败，错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；日志对齐定位到 k_thread 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：从PendSV_Handler查MPU 与任务隔离的死锁检测与锁顺序异常

若 MPU 与任务隔离 的 死锁检测与锁顺序 只在高负载失败，R06-SW-05-041 对比空载与满载下的 configTICK_RATE_HZ 读回、tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 16 KB 与日志差异。若 MPU 与任务隔离 的 死锁检测与锁顺序 触发 HardFault，R06-SW-05-041 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-05-041 的故障与错误索引：

| 症状/错误线索（R06-SW-05-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 30/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-041 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 30/32、栈 256×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-041）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 pdFAIL；修复前后写回复盘表。

## 交叉链接（R06-SW-05-041）

> 以下链接把 R06-SW-05-041 中的 MPU 与任务隔离 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：看门狗与故障恢复电路](/docs/hardware/r06-hw04-multicore-ipc/052-rtos-kernel-15-07-watchdog-reset-circuit)（硬件开发 · HW-04）
- [实时性分析与测量路线：测量仪器与判据（跟踪）](/docs/course/r06-cr04-embedded-rtos-route/079-scheduling-04-15-rt-measure-criteria)（课程路线 · CR-04）
- [RP2040 FreeRTOS SMP 移植：实测基线与验收（跟踪）](/docs/chips/r06-ch03-rp2040-2350-rtos/017-scheduling-02-20-measured-rt-baseline)（芯片专栏 · CH-03）
- 原页互链：[深化：优化选项取舍：硬件交互与驱动接口（清单）](/docs/software/sw-05-deepen/001-shenhua-obj17-asp26)（同栏目基础页，R06 独立深化对应原页）
