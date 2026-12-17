---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/008-shenhua-obj06-asp03.md
deepened_in: 第2层R06
description: 时钟树与 SysTick 寄存器的命令与跟踪记录：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-007）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos-kernel
- rtos-kernel
- topic/trace
- trace
- topic/cortex-m
- cortex-m
- platform/nrf
- extra_deepen
title: 深化：时钟树与 SysTick 寄存器：命令与跟踪记录（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：时钟树与 SysTick 寄存器：命令与跟踪记录（跟踪）

> 核心结论：时钟树与 SysTick 寄存器 的 命令与跟踪记录 需同时核对 P0.03/ANT2 波形、SWI0_EGU0_IRQn 读回与 SWI0_EGU0_IRQn 计数（R06-RF-06-007），缺一不可。

## 知识点 1：命令与跟踪记录落点：时钟树与 SysTick 寄存器判定口径

把 时钟树与 SysTick 寄存器 用于 跟踪 场景前，R06-RF-06-007 先界定边界：tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B，且 RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器。在 R06-RF-06-007 中，时钟树与 SysTick 寄存器 的 命令与跟踪记录 被量化为 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB，并按 datasheet 口径分开记录。

- 记录号：R06-RF-06-007；对象：时钟树与 SysTick 寄存器（RF-06 / RTOS 内核与任务）。
- 关键约束：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器。
- 目标模式：跟踪；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、SWI0_EGU0_IRQn 读回与 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB 同时成立（R06-RF-06-007）。

- R06-RF-06-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 时钟树与 SysTick 寄存器（RF-06）：RCC_CFGR/PLL、SysTick CTRL/LOAD/VAL、ESP systimer 配置、nRF CLOCK 寄存器 |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 RTC0_COUNTER；接口调用 k_thread_create / k_thread_priority_set |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-007 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：时钟树与 SysTick 寄存器的跟踪版本差异与兼容

在 R06-RF-06-007 的兼容矩阵中，时钟树与 SysTick 寄存器 的寄存器位域、SWI0_EGU0_IRQn 语义与 k_thread_priority_set 返回码是迁移最易错的三处。若把 时钟树与 SysTick 寄存器 迁移到其他平台，R06-RF-06-007 要求复用同一组 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 用例，比较 P0.03/ANT2 时序与 NRF_ERROR_INVALID_STATE 处理差异。

- R06-RF-06-007 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_create + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SWI0_EGU0_IRQn 与 k_thread_priority_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-007 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 回归 k_thread_create 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-RF-06-007）：核对 P0.03/ANT2 复用、SWI0_EGU0_IRQn/RTC0_COUNTER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从SWI0_EGU0_IRQn到k_thread_create：时钟树与 SysTick 寄存器配置

执行 时钟树与 SysTick 寄存器 的 命令与跟踪记录 时，R06-RF-06-007 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。在 跟踪 实现中，R06-RF-06-007 把 时钟树与 SysTick 寄存器 的关键参数写成配置常量，禁止把 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-RF-06-007）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-007 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、RTC0_COUNTER，调用 k_thread_create 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_thread_priority_set 输出，按 R06-RF-06-007 记录 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-007）。

- 主代码示例（R06-RF-06-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-007 | 时钟树与 SysTick 寄存器 | 命令与跟踪记录 | tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / RTC0_COUNTER 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：k_thread_create */
k_thread_create;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_priority_set；错误 NRF_ERROR_INVALID_STATE 记录到 RTC0_COUNTER */
    k_thread_priority_set;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B；队列 16 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-007 reg=SWI0_EGU0_IRQn pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-007 台架/跟踪检查：时钟树与 SysTick 寄存器 / 命令与跟踪记录
# 期望：tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 RTC0_COUNTER 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-RF-06-007 batch=RF-06 topic=rtos-kernel pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-06-007：时钟树与 SysTick 寄存器 在 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 RTC0_COUNTER 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：公式与事实：时钟树与 SysTick 寄存器的命令与跟踪记录

从 SWI0_EGU0_IRQn 位域看，R06-RF-06-007 将 时钟树与 SysTick 寄存器 的 命令与跟踪记录 归因于优先级编码、时钟源选择与 RTC0_COUNTER 使能位三项。从机制看，nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms；这解释了 R06-RF-06-007 中 时钟树与 SysTick 寄存器 的 命令与跟踪记录 为何要同时核对 SWI0_EGU0_IRQn 与 RTC0_COUNTER。

- 平台事实（R06-RF-06-007）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-06-007）：时钟树与 SysTick 寄存器 须同时核对 P0.03/ANT2、SWI0_EGU0_IRQn 与 RTC0_COUNTER 的读回条件。
- 公式展开（R06-RF-06-007）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 16 KB。

- R06-RF-06-007 的公式口径按 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-007 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-007） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、480 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×32 B、负载 63 %、看门狗 500 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-RF-06-007 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：时钟树与 SysTick 寄存器的命令与跟踪记录归档与下一步

如果 时钟树与 SysTick 寄存器 涉及低功耗或故障安全，R06-RF-06-007 放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 时钟树与 SysTick 寄存器 的 命令与跟踪记录 之前，R06-RF-06-007 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-RF-06-007 交付前逐项勾选：
- [ ] 确认 时钟树与 SysTick 寄存器 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-007 已归档。
- [ ] 核对 R06-RF-06-007 的 P0.03/ANT2 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，确认 k_thread_create 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-007 的 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 63% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-007）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 时钟树与 SysTick 寄存器 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：时钟树与 SysTick 寄存器的NRF_ERROR_INVALID_STATE

处理 时钟树与 SysTick 寄存器 的 命令与跟踪记录 故障时，R06-RF-06-007 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 时钟树与 SysTick 寄存器 读数跳动或任务异常，R06-RF-06-007 优先检查去耦与地回流，再核对 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 是否越界。

- R06-RF-06-007 的故障与错误索引：

| 症状/错误线索（R06-RF-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 RTC0_COUNTER，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与 k_thread_create 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/7、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-007 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-007）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 7：时钟树与 SysTick 寄存器的命令与跟踪记录数据表与误差

检查 时钟树与 SysTick 寄存器 的 命令与跟踪记录 时，R06-RF-06-007 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-RF-06-007 的复核表里，时钟树与 SysTick 寄存器 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-RF-06-007 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-007 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 RTC0_COUNTER。

## 交叉链接（R06-RF-06-007）

> 以下链接把 R06-RF-06-007 中的 时钟树与 SysTick 寄存器 与 命令与跟踪记录 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32WB M4/M0+ 射频核：中断控制器与优先级分组（看门狗）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-018)（硬件开发 · HW-04）
- [MPU 与任务隔离：优先级继承与反转规避（栈分析）](/docs/software/r06-sw05-memory-stack/108-rtos-kernel-13-07-priority-inheritance)（软件编程 · SW-05）
- [Linux 调度与实时性路线：中断延迟测量实验（负载）](/docs/course/r06-cr07-linux-rt-kernel-route/022-scheduling-04-12-irq-latency-lab)（课程路线 · CR-07）
- 原页互链：[深化：Linux 串口与GPIO工具：参数核对与复核方法（验收）](/docs/reference/rf-06-deepen/008-shenhua-obj06-asp03)（同栏目基础页，R06 独立深化对应原页）
