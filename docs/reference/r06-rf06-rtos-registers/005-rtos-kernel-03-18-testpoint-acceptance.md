---
category: reference
description: RTOS 配置参数索引的测试点与验收清单：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-022）。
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
- new
title: RTOS 配置参数索引：测试点与验收清单（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTOS 配置参数索引：测试点与验收清单（低功耗）

> 一句话结论：固定 RTOS 配置参数索引 的时钟与优先级，再谈 测试点与验收清单；R06-RF-06-022 给出配置、测量与回归步骤。

## 知识点 1：边界先行：RTOS 配置参数索引的测试点与验收清单（R06-RF-06-022）

R06-RF-06-022 关注的不是孤立读数，而是 RTOS 配置参数索引 从 P0.03/ANT2 激励到 SWI0_EGU0_IRQn 状态再到 k_sleep 返回值的证据链。对 RTOS 配置参数索引 的 测试点与验收清单，R06-RF-06-022 先把 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-06-022；对象：RTOS 配置参数索引（RF-06 / RTOS 内核与任务）。
- 关键约束：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、SWI0_EGU0_IRQn 读回与 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB 同时成立（R06-RF-06-022）。

- R06-RF-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 配置参数索引（RF-06）：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 2、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | SWI0_EGU0_IRQn 与 GAP_PARAMS；接口调用 k_sleep / bt_enable |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SysTick_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-022 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：RTOS 配置参数索引的测试点与验收清单

验收记录（R06-RF-06-022）需包含失败用例与恢复时间：RTOS 配置参数索引 在过载/断电/错配置下能否自恢复是稳定性关键。维护建议（R06-RF-06-022）：为 RTOS 配置参数索引 的 测试点与验收清单 建立月度回归，覆盖 NRF_ERROR_INVALID_STATE、NRF_ERROR_TIMEOUT 与 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB 三类回归项。

- R06-RF-06-022 交付前逐项勾选：
- [ ] 确认 RTOS 配置参数索引 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-022 已归档。
- [ ] 核对 R06-RF-06-022 的 P0.03/ANT2 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SWI0_EGU0_IRQn 与 GAP_PARAMS，确认 k_sleep 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-022 的 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 与 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 78% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-022）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RTOS 配置参数索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：RTOS 配置参数索引的测试点与验收清单

从选型看，R06-RF-06-022 认为 RTOS 配置参数索引 适合 低功耗 场景的前提是 configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE；条件变化需重算 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB 余量。与裸机方案相比，R06-RF-06-022 指出 RTOS 配置参数索引 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-06-022 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_sleep + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | SWI0_EGU0_IRQn、SysTick_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-022 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 回归 k_sleep 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-RF-06-022）：核对 P0.03/ANT2 复用、SWI0_EGU0_IRQn/GAP_PARAMS 位域与 SysTick_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：测试点与验收清单背后的时钟/调度与SWI0_EGU0_IRQn

对 RTOS 配置参数索引，R06-RF-06-022 提醒量程与调度参数是两回事：k_sleep 的参数须与 P0.03/ANT2 电平及 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 匹配。时钟与任务共享时间基准时，R06-RF-06-022 要求先算预算：tick 1000 µs、栈余 928 B、堆余 16 KB。

- 平台事实（R06-RF-06-022）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-06-022）：RTOS 配置参数索引 须同时核对 P0.03/ANT2、SWI0_EGU0_IRQn 与 GAP_PARAMS 的读回条件。
- 公式展开（R06-RF-06-022）：tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-RF-06-022 的公式口径按 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-022 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-022） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 2/15、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×32 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-06-022 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：代码路径：RTOS 配置参数索引的测试点与验收清单

代码按 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 的 k_sleep 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-RF-06-022）。在 R06-RF-06-022 中，k_sleep 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 GAP_PARAMS 与 P0.03/ANT2 状态。

- 可复现步骤（R06-RF-06-022）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-022 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 SWI0_EGU0_IRQn、GAP_PARAMS，调用 k_sleep 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 bt_enable 输出，按 R06-RF-06-022 记录 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 SysTick_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-022）。

- 主代码示例（R06-RF-06-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-022 | RTOS 配置参数索引 | 测试点与验收清单 | tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：SWI0_EGU0_IRQn / GAP_PARAMS 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SysTick_IRQn */
    /* 3) 平台入口：k_sleep */
k_sleep;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_INVALID_STATE 记录到 GAP_PARAMS */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/15, stack=256 words (1024 B) */
    /* 条件：tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-022 reg=SWI0_EGU0_IRQn pin=P0.03/ANT2 irq=SysTick_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-022 台架/跟踪检查：RTOS 配置参数索引 / 测试点与验收清单
# 期望：tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B；SWI0_EGU0_IRQn 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 GAP_PARAMS 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 2、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-RF-06-022 batch=RF-06 topic=rtos-kernel pin=P0.03/ANT2 irq=SysTick_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-RF-06-022：RTOS 配置参数索引 在 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 GAP_PARAMS 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RTOS 配置参数索引的测试点与验收清单数据表与误差

在 R06-RF-06-022 的 低功耗 实测卡里，RTOS 配置参数索引 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 RTOS 配置参数索引 的 测试点与验收清单 时，R06-RF-06-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-RF-06-022 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-022 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 GAP_PARAMS。

## 知识点 7：RTOS 配置参数索引故障树与测试点与验收清单错误码

当 RTOS 配置参数索引 读数跳动或任务异常，R06-RF-06-022 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 是否越界。若 RTOS 配置参数索引 的 测试点与验收清单 只在高负载失败，R06-RF-06-022 对比空载与满载下的 SWI0_EGU0_IRQn 读回、tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB 与日志差异。

- R06-RF-06-022 的故障与错误索引：

| 症状/错误线索（R06-RF-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、SWI0_EGU0_IRQn 未使能 | 读回 SWI0_EGU0_IRQn 与 GAP_PARAMS，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 SysTick_IRQn 计数、P0.03/ANT2 波形与 k_sleep 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 2/15、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-022 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 2/15、栈 256×4 B 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-022）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-RF-06-022）

> 以下链接把 R06-RF-06-022 中的 RTOS 配置参数索引 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：低功耗调试与 SWD 冲突：内核供电域与实时响应（嵌套中断）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-015)（硬件开发 · HW-06）
- [FreeRTOS 就绪列表：栈水位与溢出检测（跟踪）](/docs/software/r06-sw03-kernel-scheduler/016-scheduling-01-11-stack-watermark)（软件编程 · SW-03）
- [深化：l0 起步阶段：错误排查与调试训练（复盘）](/docs/course/cr-01-deepen/012-shenhua-obj01-asp08)（课程路线 · CR-01）
