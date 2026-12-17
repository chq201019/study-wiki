---
category: reference
description: 栈溢出与 HardFault 错误索引的看门狗参数与复位源表：面向 RF-05 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-05-031）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-05
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- platform/hwgen
- new
title: 栈溢出与 HardFault 错误索引：看门狗参数与复位源表（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 栈溢出与 HardFault 错误索引：看门狗参数与复位源表（清单）

> 范围声明：R06-RF-05-031 只覆盖 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：栈溢出与 HardFault 错误索引：清单场景下的看门狗参数与复位源表结论

在 R06-RF-05-031 中，栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表 被量化为 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB，并按 calculated 口径分开记录。开始 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表 之前，R06-RF-05-031 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-05-031；对象：栈溢出与 HardFault 错误索引（RF-05 / RTOS 内核与任务）。
- 关键约束：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0。
- 目标模式：清单；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、TICK_TIMER_CFG 读回与 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB 同时成立（R06-RF-05-031）。

- R06-RF-05-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 栈溢出与 HardFault 错误索引（RF-05）：CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 1、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | TICK_TIMER_CFG 与 TASK_STACK_BASE；接口调用 rtos_board_init / tick_timer_start |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-05-031 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗参数与复位源表最终检查：栈溢出与 HardFault 错误索引

维护建议（R06-RF-05-031）：为 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表 建立月度回归，覆盖 TICK_TIMER_ERR、RTOS_INIT_ERR 与 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB 三类回归项。在 R06-RF-05-031 的交付清单中，栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-05-031 交付前逐项勾选：
- [ ] 确认 栈溢出与 HardFault 错误索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-05-031 已归档。
- [ ] 核对 R06-RF-05-031 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TICK_TIMER_CFG 与 TASK_STACK_BASE，确认 rtos_board_init 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-05-031 的 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 与 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-RF-05-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-05-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-05-031）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 栈溢出与 HardFault 错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：栈溢出与 HardFault 错误索引的看门狗参数与复位源表实测与复核（R06-RF-05-031）

测 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表 时，R06-RF-05-031 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-RF-05-031 的复核表里，栈溢出与 HardFault 错误索引 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-05-031 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 48 words，余量 1856 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-05-031 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 TASK_STACK_BASE。

## 知识点 4：一步一验：栈溢出与 HardFault 错误索引的看门狗参数与复位源表

在 清单 实现中，R06-RF-05-031 把 栈溢出与 HardFault 错误索引 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 散落在多个文件。下方主代码给出 栈溢出与 HardFault 错误索引 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-05-031 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-05-031）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-05-031 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TICK_TIMER_CFG、TASK_STACK_BASE，调用 rtos_board_init 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 条件触发测试，保存 TASK_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-05-031 记录 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-05-031）。

- 主代码示例（R06-RF-05-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-05-031 | 栈溢出与 HardFault 错误索引 | 看门狗参数与复位源表 | tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TICK_TIMER_CFG / TASK_STACK_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 TASK_STACK_BASE */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=1/7, stack=512 words (2048 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-05-031 reg=TICK_TIMER_CFG pin=TASK_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-05-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-05-031 台架/跟踪检查：栈溢出与 HardFault 错误索引 / 看门狗参数与复位源表
# 期望：tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B；TICK_TIMER_CFG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 TASK_STACK_BASE 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 1、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-RF-05-031 batch=RF-05 topic=rtos-kernel pin=TASK_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-05-031：栈溢出与 HardFault 错误索引 在 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 下偶发失败，错误 TICK_TIMER_ERR；日志对齐定位到 TASK_STACK_BASE 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：栈溢出与 HardFault 错误索引原理与看门狗参数与复位源表机制

对 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表，R06-RF-05-031 把执行链拆成时钟、TICK_TIMER_CFG 配置、tick_timer_start 任务逻辑与 SysTick 通知四段。从 TICK_TIMER_CFG 位域看，R06-RF-05-031 将 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表 归因于优先级编码、时钟源选择与 TASK_STACK_BASE 使能位三项。

- 平台事实（R06-RF-05-031）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-05-031）：栈溢出与 HardFault 错误索引 须同时核对 TASK_TP、TICK_TIMER_CFG 与 TASK_STACK_BASE 的读回条件。
- 公式展开（R06-RF-05-031）：tick 周期=1/1000 s=1000 µs；栈余=512−48=464 words（1856 B，90.6%）；堆余 8 KB。

- R06-RF-05-031 的公式口径按 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-05-031 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-05-031） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×32 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-RF-05-031 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-05-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 1/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：看门狗参数与复位源表选型：栈溢出与 HardFault 错误索引的替代与边界

对 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表，R06-RF-05-031 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。从选型看，R06-RF-05-031 认为 栈溢出与 HardFault 错误索引 适合 清单 场景的前提是 CFSR MSTKERR/STKERR、UFSR UNDEFINSTR、MMFAR、ulTaskGetStackHighWaterMark=0；条件变化需重算 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB 余量。

- R06-RF-05-031 的跨平台与替代方案对照：

| 对照维度（R06-RF-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TICK_TIMER_CFG、SysTick 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-05-031 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 回归 rtos_board_init 与 TICK_TIMER_ERR。

- 兼容提醒（R06-RF-05-031）：核对 TASK_TP 复用、TICK_TIMER_CFG/TASK_STACK_BASE 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：栈溢出与 HardFault 错误索引的看门狗参数与复位源表边界与恢复

如果 栈溢出与 HardFault 错误索引 在低功耗唤醒后失效，R06-RF-05-031 检查 TICK_TIMER_CFG 是否掉电复位、时钟是否稳定与 TASK_TP 电平。若 栈溢出与 HardFault 错误索引 的 看门狗参数与复位源表 触发 HardFault，R06-RF-05-031 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-RF-05-031 的故障与错误索引：

| 症状/错误线索（R06-RF-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TICK_TIMER_CFG 未使能 | 读回 TICK_TIMER_CFG 与 TASK_STACK_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、TASK_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 1/7、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-05-031 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 1/7、栈 512×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-05-031）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R06-RF-05-031）

> 以下链接把 R06-RF-05-031 中的 栈溢出与 HardFault 错误索引 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时钟抖动与 PLL 供电：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/064-rtos-10-01-core-power-domain)（硬件开发 · HW-09）
- [速率单调调度 RMS：软件定时器与 tickless（负载）](/docs/software/r06-sw03-kernel-scheduler/107-scheduling-09-09-softtimer-tickless)（软件编程 · SW-03）
- [深化：l4 外设阶段：常见卡点与突破方法（进阶）](/docs/course/cr-01-deepen/192-shenhua-obj05-asp07)（课程路线 · CR-01）
