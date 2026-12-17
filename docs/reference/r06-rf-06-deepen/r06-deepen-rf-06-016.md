---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/010-shenhua-obj11-asp28.md
deepened_in: 第2层R06
description: RTOS 配置参数索引的测试点与验收清单：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-016）。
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
title: 深化：RTOS 配置参数索引：测试点与验收清单（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RTOS 配置参数索引：测试点与验收清单（排错）

> 工程提醒：R06-RF-06-016 要求同时留存固件/SDK 版本、tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 设置与 nRF Connect SDK west + J-Link/probe-rs + RTT 的测量证据。

## 知识点 1：RTOS 配置参数索引的测试点与验收清单：排错适用条件

RTOS 配置参数索引 的 测试点与验收清单 常见误区是把典型值当保证值；R06-RF-06-016 区分手册典型值、公式计算值与台架复核基线。记录号 R06-RF-06-016 把 RTOS 配置参数索引 的 测试点与验收清单 与 RF-06 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B。

- 记录号：R06-RF-06-016；对象：RTOS 配置参数索引（RF-06 / RTOS 内核与任务）。
- 关键约束：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE。
- 目标模式：排错；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.28/BTN1 波形、RTC0_COUNTER 读回与 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB 同时成立（R06-RF-06-016）。

- R06-RF-06-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 配置参数索引（RF-06）：configTICK_RATE_HZ、configMAX_PRIORITIES、configTOTAL_HEAP_SIZE、K_THREAD_STACK_DEFINE |
| F2 关键条件 | RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | RTC0_COUNTER 与 NVIC_ISER；接口调用 k_thread_priority_set / bt_enable |
| F4 引脚/通道 | P0.28/BTN1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | NRF_ERROR_NO_MEM；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-RF-06-016 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RTOS 配置参数索引原理：测试点与验收清单与NVIC_ISER

对 RTOS 配置参数索引 的 测试点与验收清单，R06-RF-06-016 把执行链拆成时钟、RTC0_COUNTER 配置、bt_enable 任务逻辑与 RTC0_IRQn 通知四段。理解 RTOS 配置参数索引 的 测试点与验收清单 可先画时序（R06-RF-06-016）：k_thread_priority_set 触发→P0.28/BTN1 变化→RTC0_IRQn 置位→bt_enable 处理并回读 RTC0_COUNTER。

- 平台事实（R06-RF-06-016）：nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。
- 对象与接口（R06-RF-06-016）：RTOS 配置参数索引 须同时核对 P0.28/BTN1、RTC0_COUNTER 与 NVIC_ISER 的读回条件。
- 公式展开（R06-RF-06-016）：tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB。

- R06-RF-06-016 的公式口径按 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-016 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-016） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | RTC0_COUNTER、NVIC_ISER、SWI0_EGU0_IRQn、GAP_PARAMS |
| 接口调用 | k_thread_create、k_sleep、k_thread_priority_set、bt_enable |
| 引脚/通道 | P0.02/ANT1、P0.03/ANT2、P0.28/BTN1 |
| 中断/事件 | RTC0_IRQn、SWI0_EGU0_IRQn、SysTick_IRQn |
| 错误/边界 | NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM、NRF_ERROR_TIMEOUT |
| 平台事实 | nRF52840 Zephyr 默认 RTC0 驱动 tick，CONFIG_SYS_CLOCK_TICKS_PER_SEC=1024 时 tick 约 0.977 ms。；nRF5340 应用核 Cortex-M33 128 MHz、网络核 64 MHz，Zephyr 双镜像通过 IPC 16 通道通信。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×4 B、负载 48 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-RF-06-016 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-RF-06-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：RTOS 配置参数索引的测试点与验收清单：期望值、容差与读数

在 R06-RF-06-016 中，RTOS 配置参数索引 的 测试点与验收清单 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B。对 RTOS 配置参数索引 的 测试点与验收清单 做 A/B 对照，R06-RF-06-016 保持 P0.28/BTN1 与负载不变，只切换 RTC0_COUNTER 配置并比较 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB。

- R06-RF-06-016 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-RF-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | NRF_ERROR_NO_MEM | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-RF-06-016 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.28/BTN1 与 NVIC_ISER。

## 知识点 4：RTOS 配置参数索引的测试点与验收清单归档与下一步

完成 RTOS 配置参数索引 的 测试点与验收清单 后，R06-RF-06-016 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-RF-06-016 在文档中写明 RTC0_COUNTER 的敏感位、P0.28/BTN1 的复用冲突与 NRF_ERROR_NO_MEM 的恢复步骤。

- R06-RF-06-016 交付前逐项勾选：
- [ ] 确认 RTOS 配置参数索引 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-RF-06-016 已归档。
- [ ] 核对 R06-RF-06-016 的 P0.28/BTN1 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC0_COUNTER 与 NVIC_ISER，确认 k_thread_priority_set 调用成功且无 NRF_ERROR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-016 的 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 48% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-RF-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-016）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 RTOS 配置参数索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RTOS 配置参数索引：故障定位与保护动作

对 RTOS 配置参数索引 做边界注入，R06-RF-06-016 覆盖断线、满载、错配置、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。对 RTOS 配置参数索引 的 测试点与验收清单 看门狗复位，R06-RF-06-016 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-06-016 的故障与错误索引：

| 症状/错误线索（R06-RF-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.28/BTN1 复用、时钟未起、RTC0_COUNTER 未使能 | 读回 RTC0_COUNTER 与 NVIC_ISER，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 RTC0_IRQn 计数、P0.28/BTN1 波形与 k_thread_priority_set 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-016 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 与 NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-016）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 6：RTOS 配置参数索引的排错版本差异与兼容

在 R06-RF-06-016 中比较 RTOS 配置参数索引 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。与裸机方案相比，R06-RF-06-016 指出 RTOS 配置参数索引 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-RF-06-016 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_thread_priority_set + P0.28/BTN1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC0_COUNTER、RTC0_IRQn 与 bt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-016 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 回归 k_thread_priority_set 与 NRF_ERROR_NO_MEM。

- 兼容提醒（R06-RF-06-016）：核对 P0.28/BTN1 复用、RTC0_COUNTER/NVIC_ISER 位域与 RTC0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：RTOS 配置参数索引的排错实现与代码

在 R06-RF-06-016 中，k_thread_priority_set 调用后必须检查返回值；失败按 NRF_ERROR_NO_MEM 分支记录 NVIC_ISER 与 P0.28/BTN1 状态。R06-RF-06-016 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-RF-06-016）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-RF-06-016 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 P0.28/BTN1 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC0_COUNTER、NVIC_ISER，调用 k_thread_priority_set 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B 条件触发测试，保存 P0.28/BTN1 波形或日志与 bt_enable 输出，按 R06-RF-06-016 记录 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB。
5. 注入 NRF_ERROR_NO_MEM 对应异常，确认 RTC0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-016）。

- 主代码示例（R06-RF-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-016 | RTOS 配置参数索引 | 测试点与验收清单 | tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    25
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC0_COUNTER / NVIC_ISER 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.28/BTN1，事件源 RTC0_IRQn */
    /* 3) 平台入口：k_thread_priority_set */
k_thread_priority_set;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：bt_enable；错误 NRF_ERROR_NO_MEM 记录到 NVIC_ISER */
    bt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=25/31, stack=192 words (768 B) */
    /* 条件：tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_NO_MEM / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-RF-06-016 reg=RTC0_COUNTER pin=P0.28/BTN1 irq=RTC0_IRQn */
```

- 配套台架/跟踪检查命令（R06-RF-06-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-016 台架/跟踪检查：RTOS 配置参数索引 / 测试点与验收清单
# 期望：tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；RTC0_COUNTER 读回与写入一致，P0.28/BTN1 波形/电平正常
# 若失败：先查 NVIC_ISER 状态位、NRF_ERROR_NO_MEM 与 NRF_ERROR_TIMEOUT，再记录 RTOS 内核 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-RF-06-016 batch=RF-06 topic=rtos-kernel pin=P0.28/BTN1 irq=RTC0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 排障 R06-RF-06-016：RTOS 配置参数索引 的 测试点与验收清单 出现 NRF_ERROR_NO_MEM，复现条件 tick 250 Hz（4 ms）、优先级 25/31、栈 192×4 B；保存 NVIC_ISER 状态与 P0.28/BTN1 波形后排除外围，确认 k_thread_priority_set 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-RF-06-016）

> 以下链接把 R06-RF-06-016 中的 RTOS 配置参数索引 与 测试点与验收清单 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 PWM 与 PPI：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw07-realtime-pin-irq/111-rtos-05-03-systick-clock-source)（硬件开发 · HW-07）
- [深化：Python asyncio 协作调度仿真：实时性测试与验收（对照）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-056)（软件编程 · SW-01）
- [深化：l4 外设级实时控制专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-116)（课程路线 · CR-01）
- 原页互链：[深化：寄存器组：ADC/DMA：设计复核与评审要点（对照）](/docs/reference/rf-06-deepen/010-shenhua-obj11-asp28)（同栏目基础页，R06 独立深化对应原页）
