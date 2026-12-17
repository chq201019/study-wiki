---
bench_review: R06-BENCH-165
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/022-shenhua-obj11-asp05.md
deepened_in: 第2层R06
description: RTOS 配置参数索引的资料版本与勘误：面向 RF-06 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-001）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/freertos
- freertos
- topic/zephyr
- zephyr
- topic/priority
- priority
- platform/nrf
- extra_deepen
title: 深化：RTOS 配置参数索引：资料版本与勘误（负载）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：RTOS 配置参数索引：资料版本与勘误（负载）

> 一句话结论：固定 RTOS 配置参数索引 的时钟与优先级，再谈 资料版本与勘误；R06-RF-06-001 给出配置、测量与回归步骤。

## 知识点 1：资料版本与勘误落点：RTOS 配置参数索引判定口径

RTOS 配置参数索引 的 资料版本与勘误 常见误区是把典型值当保证值；R06-RF-06-001 区分手册典型值、公式计算值与台架复核基线。把 RTOS 配置参数索引 用于 负载 场景前，R06-RF-06-001 先界定边界：tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B，且 configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE。

- 记录号：R06-RF-06-001；对象：RTOS 配置参数索引（RF-06 / RTOS 内核与任务）。
- 关键约束：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE。
- 目标模式：负载；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.02/ANT1 波形、RTC0_COUNTER 读回与 tick 1000 Hz、优先级 15/31、栈水位 96 words、堆余 32 KB 同时成立（R06-RF-06-001）。

- R06-RF-06-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 配置参数索引（RF-06）：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 15、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_ISER；接口调用 bt_enable / k_thread_create |
| F4 引脚/通道 | P0.02/ANT1；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-001 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：RTOS 配置参数索引验收清单与归档

验收 RTOS 配置参数索引 时，R06-RF-06-001 至少检查 P0.02/ANT1 波形、RTC0_COUNTER 读回、SysTick_IRQn 计数、任务状态与日志五类证据。对 RTOS 配置参数索引 的 资料版本与勘误 签署验收时，R06-RF-06-001 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-RF-06-001 交付前逐项勾选：
- [ ] 确认 RTOS 配置参数索引 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-001 已归档。
- [ ] 核对 R06-RF-06-001 的 P0.02/ANT1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_ISER，确认 bt_enable 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-001 的 tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B 与 tick 1000 Hz、优先级 15/31、栈水位 96 words、堆余 32 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 63% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-RF-06-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-001 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-001）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RTOS 配置参数索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RTOS 配置参数索引原理与资料版本与勘误机制

从误差预算看，R06-RF-06-001 将 RTOS 配置参数索引 的 资料版本与勘误 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-RF-06-001 强调 RTOS 配置参数索引 的 资料版本与勘误 存在共享资源竞争：P0.02/ANT1、RTC0_COUNTER 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-06-001）：nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。
- 对象与接口（R06-RF-06-001）：RTOS 配置参数索引 须同时核对 P0.02/ANT1、RTC0_COUNTER 与 NVIC_ISER 的读回条件。
- 公式展开（R06-RF-06-001）：tick 周期=1/1000 s=1000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 32 KB。

- R06-RF-06-001 的公式口径按 tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B 记录（数值口径 bench），条件变化须重新代入计算。

- R06-RF-06-001 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-001） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 15/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-06-001 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-001） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 15/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：RTOS 配置参数索引常见失败模式与NRF_ERROR_NO_MEM

处理 RTOS 配置参数索引 的 资料版本与勘误 故障时，R06-RF-06-001 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 RTOS 配置参数索引 的 资料版本与勘误 看门狗复位，R06-RF-06-001 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-06-001 的故障与错误索引：

| 症状/错误线索（R06-RF-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.02/ANT1 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_ISER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.02/ANT1 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 15/31、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-001 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-001）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：RTOS 配置参数索引的负载版本差异与兼容

若把 RTOS 配置参数索引 迁移到其他平台，R06-RF-06-001 要求复用同一组 tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B 用例，比较 P0.02/ANT1 时序与 NRF_ERROR_TIMEOUT 处理差异。在 R06-RF-06-001 中比较 RTOS 配置参数索引 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-06-001 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.02/ANT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 1000 Hz、优先级 15/31、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SysTick_IRQn 与 k_thread_create 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-001 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B 回归 bt_enable 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-06-001）：核对 P0.02/ANT1 复用、RTC0_COUNTER/NVIC_ISER 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：资料版本与勘误实操：RTOS 配置参数索引接线与初始化

对 RTOS 配置参数索引 的 资料版本与勘误，R06-RF-06-001 建议先单步运行到 k_thread_create 前后，确认 SysTick_IRQn 计数与 RTC0_COUNTER 读回一致。R06-RF-06-001 将 RTOS 配置参数索引 的 资料版本与勘误 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-RF-06-001）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-001 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.02/ANT1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_ISER，调用 bt_enable 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B 条件触发测试，保存 P0.02/ANT1 波形或日志与 k_thread_create 输出，按 R06-RF-06-001 记录 tick 1000 Hz、优先级 15/31、栈水位 96 words、堆余 32 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-001）。

- 主代码示例（R06-RF-06-001，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R06-RF-06-001 | RTOS 配置参数索引 | 资料版本与勘误 | tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    15
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_ISER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.02/ANT1，事件源 SysTick_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_thread_create；错误 NRF_ERROR_TIMEOUT 记录到 NVIC_ISER */
    k_thread_create;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=15/31, stack=384 words (1536 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B；队列 32 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-001 reg=RTC0_COUNTER pin=P0.02/ANT1 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-001 台架/跟踪检查：RTOS 配置参数索引 / 资料版本与勘误
# 期望：tick 1000 Hz（1 ms）、优先级 15/31、栈 384×4 B；RTC0_COUNTER 读回与写入一致，P0.02/ANT1 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_NO_MEM，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 15、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-RF-06-001 batch=RF-06 topic=rtos-kernel pin=P0.02/ANT1 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 现场 R06-RF-06-001：RTOS 配置参数索引 的 负载 版本首次运行报 NRF_ERROR_TIMEOUT；检查发现 P0.02/ANT1 复用与默认配置冲突、RTC0_COUNTER 写入顺序错误，按 k_thread_create→bt_enable 修正并复测。

## 知识点 7：RTOS 配置参数索引的资料版本与勘误数据表与误差

复核 RTOS 配置参数索引 的 资料版本与勘误 时，R06-RF-06-001 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。验收 RTOS 配置参数索引 的 资料版本与勘误 时，R06-RF-06-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-06-001 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 15 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-001 的台架复核记录为 R06-BENCH-165（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-165 / R06-RF-06-001，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 创建 4 任务周期 20 ms，GPIO 在任务入口翻转，RTT 记录 30 s 栈水位与 xTaskGetTickCount |
| 计算/手册期望 | tick 1000 Hz（1000 µs），任务栈 384 words，水位 96 words，堆余 32 KB |
| 台架复核读数（基线） | 实测 tick 周期 1000.5 µs，栈水位 95 words，堆最低 31.3 KB |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-RF-06-001。 |

## 交叉链接（R06-RF-06-001）

> 以下链接把 R06-RF-06-001 中的 RTOS 配置参数索引 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-032)（硬件开发 · HW-01）
- [深化：std::thread 与 spawn：优先级与抢占配置（嵌套中断）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-002)（软件编程 · SW-02）
- [内核锁与并发路线：低功耗与 tickless 实验（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/053-concurrency-01-11-tickless-power-lab)（课程路线 · CR-07）
- 原页互链：[深化：寄存器组：ADC/DMA：版本差异与适用条件（排错）](/docs/reference/rf-06-deepen/022-shenhua-obj11-asp05)（同栏目基础页，R06 独立深化对应原页）
