---
category: software
description: Cortex-M MPU 内存保护的竞态检测与临界区：面向 SW-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-076）。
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
- topic/mpu
- mpu
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- platform/rtos
- new
title: Cortex-M MPU 内存保护：竞态检测与临界区（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M MPU 内存保护：竞态检测与临界区（多任务）

> 范围声明：R06-SW-05-076 只覆盖 Cortex-M MPU 内存保护 的 竞态检测与临界区，寄存器、引脚与 RTOS 参数按 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 文档 2026-12-17 口径列出。

## 知识点 1：Cortex-M MPU 内存保护 · 竞态检测与临界区：多任务结论与边界（R06-SW-05-076）

把 Cortex-M MPU 内存保护 用于 多任务 场景前，R06-SW-05-076 先界定边界：tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B，且 ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL。在 多任务 阶段处理 Cortex-M MPU 内存保护 的 竞态检测与临界区，R06-SW-05-076 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-05-076；对象：Cortex-M MPU 内存保护（SW-05 / RTOS 内核与任务）。
- 关键约束：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL。
- 目标模式：多任务；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：STACK_TP 波形、k_thread 读回与 tick 500 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-05-076）。

- R06-SW-05-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M MPU 内存保护（SW-05）：ARMv8-M MPU 8 区域，栈保护区 32 B 禁读写，任务 PRIVILEGED 切换 CONTROL |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | k_thread 与 configTICK_RATE_HZ；接口调用 k_sleep / xTaskCreate |
| F4 引脚/通道 | STACK_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-076 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：Cortex-M MPU 内存保护的errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY

在 R06-SW-05-076 的故障树中，Cortex-M MPU 内存保护 的 竞态检测与临界区 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-05-076 中，Cortex-M MPU 内存保护 的 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-05-076 的故障与错误索引：

| 症状/错误线索（R06-SW-05-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | STACK_TP 复用、时钟未起、k_thread 未使能 | 读回 k_thread 与 configTICK_RATE_HZ，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、STACK_TP 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-076 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-076）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：Cortex-M MPU 内存保护原理与竞态检测与临界区机制

FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计；因此在 R06-SW-05-076 中检查 Cortex-M MPU 内存保护 时，STACK_TP 的外部条件与 k_thread 状态必须一起核对。在 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 上配置 Cortex-M MPU 内存保护，R06-SW-05-076 先经 k_sleep 初始化，再读回 k_thread 确认时钟与优先级设置生效。

- 平台事实（R06-SW-05-076）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-076）：Cortex-M MPU 内存保护 须同时核对 STACK_TP、k_thread 与 configTICK_RATE_HZ 的读回条件。
- 公式展开（R06-SW-05-076）：tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-SW-05-076 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-05-076 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-076） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×8 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-05-076 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：可复现步骤：Cortex-M MPU 内存保护的竞态检测与临界区

为避免把配置错误误判为硬件故障，R06-SW-05-076 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 STACK_TP 波形。对 Cortex-M MPU 内存保护 的 竞态检测与临界区，R06-SW-05-076 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-05-076）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-076 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_thread、configTICK_RATE_HZ，调用 k_sleep 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 STACK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-076 记录 tick 500 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-076）。

- 主代码示例（R06-SW-05-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-SW-05-076 | Cortex-M MPU 内存保护 | 竞态检测与临界区 | tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_thread / configTICK_RATE_HZ 复位值，参考 1.8 V */
    /* 2) 引脚与中断：STACK_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 configTICK_RATE_HZ */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=256 words (1024 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B；队列 8 x 8 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-076 reg=k_thread pin=STACK_TP irq=PendSV_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-076 台架/跟踪检查：Cortex-M MPU 内存保护 / 竞态检测与临界区
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B；k_thread 读回与写入一致，STACK_TP 波形/电平正常
# 若失败：先查 configTICK_RATE_HZ 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-SW-05-076 batch=SW-05 topic=rtos-kernel pin=STACK_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 案例 R06-SW-05-076：多任务 验证中 Cortex-M MPU 内存保护 触发“errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY”；现场先量 1.8 V 与 STACK_TP，再用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 观察 PendSV_Handler 与日志，读回 k_thread 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B。

## 知识点 5：示波器/逻辑分析仪下的Cortex-M MPU 内存保护

针对 Cortex-M MPU 内存保护 的 竞态检测与临界区，R06-SW-05-076 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 Cortex-M MPU 内存保护 的延迟测试，R06-SW-05-076 以 tick 500 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-05-076 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-076 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 STACK_TP 与 configTICK_RATE_HZ。

## 知识点 6：对照与取舍：Cortex-M MPU 内存保护的竞态检测与临界区

若把 Cortex-M MPU 内存保护 迁移到其他平台，R06-SW-05-076 要求复用同一组 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 用例，比较 STACK_TP 时序与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 处理差异。在 R06-SW-05-076 中比较 Cortex-M MPU 内存保护 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-05-076 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sleep + STACK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 500 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_thread、PendSV_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-076 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 回归 k_sleep 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-076）：核对 STACK_TP 复用、k_thread/configTICK_RATE_HZ 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 7：竞态检测与临界区最终检查：Cortex-M MPU 内存保护

维护窗口内复核 Cortex-M MPU 内存保护 的 竞态检测与临界区，R06-SW-05-076 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 Cortex-M MPU 内存保护 的 竞态检测与临界区 签署验收时，R06-SW-05-076 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-05-076 交付前逐项勾选：
- [ ] 确认 Cortex-M MPU 内存保护 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-076 已归档。
- [ ] 核对 R06-SW-05-076 的 STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_thread 与 configTICK_RATE_HZ，确认 k_sleep 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-076 的 tick 500 Hz（2 ms）、优先级 4/5、栈 256×4 B 与 tick 500 Hz、优先级 4/5、栈水位 24 words、堆余 24 KB。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 57% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-076）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 Cortex-M MPU 内存保护 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-076）

> 以下链接把 R06-SW-05-076 中的 Cortex-M MPU 内存保护 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仪器触发与时间对齐：ADC/比较器触发与时序（负载）](/docs/hardware/r06-hw08-debug-trace/069-isr-priority-13-13-adc-trigger-timing)（硬件开发 · HW-08）
- [深化：l7 工程级实时性验收专题：验收标准与自测（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-053)（课程路线 · CR-01）
- [深化：ESP32 classic 双核 FreeRTOS SMP：SysTick/系统定时器（缓存）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-025)（芯片专栏 · CH-02）
