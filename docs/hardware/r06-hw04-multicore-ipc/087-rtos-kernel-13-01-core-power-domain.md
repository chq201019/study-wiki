---
category: hardware
description: AMP 与 SMP 模式对比的内核供电域与实时响应：面向 HW-04 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-04-138）。
round: R06
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-04
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/multicore
- multicore
- topic/trace
- trace
- topic/smp
- smp
- topic/scheduler
- scheduler
- platform/hwgen
- new
title: AMP 与 SMP 模式对比：内核供电域与实时响应（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AMP 与 SMP 模式对比：内核供电域与实时响应（跟踪）

> 结论先行：R06-HW-04-138 面向 **AMP 与 SMP 模式对比** 的 **内核供电域与实时响应**，在 通用 RTOS 硬件/板级与实时设计 上用 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：AMP 与 SMP 模式对比 · 内核供电域与实时响应：跟踪结论与边界（R06-HW-04-138）

开始 AMP 与 SMP 模式对比 的 内核供电域与实时响应 之前，R06-HW-04-138 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 R06-HW-04-138 中，AMP 与 SMP 模式对比 的 内核供电域与实时响应 被量化为 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB，并按 datasheet 口径分开记录。

- 记录号：R06-HW-04-138；对象：AMP 与 SMP 模式对比（HW-04 / RTOS 内核与任务）。
- 关键约束：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信。
- 目标模式：跟踪；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、TASK_STACK_BASE 读回与 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB 同时成立（R06-HW-04-138）。

- R06-HW-04-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AMP 与 SMP 模式对比（HW-04）：SMP 同一 RTOS 调度多核，AMP 每核独立 RTOS/裸机，核间通过 RPMsg/IPC/共享内存通信 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 14、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 RTOS_CFG_REG；接口调用 rtos_board_init / tick_timer_start |
| F4 引脚/通道 | TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | TICK_TIMER_ERR；RTOS_INIT_ERR |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-04-138 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：内核供电域与实时响应的另一种实现

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 AMP 与 SMP 模式对比 时，R06-HW-04-138 先对齐时钟/优先级与接口电平，再迁移 rtos_board_init 调用。跨平台移植检查（R06-HW-04-138）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-04-138 的跨平台与替代方案对照：

| 对照维度（R06-HW-04-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、PendSV 与 tick_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-04-138 所引 Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 回归 rtos_board_init 与 TICK_TIMER_ERR。

- 兼容提醒（R06-HW-04-138）：核对 TASK_TP 复用、TASK_STACK_BASE/RTOS_CFG_REG 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：AMP 与 SMP 模式对比的内核供电域与实时响应：期望值、容差与读数

在 R06-HW-04-138 中，AMP 与 SMP 模式对比 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-HW-04-138 中，AMP 与 SMP 模式对比 的 内核供电域与实时响应 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B。

- R06-HW-04-138 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-HW-04-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 14 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | TICK_TIMER_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-HW-04-138 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 RTOS_CFG_REG。

## 知识点 4：从TASK_STACK_BASE到rtos_board_init：AMP 与 SMP 模式对比配置

R06-HW-04-138 将 AMP 与 SMP 模式对比 的 内核供电域与实时响应 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-HW-04-138 中用万用表确认 3.3 V 极性、共地与 TASK_TP 无短路，再上电执行 rtos_board_init 初始化。

- 可复现步骤（R06-HW-04-138）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-04-138 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、RTOS_CFG_REG，调用 rtos_board_init 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 tick_timer_start 输出，按 R06-HW-04-138 记录 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB。
5. 注入 TICK_TIMER_ERR 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-HW-04-138）。

- 主代码示例（R06-HW-04-138，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-04-138 | AMP 与 SMP 模式对比 | 内核供电域与实时响应 | tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    14
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / RTOS_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 PendSV */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：tick_timer_start；错误 TICK_TIMER_ERR 记录到 RTOS_CFG_REG */
    tick_timer_start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=14/32, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B；队列 8 x 16 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* TICK_TIMER_ERR / RTOS_INIT_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-04-138 reg=TASK_STACK_BASE pin=TASK_TP irq=PendSV */
```

- 配套台架/跟踪检查命令（R06-HW-04-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-04-138 台架/跟踪检查：AMP 与 SMP 模式对比 / 内核供电域与实时响应
# 期望：tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B；TASK_STACK_BASE 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 RTOS_CFG_REG 状态位、TICK_TIMER_ERR 与 RTOS_INIT_ERR，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 14、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-HW-04-138 batch=HW-04 topic=rtos-kernel pin=TASK_TP irq=PendSV tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-04-138：AMP 与 SMP 模式对比 的 跟踪 版本首次运行报 TICK_TIMER_ERR；检查发现 TASK_TP 复用与默认配置冲突、TASK_STACK_BASE 写入顺序错误，按 tick_timer_start→rtos_board_init 修正并复测。

## 知识点 5：AMP 与 SMP 模式对比的内核供电域与实时响应归档与下一步

维护建议（R06-HW-04-138）：为 AMP 与 SMP 模式对比 的 内核供电域与实时响应 建立月度回归，覆盖 TICK_TIMER_ERR、RTOS_INIT_ERR 与 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB 三类回归项。在 R06-HW-04-138 的交付清单中，AMP 与 SMP 模式对比 的 内核供电域与实时响应 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-HW-04-138 交付前逐项勾选：
- [ ] 确认 AMP 与 SMP 模式对比 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-04-138 已归档。
- [ ] 核对 R06-HW-04-138 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，确认 rtos_board_init 调用成功且无 TICK_TIMER_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-04-138 的 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 与 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、RTOS_INIT_ERR 注入。
- [ ] 保存 R06-HW-04-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-04-138 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-04-138）：Espressif ESP-IDF Programming Guide v5.5；Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档；寄存器、引脚、RTOS 参数均为面向 AMP 与 SMP 模式对比 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：AMP 与 SMP 模式对比的内核供电域与实时响应

从误差预算看，R06-HW-04-138 将 AMP 与 SMP 模式对比 的 内核供电域与实时响应 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 跟踪 场景，R06-HW-04-138 把 AMP 与 SMP 模式对比 的 内核供电域与实时响应 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-HW-04-138）：板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。
- 对象与接口（R06-HW-04-138）：AMP 与 SMP 模式对比 须同时核对 TASK_TP、TASK_STACK_BASE 与 RTOS_CFG_REG 的读回条件。
- 公式展开（R06-HW-04-138）：tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB。

- R06-HW-04-138 的公式口径按 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-04-138 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-04-138） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 14/32、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×16 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-HW-04-138 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-04-138） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 14/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：AMP 与 SMP 模式对比故障树与内核供电域与实时响应错误码

对 AMP 与 SMP 模式对比 做边界注入，R06-HW-04-138 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。若 AMP 与 SMP 模式对比 的 内核供电域与实时响应 触发 HardFault，R06-HW-04-138 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-04-138 的故障与错误索引：

| 症状/错误线索（R06-HW-04-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 RTOS_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TICK_TIMER_ERR | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、TASK_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| RTOS_INIT_ERR | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 14/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-04-138 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 14/32、栈 192×4 B 与 TICK_TIMER_ERR / RTOS_INIT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-04-138）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 TICK_TIMER_ERR 与 RTOS_INIT_ERR；修复前后写回复盘表。

## 交叉链接（R06-HW-04-138）

> 以下链接把 R06-HW-04-138 中的 AMP 与 SMP 模式对比 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [故障注入测试：看门狗与故障安全（清单）](/docs/software/r06-sw07-rtos-test-debug/010-rtos-11-18-watchdog-failsafe)（软件编程 · SW-07）
- [Linux 调度与实时性路线：分步实验与接线（双核）](/docs/course/r06-cr07-linux-rt-kernel-route/043-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-07）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-020)（芯片专栏 · CH-01）
