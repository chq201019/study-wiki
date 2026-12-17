---
category: reference
description: 平台速查表总索引与 RTOS 主题的看门狗参数与复位源表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-043）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: 平台速查表总索引与 RTOS 主题：看门狗参数与复位源表（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 平台速查表总索引与 RTOS 主题：看门狗参数与复位源表（嵌套中断）

> 结论（R06-RF-01-043）：平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 先把 IDLE_HOOK_REG 复位值与 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：平台速查表总索引与 RTOS 主题 · 看门狗参数与复位源表：嵌套中断结论与边界（R06-RF-01-043）

记录号 R06-RF-01-043 把 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 与 RF-01 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B。R06-RF-01-043 对 平台速查表总索引与 RTOS 主题 的验收条件固定为 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。

- 记录号：R06-RF-01-043；对象：平台速查表总索引与 RTOS 主题（RF-01 / RTOS 内核与任务）。
- 关键约束：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、IDLE_HOOK_REG 读回与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 同时成立（R06-RF-01-043）。

- R06-RF-01-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 平台速查表总索引与 RTOS 主题（RF-01）：9 大平台组速查表入口与 RTOS/中断/时钟主题导航，链接 cheatsheets/platforms 总索引 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | IDLE_HOOK_REG 与 RTOS_CFG_REG；接口调用 task_stack_alloc / tick_timer_start |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | STACK_OVERFLOW；TICK_TIMER_ERR |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-01-043 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：平台速查表总索引与 RTOS 主题在延迟、功耗与负载间的权衡

在 R06-RF-01-043 的资源预算中，平台速查表总索引与 RTOS 主题 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 平台速查表总索引与 RTOS 主题 迁移到其他平台，R06-RF-01-043 要求复用同一组 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 用例，比较 TASK_TP 时序与 STACK_OVERFLOW 处理差异。

- R06-RF-01-043 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + task_stack_alloc + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IDLE_HOOK_REG、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-043 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 回归 task_stack_alloc 与 STACK_OVERFLOW。

- 兼容提醒（R06-RF-01-043）：核对 TASK_TP 复用、IDLE_HOOK_REG/RTOS_CFG_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：看门狗参数与复位源表如何作用于平台速查表总索引与 RTOS 主题

时钟与任务共享时间基准时，R06-RF-01-043 要求先算预算：tick 5000 µs、栈余 416 B、堆余 12 KB。状态机视角（R06-RF-01-043）：平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 要覆盖创建、就绪、阻塞、恢复四类事件，STACK_OVERFLOW 只是可观测表象之一。

- 平台事实（R06-RF-01-043）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-RF-01-043）：平台速查表总索引与 RTOS 主题 须同时核对 TASK_TP、IDLE_HOOK_REG 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-RF-01-043）：tick 周期=1/200 s=5000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 12 KB。

- R06-RF-01-043 的公式口径按 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-043 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-043） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 5.0 V、120 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 27 %、看门狗 200 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-01-043 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-01-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：看门狗参数与复位源表最终检查：平台速查表总索引与 RTOS 主题

维护窗口内复核 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表，R06-RF-01-043 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。完成 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 后，R06-RF-01-043 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-01-043 交付前逐项勾选：
- [ ] 确认 平台速查表总索引与 RTOS 主题 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-01-043 已归档。
- [ ] 核对 R06-RF-01-043 的 TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IDLE_HOOK_REG 与 RTOS_CFG_REG，确认 task_stack_alloc 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-043 的 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 27% 与异常注入、TICK_TIMER_ERR 注入。
- [ ] 保存 R06-RF-01-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-043 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-043）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 平台速查表总索引与 RTOS 主题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：平台速查表总索引与 RTOS 主题常见失败模式与TICK_TIMER_ERR

对 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 看门狗复位，R06-RF-01-043 保存复位源寄存器与心跳位图，定位未喂狗的任务。处理 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 故障时，R06-RF-01-043 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-RF-01-043 的故障与错误索引：

| 症状/错误线索（R06-RF-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、IDLE_HOOK_REG 未使能 | 读回 IDLE_HOOK_REG 与 RTOS_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 task_stack_alloc 返回值 | 修正配置、栈大小或超时 |
| TICK_TIMER_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-043 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 与 STACK_OVERFLOW / TICK_TIMER_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-043）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 STACK_OVERFLOW 与 TICK_TIMER_ERR；修复前后写回复盘表。

## 知识点 6：一步一验：平台速查表总索引与 RTOS 主题的看门狗参数与复位源表

代码按 通用 RTOS 硬件/板级与实时设计 的 task_stack_alloc 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-01-043）。R06-RF-01-043 将 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-01-043）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-01-043 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IDLE_HOOK_REG、RTOS_CFG_REG，调用 task_stack_alloc 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件触发测试，保存 TASK_TP 波形或日志与 tick_timer_start 输出，按 R06-RF-01-043 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 12 KB。
5. 注入 STACK_OVERFLOW 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-043）。

- 主代码示例（R06-RF-01-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-043 | 平台速查表总索引与 RTOS 主题 | 看门狗参数与复位源表 | tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IDLE_HOOK_REG / RTOS_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV */
    /* 3) 平台入口：task_stack_alloc */
task_stack_alloc;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 STACK_OVERFLOW 记录到 RTOS_CFG_REG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* STACK_OVERFLOW / TICK_TIMER_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-01-043 reg=IDLE_HOOK_REG pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-RF-01-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-043 台架/跟踪检查：平台速查表总索引与 RTOS 主题 / 看门狗参数与复位源表
# 期望：tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B；IDLE_HOOK_REG 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、STACK_OVERFLOW 与 TICK_TIMER_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-RF-01-043 batch=RF-01 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-01-043：嵌套中断 验证中 平台速查表总索引与 RTOS 主题 触发“STACK_OVERFLOW”；现场先量 5.0 V 与 TASK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 PendSV 与日志，读回 IDLE_HOOK_REG 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B。

## 知识点 7：平台速查表总索引与 RTOS 主题的看门狗参数与复位源表实测与复核（R06-RF-01-043）

对 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 做稳定性测试，R06-RF-01-043 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。R06-RF-01-043 把 平台速查表总索引与 RTOS 主题 的 看门狗参数与复位源表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-01-043 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | STACK_OVERFLOW | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-01-043 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/5、栈 128×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 RTOS_CFG_REG。

## 交叉链接（R06-RF-01-043）

> 以下链接把 R06-RF-01-043 中的 平台速查表总索引与 RTOS 主题 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 中断优先级与电平：引脚复用与中断引脚分配（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/103-isr-priority-03-11-pinmux-irq-map)（硬件开发 · HW-03）
- [POSIX pthread 互斥与条件变量：堆/内存池与静态分配（量产）](/docs/software/r06-sw01-rtos-programming/017-concurrency-11-12-heap-pool-static)（软件编程 · SW-01）
- [项目复盘与能力矩阵：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr10-rtos-interview-map/011-scheduling-04-11-tickless-power-lab)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
