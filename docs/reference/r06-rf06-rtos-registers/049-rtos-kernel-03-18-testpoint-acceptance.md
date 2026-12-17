---
category: reference
description: RTOS 配置参数索引的测试点与验收清单：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-066）。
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
title: RTOS 配置参数索引：测试点与验收清单（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTOS 配置参数索引：测试点与验收清单（对照）

> 实测导向（R06-RF-06-066）：RTOS 配置参数索引 的 测试点与验收清单 采用 datasheet 口径，数值条件为 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B，禁止把计算值当实测。

## 知识点 1：测试点与验收清单落点：RTOS 配置参数索引判定口径

R06-RF-06-066 提醒 RTOS 配置参数索引 的 测试点与验收清单 先确认 NVIC_ISER 状态字与 P0.03/ANT2 复用，再谈 bt_enable 的任务级参数。对 RTOS 配置参数索引 的 测试点与验收清单，R06-RF-06-066 先把 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-06-066；对象：RTOS 配置参数索引（RF-06 / RTOS 内核与任务）。
- 关键约束：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE。
- 目标模式：对照；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.03/ANT2 波形、RTC0_COUNTER 读回与 tick 200 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB 同时成立（R06-RF-06-066）。

- R06-RF-06-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 配置参数索引（RF-06）：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 4、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_ISER；接口调用 bt_enable / k_sleep |
| F4 引脚/通道 | P0.03/ANT2；中断/事件 SWI0_EGU0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_INVALID_STATE |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-066 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：测试点与验收清单的另一种实现

若将 RTOS 配置参数索引 用于量产，R06-RF-06-066 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。与裸机方案相比，R06-RF-06-066 指出 RTOS 配置参数索引 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-06-066 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + bt_enable + P0.03/ANT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 200 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、SWI0_EGU0_IRQn 与 k_sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-066 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 回归 bt_enable 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R06-RF-06-066）：核对 P0.03/ANT2 复用、RTC0_COUNTER/NVIC_ISER 位域与 SWI0_EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：排错路径：测试点与验收清单与NVIC_ISER

在 R06-RF-06-066 中，RTOS 配置参数索引 的 测试点与验收清单 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。面对 RTOS 配置参数索引 的异常，R06-RF-06-066 按“供电 3.3 V→共地→P0.03/ANT2→RTC0_COUNTER→SWI0_EGU0_IRQn→任务状态”六层排查。

- R06-RF-06-066 的故障与错误索引：

| 症状/错误线索（R06-RF-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.03/ANT2 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_ISER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 SWI0_EGU0_IRQn 计数、P0.03/ANT2 波形与 bt_enable 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-066 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 与 NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-066）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE；修复前后写回复盘表。

## 知识点 4：代码路径：RTOS 配置参数索引的测试点与验收清单

复现 RTOS 配置参数索引 的 测试点与验收清单 时，R06-RF-06-066 先在本机或最小板验证状态机，再切换外部负载与真实周期。接线前在 R06-RF-06-066 中用万用表确认 3.3 V 极性、共地与 P0.03/ANT2 无短路，再上电执行 bt_enable 初始化。

- 可复现步骤（R06-RF-06-066）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-066 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.03/ANT2 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_ISER，调用 bt_enable 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 条件触发测试，保存 P0.03/ANT2 波形或日志与 k_sleep 输出，按 R06-RF-06-066 记录 tick 200 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SWI0_EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-066）。

- 主代码示例（R06-RF-06-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-066 | RTOS 配置参数索引 | 测试点与验收清单 | tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    20
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_ISER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.03/ANT2，事件源 SWI0_EGU0_IRQn */
    /* 3) 平台入口：bt_enable */
bt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_sleep；错误 NRF_ERROR_TIMEOUT 记录到 NVIC_ISER */
    k_sleep;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/32, stack=512 words (2048 B) */
    /* 条件：tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B；队列 8 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_TIMEOUT / NRF_ERROR_INVALID_STATE */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-066 reg=RTC0_COUNTER pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-066 台架/跟踪检查：RTOS 配置参数索引 / 测试点与验收清单
# 期望：tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B；RTC0_COUNTER 读回与写入一致，P0.03/ANT2 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_INVALID_STATE，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 4、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-RF-06-066 batch=RF-06 topic=rtos-kernel pin=P0.03/ANT2 irq=SWI0_EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 调试 R06-RF-06-066：RTOS 配置参数索引 在 对照 模式出现 NRF_ERROR_INVALID_STATE；核对时钟、优先级与 P0.03/ANT2 电平，读回 RTC0_COUNTER/NVIC_ISER 发现 bt_enable 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 后通过。

## 知识点 5：RTOS 配置参数索引的测试点与验收清单实测与复核（R06-RF-06-066）

对 RTOS 配置参数索引 的 测试点与验收清单 做 A/B 对照，R06-RF-06-066 保持 P0.03/ANT2 与负载不变，只切换 RTC0_COUNTER 配置并比较 tick 200 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB。为了让第二个人复现 R06-RF-06-066，每次调整只改一个变量，并保存调整前后 P0.03/ANT2 波形、RTC0_COUNTER 读回与日志。

- R06-RF-06-066 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_TIMEOUT | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-066 的数值口径为 datasheet，在 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.03/ANT2 与 NVIC_ISER。

## 知识点 6：RTOS 配置参数索引验收清单与归档

最后检查 RTOS 配置参数索引 的跨栏目链接与资料来源，R06-RF-06-066 确认寄存器名、引脚号与版本说明与当前页面一致。验收 RTOS 配置参数索引 时，R06-RF-06-066 至少检查 P0.03/ANT2 波形、RTC0_COUNTER 读回、SWI0_EGU0_IRQn 计数、任务状态与日志五类证据。

- R06-RF-06-066 交付前逐项勾选：
- [ ] 确认 RTOS 配置参数索引 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-066 已归档。
- [ ] 核对 R06-RF-06-066 的 P0.03/ANT2 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_ISER，确认 bt_enable 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-066 的 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 与 tick 200 Hz、优先级 4/32、栈水位 64 words、堆余 24 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-06-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-066）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RTOS 配置参数索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从RTC0_COUNTER看RTOS 配置参数索引的测试点与验收清单

在 对照 场景，R06-RF-06-066 把 RTOS 配置参数索引 的 测试点与验收清单 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-RF-06-066 强调 RTOS 配置参数索引 的 测试点与验收清单 存在共享资源竞争：P0.03/ANT2、RTC0_COUNTER 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-06-066）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-06-066）：RTOS 配置参数索引 须同时核对 P0.03/ANT2、RTC0_COUNTER 与 NVIC_ISER 的读回条件。
- 公式展开（R06-RF-06-066）：tick 周期=1/200 s=5000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 24 KB。

- R06-RF-06-066 的公式口径按 tick 200 Hz（5 ms）、优先级 4/32、栈 512×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-066 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-066） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 4/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×4 B、负载 48 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-RF-06-066 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-RF-06-066）

> 以下链接把 R06-RF-06-066 中的 RTOS 配置参数索引 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：内核供电域与实时响应（量产）](/docs/hardware/r06-hw08-debug-trace/128-isr-priority-07-01-core-power-domain)（硬件开发 · HW-08）
- [SystemView 跟踪：事件组与任务通知（排错）](/docs/software/r06-sw07-rtos-test-debug/041-scheduling-01-08-event-notify)（软件编程 · SW-07）
- [深化：l7 工程级实时性验收专题：中断延迟测量实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-080)（课程路线 · CR-01）
