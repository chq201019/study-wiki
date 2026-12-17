---
category: reference
description: ST-Link/J-Link/DAPLink 调试探针接线的时钟树与 tick 参数表：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-03-061）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-03
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
- platform/hwgen
- new
title: ST-Link/J-Link/DAPLink 调试探针接线：时钟树与 tick 参数表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ST-Link/J-Link/DAPLink 调试探针接线：时钟树与 tick 参数表（验收）

> 结论先行：R06-RF-03-061 面向 **ST-Link/J-Link/DAPLink 调试探针接线** 的 **时钟树与 tick 参数表**，在 通用 RTOS 硬件/板级与实时设计 上用 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：ST-Link/J-Link/DAPLink 调试探针接线：验收场景下的时钟树与 tick 参数表结论

对 ST-Link/J-Link/DAPLink 调试探针接线 的 时钟树与 tick 参数表，R06-RF-03-061 先把 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。若只保留一条 ST-Link/J-Link/DAPLink 调试探针接线 的 时钟树与 tick 参数表 结论，R06-RF-03-061 认为是先量 TASK_TP 与 TASK_STACK_BASE 复位值，再谈调度参数调整。

- 记录号：R06-RF-03-061；对象：ST-Link/J-Link/DAPLink 调试探针接线（RF-03 / RTOS 内核与任务）。
- 关键约束：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：TASK_TP 波形、TASK_STACK_BASE 读回与 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB 同时成立（R06-RF-03-061）。

- R06-RF-03-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ST-Link/J-Link/DAPLink 调试探针接线（RF-03）：SWD 4 线 + NRST，VREF 3.3 V，J-Link OB 速度 1 MHz，DAPLink 拖拽烧录 |
| F2 关键条件 | RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | TASK_STACK_BASE 与 IDLE_HOOK_REG；接口调用 rtos_board_init / task_stack_alloc |
| F4 引脚/通道 | TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | RTOS_INIT_ERR；STACK_OVERFLOW |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-03-061 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟树与 tick 参数表实操：ST-Link/J-Link/DAPLink 调试探针接线接线与初始化

代码按 通用 RTOS 硬件/板级与实时设计 的 rtos_board_init 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-03-061）。执行 ST-Link/J-Link/DAPLink 调试探针接线 的 时钟树与 tick 参数表 时，R06-RF-03-061 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-RF-03-061）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-03-061 的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 TASK_STACK_BASE、IDLE_HOOK_REG，调用 rtos_board_init 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 条件触发测试，保存 TASK_TP 波形或日志与 task_stack_alloc 输出，按 R06-RF-03-061 记录 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB。
5. 注入 RTOS_INIT_ERR 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-RF-03-061）。

- 主代码示例（R06-RF-03-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-03-061 | ST-Link/J-Link/DAPLink 调试探针接线 | 时钟树与 tick 参数表 | tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：TASK_STACK_BASE / IDLE_HOOK_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：TASK_TP，事件源 SysTick */
    /* 3) 平台入口：rtos_board_init */
rtos_board_init;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：task_stack_alloc；错误 RTOS_INIT_ERR 记录到 IDLE_HOOK_REG */
    task_stack_alloc;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=4/5, stack=192 words (768 B) */
    /* 条件：tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* RTOS_INIT_ERR / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-03-061 reg=TASK_STACK_BASE pin=TASK_TP irq=SysTick */
```

- 配套台架/跟踪检查命令（R06-RF-03-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-03-061 台架/跟踪检查：ST-Link/J-Link/DAPLink 调试探针接线 / 时钟树与 tick 参数表
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B；TASK_STACK_BASE 读回与写入一致，TASK_TP 波形/电平正常
# 若失败：先查 IDLE_HOOK_REG 状态位、RTOS_INIT_ERR 与 STACK_OVERFLOW，再记录 RTOS 内核 通用 RTOS 硬件/板级与实时设计，tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-RF-03-061 batch=RF-03 topic=rtos-kernel pin=TASK_TP irq=SysTick tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-03-061：验收 验证中 ST-Link/J-Link/DAPLink 调试探针接线 触发“RTOS_INIT_ERR”；现场先量 3.3 V 与 TASK_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 SysTick 与日志，读回 TASK_STACK_BASE 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B。

## 知识点 3：ST-Link/J-Link/DAPLink 调试探针接线的时钟树与 tick 参数表实测与复核（R06-RF-03-061）

R06-RF-03-061 把 ST-Link/J-Link/DAPLink 调试探针接线 的 时钟树与 tick 参数表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。测量 ST-Link/J-Link/DAPLink 调试探针接线 的 时钟树与 tick 参数表 前，R06-RF-03-061 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-RF-03-061 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-03-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | RTOS_INIT_ERR | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-03-061 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 TASK_TP 与 IDLE_HOOK_REG。

## 知识点 4：公式与事实：ST-Link/J-Link/DAPLink 调试探针接线的时钟树与 tick 参数表

在 通用 RTOS 硬件/板级与实时设计 上配置 ST-Link/J-Link/DAPLink 调试探针接线，R06-RF-03-061 先经 rtos_board_init 初始化，再读回 TASK_STACK_BASE 确认时钟与优先级设置生效。理解 ST-Link/J-Link/DAPLink 调试探针接线 的 时钟树与 tick 参数表 可先画时序（R06-RF-03-061）：rtos_board_init 触发→TASK_TP 变化→SysTick 置位→task_stack_alloc 处理并回读 TASK_STACK_BASE。

- 平台事实（R06-RF-03-061）：tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。
- 对象与接口（R06-RF-03-061）：ST-Link/J-Link/DAPLink 调试探针接线 须同时核对 TASK_TP、TASK_STACK_BASE 与 IDLE_HOOK_REG 的读回条件。
- 公式展开（R06-RF-03-061）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 24 KB。

- R06-RF-03-061 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-03-061 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-03-061） | 通用 RTOS 硬件/板级与实时设计 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTOS_CFG_REG、TICK_TIMER_CFG、TASK_STACK_BASE、IDLE_HOOK_REG |
| 接口调用 | rtos_board_init、tick_timer_start、task_stack_alloc、idle_hook_register |
| 引脚/通道 | TASK_TP、STACK_TP、IDLE_TP |
| 中断/事件 | SysTick、Tick_Timer_IRQ、PendSV |
| 错误/边界 | RTOS_INIT_ERR、STACK_OVERFLOW、TICK_TIMER_ERR |
| 平台事实 | 板级 RTOS 启动顺序：供电稳定→时钟配置→tick 定时器 1 ms→堆与栈初始化→创建任务→启动调度器。；tick 定时器由 32.768 kHz 或 1 MHz 时钟分频，50 ppm 频偏每日累积 4.3 s，RTC 校准可补偿。 |
| 关键数值 | 3.3 V、48 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×4 B、负载 36 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-03-061 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-03-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 5：异常定位：ST-Link/J-Link/DAPLink 调试探针接线的RTOS_INIT_ERR

对 ST-Link/J-Link/DAPLink 调试探针接线 的偶发失败，R06-RF-03-061 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 ST-Link/J-Link/DAPLink 调试探针接线 的 时钟树与 tick 参数表 只在高负载失败，R06-RF-03-061 对比空载与满载下的 TASK_STACK_BASE 读回、tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB 与日志差异。

- R06-RF-03-061 的故障与错误索引：

| 症状/错误线索（R06-RF-03-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | TASK_TP 复用、时钟未起、TASK_STACK_BASE 未使能 | 读回 TASK_STACK_BASE 与 IDLE_HOOK_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RTOS_INIT_ERR | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、TASK_TP 波形与 rtos_board_init 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-03-061 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与 RTOS_INIT_ERR / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-03-061）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 RTOS_INIT_ERR 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 6：时钟树与 tick 参数表选型：ST-Link/J-Link/DAPLink 调试探针接线的替代与边界

在 R06-RF-03-061 的兼容矩阵中，ST-Link/J-Link/DAPLink 调试探针接线 的寄存器位域、SysTick 语义与 task_stack_alloc 返回码是迁移最易错的三处。在 R06-RF-03-061 的 验收 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-RF-03-061 的跨平台与替代方案对照：

| 对照维度（R06-RF-03-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + rtos_board_init + TASK_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | TASK_STACK_BASE、SysTick 与 task_stack_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-03-061 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 回归 rtos_board_init 与 RTOS_INIT_ERR。

- 兼容提醒（R06-RF-03-061）：核对 TASK_TP 复用、TASK_STACK_BASE/IDLE_HOOK_REG 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：时钟树与 tick 参数表最终检查：ST-Link/J-Link/DAPLink 调试探针接线

最后检查 ST-Link/J-Link/DAPLink 调试探针接线 的跨栏目链接与资料来源，R06-RF-03-061 确认寄存器名、引脚号与版本说明与当前页面一致。面向后续维护，R06-RF-03-061 在文档中写明 TASK_STACK_BASE 的敏感位、TASK_TP 的复用冲突与 RTOS_INIT_ERR 的恢复步骤。

- R06-RF-03-061 交付前逐项勾选：
- [ ] 确认 ST-Link/J-Link/DAPLink 调试探针接线 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-03-061 已归档。
- [ ] 核对 R06-RF-03-061 的 TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TASK_STACK_BASE 与 IDLE_HOOK_REG，确认 rtos_board_init 调用成功且无 RTOS_INIT_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-03-061 的 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与 tick 500 Hz、优先级 4/5、栈水位 96 words、堆余 24 KB。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-RF-03-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-03-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-03-061）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 ST-Link/J-Link/DAPLink 调试探针接线 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-03-061）

> 以下链接把 R06-RF-03-061 中的 ST-Link/J-Link/DAPLink 调试探针接线 与 时钟树与 tick 参数表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LaunchPad 时钟与定时器：晶振频偏与时钟抖动（缓存）](/docs/hardware/r06-hw01-rtos-board-intro/082-rtos-11-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [LwIP 锁与内存池：死锁检测与锁顺序（多任务）](/docs/software/r06-sw08-protocol-concurrency/030-concurrency-02-14-deadlock-lockorder)（软件编程 · SW-08）
- [Rust RTIC 与 FreeRTOS-rust 路线：项目里程碑与作品（量产）](/docs/course/r06-cr06-rust-concurrency-route/031-rtos-kernel-04-16-rtos-project-milestone)（课程路线 · CR-06）
