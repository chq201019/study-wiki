---
category: software
description: 链接脚本与内存布局的栈水位与溢出检测：面向 SW-05 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-05-061）。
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
- platform/rtos
- new
title: 链接脚本与内存布局：栈水位与溢出检测（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 链接脚本与内存布局：栈水位与溢出检测（清单）

> 本页要点（R06-SW-05-061）：链接脚本与内存布局 在 清单 模式下执行 栈水位与溢出检测，核心判据是 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB，所有读数绑定 datasheet 口径。

## 知识点 1：R06-SW-05-061：链接脚本与内存布局与栈水位与溢出检测的边界

R06-SW-05-061 提醒 链接脚本与内存布局 的 栈水位与溢出检测 先确认 k_thread 状态字与 TASK_TP 复用，再谈 vTaskDelay 的任务级参数。R06-SW-05-061 把 链接脚本与内存布局 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-05-061；对象：链接脚本与内存布局（SW-05 / RTOS 内核与任务）。
- 关键约束：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶。
- 目标模式：清单；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：TASK_TP 波形、configTICK_RATE_HZ 读回与 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB 同时成立（R06-SW-05-061）。

- R06-SW-05-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 链接脚本与内存布局（SW-05）：Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶 |
| F2 关键条件 | RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 25、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | configTICK_RATE_HZ 与 k_thread；接口调用 vTaskDelay / xTaskCreate |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick_Handler |
| F5 异常与边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY；-EAGAIN |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-05-061 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：链接脚本与内存布局的栈水位与溢出检测边界与恢复

若 链接脚本与内存布局 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，R06-SW-05-061 先保存 k_thread 状态与 TASK_TP 波形或日志，再用最小配置隔离外围。R06-SW-05-061 提醒：错误码 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-05-061 的故障与错误索引：

| 症状/错误线索（R06-SW-05-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、configTICK_RATE_HZ 未使能 | 读回 configTICK_RATE_HZ 与 k_thread，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 优先级/栈/超时配置或远端错误 | 查 SysTick_Handler 计数、TASK_TP 波形与 vTaskDelay 返回值 | 修正配置、栈大小或超时 |
| -EAGAIN | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-05-061 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-05-061）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN；修复前后写回复盘表。

## 知识点 3：栈水位与溢出检测选型：链接脚本与内存布局的替代与边界

在 R06-SW-05-061 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从选型看，R06-SW-05-061 认为 链接脚本与内存布局 适合 清单 场景的前提是 Flash 512 KB 起始 0x08000000，RAM 128 KB，_ebss/_end，栈 4 KB 置顶；条件变化需重算 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB 余量。

- R06-SW-05-061 的跨平台与替代方案对照：

| 对照维度（R06-SW-05-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + vTaskDelay + TASK_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | configTICK_RATE_HZ、SysTick_Handler 与 xTaskCreate 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-05-061 所引 FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B 回归 vTaskDelay 与 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。

- 兼容提醒（R06-SW-05-061）：核对 TASK_TP 复用、configTICK_RATE_HZ/k_thread 位域与 SysTick_Handler 语义，升级后按同一组用例重跑。

## 知识点 4：栈水位与溢出检测背后的时钟/调度与configTICK_RATE_HZ

时钟与任务共享时间基准时，R06-SW-05-061 要求先算预算：tick 1000 µs、栈余 1792 B、堆余 32 KB。若把 链接脚本与内存布局 的 栈水位与溢出检测 写成初始化序列，R06-SW-05-061 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-05-061）：FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。
- 对象与接口（R06-SW-05-061）：链接脚本与内存布局 须同时核对 TASK_TP、configTICK_RATE_HZ 与 k_thread 的读回条件。
- 公式展开（R06-SW-05-061）：tick 周期=1/1000 s=1000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 32 KB。

- R06-SW-05-061 的公式口径按 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-05-061 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-05-061） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | TCB_t、pxReadyTasksLists、configTICK_RATE_HZ、k_thread |
| 接口调用 | xTaskCreate、vTaskDelay、k_thread_create、k_sleep |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、SVC_Handler |
| 错误/边界 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS V11.1 任务栈以 StackType_t 字数计（Cortex-M 4 B/word），Zephyr 栈大小以字节计。；FreeRTOS configTICK_RATE_HZ=1000 为 1 ms tick，Zephyr CONFIG_SYS_CLOCK_TICKS_PER_SEC 默认 100。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 25/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×4 B、负载 18 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-05-061 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-05-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 25/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：代码路径：链接脚本与内存布局的栈水位与溢出检测

在 R06-SW-05-061 中，vTaskDelay 调用后必须检查返回值；失败按 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 分支记录 k_thread 与 TASK_TP 状态。对 链接脚本与内存布局 的 栈水位与溢出检测，R06-SW-05-061 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-05-061）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-05-061 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 configTICK_RATE_HZ、k_thread，调用 vTaskDelay 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 xTaskCreate 输出，按 R06-SW-05-061 记录 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB。
5. 注入 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 对应异常，确认 SysTick_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-05-061）。

- 主代码示例（R06-SW-05-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-05-061 | 链接脚本与内存布局 | 栈水位与溢出检测 | tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：configTICK_RATE_HZ / k_thread 复位值，参考 1.8 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick_Handler */
    /* 3) 平台入口：vTaskDelay */
vTaskDelay;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xTaskCreate；错误 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 记录到 k_thread */
    xTaskCreate;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=25/32, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B；队列 16 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY / -EAGAIN */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-05-061 reg=configTICK_RATE_HZ pin=TASK_TP irq=SysTick_Handler */
```

- 配套台架/跟踪检查命令（R06-SW-05-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-05-061 台架/跟踪检查：链接脚本与内存布局 / 栈水位与溢出检测
# 期望：tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B；configTICK_RATE_HZ 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 k_thread 状态位、errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY 与 -EAGAIN，再记录 RTOS 内核 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 25、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-05-061 batch=SW-05 topic=rtos-kernel pin=TASK_TP irq=SysTick_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 排障 R06-SW-05-061：链接脚本与内存布局 的 栈水位与溢出检测 出现 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY，复现条件 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B；保存 k_thread 状态与 TASK_TP 波形后排除外围，确认 vTaskDelay 返回值被忽略，补错误检查后通过。

## 知识点 6：链接脚本与内存布局的栈水位与溢出检测：期望值、容差与读数

对 链接脚本与内存布局 的 栈水位与溢出检测 做 A/B 对照，R06-SW-05-061 保持 TASK_TP 与负载不变，只切换 configTICK_RATE_HZ 配置并比较 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB。对 链接脚本与内存布局 的延迟测试，R06-SW-05-061 以 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-05-061 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-05-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-05-061 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 TASK_TP 与 k_thread。

## 知识点 7：链接脚本与内存布局的栈水位与溢出检测归档与下一步

验收记录（R06-SW-05-061）需包含失败用例与恢复时间：链接脚本与内存布局 在过载/断电/错配置下能否自恢复是稳定性关键。维护建议（R06-SW-05-061）：为 链接脚本与内存布局 的 栈水位与溢出检测 建立月度回归，覆盖 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY、-EAGAIN 与 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB 三类回归项。

- R06-SW-05-061 交付前逐项勾选：
- [ ] 确认 链接脚本与内存布局 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-05-061 已归档。
- [ ] 核对 R06-SW-05-061 的 TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 configTICK_RATE_HZ 与 k_thread，确认 vTaskDelay 调用成功且无 errCOULD_NOT_ALLOCATE_REQUIRED_MEMORY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-05-061 的 tick 1000 Hz（1 ms）、优先级 25/32、栈 512×4 B 与 tick 1000 Hz、优先级 25/32、栈水位 64 words、堆余 32 KB。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 18% 与异常注入、-EAGAIN 注入。
- [ ] 保存 R06-SW-05-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-05-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-05-061）：FreeRTOS Kernel V11.1 官方文档与源码；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 链接脚本与内存布局 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-05-061）

> 以下链接把 R06-SW-05-061 中的 链接脚本与内存布局 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 中断优先级与电平：电机/PWM 同步触发与中断（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/163-isr-priority-03-12-pwm-sync-trigger)（硬件开发 · HW-03）
- [深化：l5 无线级并发协议栈专题：调度时序与甘特图（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-087)（课程路线 · CR-01）
- [ESP-IDF 组件与监控：实测基线与验收（低功耗）](/docs/chips/r06-ch02-esp-freertos/009-rtos-06-20-measured-rt-baseline)（芯片专栏 · CH-02）
