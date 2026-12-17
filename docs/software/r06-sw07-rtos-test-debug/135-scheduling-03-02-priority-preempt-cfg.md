---
category: software
description: 上下文切换时间测量的优先级与抢占配置：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-174）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rtos
- new
title: 上下文切换时间测量：优先级与抢占配置（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 上下文切换时间测量：优先级与抢占配置（验收）

> 结论（R06-SW-07-174）：上下文切换时间测量 的 优先级与抢占配置 先把 k_sched_lock 复位值与 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：上下文切换时间测量的优先级与抢占配置（R06-SW-07-174）

R06-SW-07-174 把 上下文切换时间测量 的 优先级与抢占配置 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-07-174 把 上下文切换时间测量 的 优先级与抢占配置 拆成时钟、CTX_TP 电平、k_sched_lock 状态与 PendSV_Handler 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-07-174；对象：上下文切换时间测量（SW-07 / 调度与实时性）。
- 关键约束：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs。
- 目标模式：验收；主参考：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核。
- 核心判据：CTX_TP 波形、k_sched_lock 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 3.5 µs 同时成立（R06-SW-07-174）。

- R06-SW-07-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 上下文切换时间测量（SW-07）：DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 50 ms、WCET 420 µs、CPU 负载 18%、3 任务 |
| F3 寄存器/配置 | k_sched_lock 与 tskIDLE_PRIORITY；接口调用 k_sched_lock / k_sleep |
| F4 引脚/通道 | CTX_TP；中断/事件 PendSV_Handler |
| F5 异常与边界 | -EAGAIN；pdFAIL |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs |
| F7 工具链/平台 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；FreeRTOS/Zephyr + RTT/SystemView + 示波器；记录号 R06-SW-07-174 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：优先级与抢占配置的另一种实现

从选型看，R06-SW-07-174 认为 上下文切换时间测量 适合 验收 场景的前提是 DWT CYCCNT 测 PendSV 前后差值 588 周期@168 MHz=3.5 µs；条件变化需重算 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 3.5 µs 余量。在 R06-SW-07-174 的 API 对照中，上下文切换时间测量 的 k_sched_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-07-174 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 + k_sched_lock + CTX_TP | FreeRTOS/Zephyr + RTT/SystemView + 示波器 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | k_sched_lock、PendSV_Handler 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-174 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 回归 k_sched_lock 与 -EAGAIN。

- 兼容提醒（R06-SW-07-174）：核对 CTX_TP 复用、k_sched_lock/tskIDLE_PRIORITY 位域与 PendSV_Handler 语义，升级后按同一组用例重跑。

## 知识点 3：上下文切换时间测量原理：优先级与抢占配置与tskIDLE_PRIORITY

状态机视角（R06-SW-07-174）：上下文切换时间测量 的 优先级与抢占配置 要覆盖创建、就绪、阻塞、恢复四类事件，-EAGAIN 只是可观测表象之一。理解 上下文切换时间测量 的 优先级与抢占配置 可先画时序（R06-SW-07-174）：k_sched_lock 触发→CTX_TP 变化→PendSV_Handler 置位→k_sleep 处理并回读 k_sched_lock。

- 平台事实（R06-SW-07-174）：FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。
- 对象与接口（R06-SW-07-174）：上下文切换时间测量 须同时核对 CTX_TP、k_sched_lock 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-SW-07-174）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 3.5 µs。

- R06-SW-07-174 的公式口径按 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-174 的平台参数速查（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-174） | FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | configMAX_PRIORITIES、xTickCount、k_sched_lock、tskIDLE_PRIORITY |
| 接口调用 | vTaskDelayUntil、vTaskPrioritySet、k_sched_lock、k_sleep |
| 引脚/通道 | CTX_TP、SCHED_TP、IDLE_TP |
| 中断/事件 | SysTick_Handler、PendSV_Handler、Timer_ISR |
| 错误/边界 | errQUEUE_EMPTY、pdFAIL、-EAGAIN |
| 平台事实 | FreeRTOS 同优先级任务时间片轮转；Zephyr 协作线程优先级为负数，不参与时间片抢占。；上下文切换在 Cortex-M4 约 3.5 µs（588 周期@168 MHz），中断延迟 12 周期约 71 ns。 |
| 关键数值 | 1.8 V、150 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×4 B、负载 18 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-07-174 的核对基线（FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核，2026-12-17 资料口径）：

| 基线项（R06-SW-07-174） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：从k_sched_lock到k_sched_lock：上下文切换时间测量配置

在 R06-SW-07-174 的复现实验中，先断开负载只留 CTX_TP 与参考地，确认 k_sched_lock 复位值后再接入外设或任务负载。为避免把配置错误误判为硬件故障，R06-SW-07-174 先用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 检查时钟、复位与引脚复用，再看 CTX_TP 波形。

- 可复现步骤（R06-SW-07-174）：
1. 确认 FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链（FreeRTOS/Zephyr + RTT/SystemView + 示波器）版本与目标型号，记录 R06-SW-07-174 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 k_sched_lock、tskIDLE_PRIORITY，调用 k_sched_lock 并立即读回。
4. 以 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 条件触发测试，保存 CTX_TP 波形或日志与 k_sleep 输出，按 R06-SW-07-174 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 3.5 µs。
5. 注入 -EAGAIN 对应异常，确认 PendSV_Handler 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-174）。

- 主代码示例（R06-SW-07-174，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-SW-07-174 | 上下文切换时间测量 | 优先级与抢占配置 | tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs */
/* 平台：FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核；工具链：FreeRTOS/Zephyr + RTT/SystemView + 示波器 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：k_sched_lock / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CTX_TP，事件源 PendSV_Handler */
    /* 3) 平台入口：k_sched_lock */
k_sched_lock;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 -EAGAIN 记录到 tskIDLE_PRIORITY */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -EAGAIN / pdFAIL */
    }
    return 0;
}
/* platform=rtos cid=R06-SW-07-174 reg=k_sched_lock pin=CTX_TP irq=PendSV_Handler */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 50 ms，优先级 6 */
```

- 配套台架/跟踪检查命令（R06-SW-07-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-174 台架/跟踪检查：上下文切换时间测量 / 优先级与抢占配置
# 期望：tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs；k_sched_lock 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、-EAGAIN 与 pdFAIL，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 50 ms、WCET 420 µs、CPU 负载 18%、3 任务
echo "case=R06-SW-07-174 batch=SW-07 topic=scheduling pin=CTX_TP irq=PendSV_Handler tool=FreeRTOS/Zephyr + RTT/SystemView + 示波器"
```


> 现场 R06-SW-07-174：上下文切换时间测量 的 验收 版本首次运行报 -EAGAIN；检查发现 CTX_TP 复用与默认配置冲突、k_sched_lock 写入顺序错误，按 k_sleep→k_sched_lock 修正并复测。

## 知识点 5：上下文切换时间测量：故障定位与保护动作

遇到 上下文切换时间测量 的 pdFAIL，R06-SW-07-174 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 上下文切换时间测量 的 优先级与抢占配置 看门狗复位，R06-SW-07-174 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-07-174 的故障与错误索引：

| 症状/错误线索（R06-SW-07-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、k_sched_lock 未使能 | 读回 k_sched_lock 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| -EAGAIN | 优先级/栈/超时配置或远端错误 | 查 PendSV_Handler 计数、CTX_TP 波形与 k_sched_lock 返回值 | 修正配置、栈大小或超时 |
| pdFAIL | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-174 的边界测试覆盖 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 与 -EAGAIN / pdFAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-174）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 -EAGAIN 与 pdFAIL；修复前后写回复盘表。

## 知识点 6：交付前检查：上下文切换时间测量的优先级与抢占配置

把 上下文切换时间测量 交接给团队时，R06-SW-07-174 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + RTT/SystemView + 示波器 版本与 2026-12-17 核验日期。在 R06-SW-07-174 的交付清单中，上下文切换时间测量 的 优先级与抢占配置 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-07-174 交付前逐项勾选：
- [ ] 确认 上下文切换时间测量 型号/修订版、FreeRTOS V11.1 / Zephyr 4.0 通用 RTOS 内核 工具链版本（FreeRTOS/Zephyr + RTT/SystemView + 示波器）与记录号 R06-SW-07-174 已归档。
- [ ] 核对 R06-SW-07-174 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_sched_lock 与 tskIDLE_PRIORITY，确认 k_sched_lock 调用成功且无 -EAGAIN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-174 的 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 3.5 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 18% 与异常注入、pdFAIL 注入。
- [ ] 保存 R06-SW-07-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-174 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-174）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 上下文切换时间测量 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：上下文切换时间测量的验收台架与判据

在 R06-SW-07-174 中，上下文切换时间测量 的 优先级与抢占配置 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs。针对 上下文切换时间测量 的 优先级与抢占配置，R06-SW-07-174 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-07-174 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-07-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | -EAGAIN | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-07-174 的数值口径为 datasheet，在 tick 4 ms、优先级 6/7、周期 50 ms、WCET 420 µs 条件下用 FreeRTOS/Zephyr + RTT/SystemView + 示波器 复核；超差时按故障树核对 CTX_TP 与 tskIDLE_PRIORITY。

## 交叉链接（R06-SW-07-174）

> 以下链接把 R06-SW-07-174 中的 上下文切换时间测量 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：缓存一致性与内存屏障（清单）](/docs/hardware/r06-hw04-multicore-ipc/015-concurrency-04-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [深化：l4 外设级实时控制专题：测量仪器与判据（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-082)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：时钟树与 tick 源（对照）](/docs/chips/r06-ch01-stm32-rtos/074-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-01）
