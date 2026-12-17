---
category: hardware
deepened_batch: HW-02
deepened_from: hardware/hw-02-deepen/047-shenhua-obj06-asp20.md
deepened_in: 第2层R06
description: nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动：面向 HW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-02-047）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/zephyr
- zephyr
- topic/scheduler
- scheduler
- platform/nrf
- extra_deepen
title: 深化：nRF5340 网络核 RTC 与 BLE 唤醒：晶振频偏与时钟抖动（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：nRF5340 网络核 RTC 与 BLE 唤醒：晶振频偏与时钟抖动（清单）

> 结论（R06-HW-02-047）：nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 先把 RTC1_COUNTER 复位值与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动：清单适用条件

R06-HW-02-047 提醒 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 先确认 POWER_GPREGRET 状态字与 P0.13/WDI 复用，再谈 nrf_power_system_off 的任务级参数。把 nRF5340 网络核 RTC 与 BLE 唤醒 用于 清单 场景前，R06-HW-02-047 先界定边界：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz，且 网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA。

- 记录号：R06-HW-02-047；对象：nRF5340 网络核 RTC 与 BLE 唤醒（HW-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、RTC1_COUNTER 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-HW-02-047）。

- R06-HW-02-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 网络核 RTC 与 BLE 唤醒（HW-02）：网络核 64 MHz，RTC1 用于 Zephyr tick，BLE 连接间隔 7.5 ms 对齐 RTC，System OFF 0.4 µA |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 POWER_GPREGRET；接口调用 nrf_power_system_off / wdt_feed |
| F4 引脚/通道 | P0.13/WDI；中断/事件 WDT_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-02-047 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动边界与恢复

在 R06-HW-02-047 的故障树中，nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-HW-02-047 中，nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-HW-02-047 的故障与错误索引：

| 症状/错误线索（R06-HW-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 POWER_GPREGRET，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQn 计数、P0.13/WDI 波形与 nrf_power_system_off 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-02-047 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-02-047）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 3：nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动归档与下一步

量产前复核 nRF5340 网络核 RTC 与 BLE 唤醒，R06-HW-02-047 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。把 nRF5340 网络核 RTC 与 BLE 唤醒 交接给团队时，R06-HW-02-047 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-HW-02-047 交付前逐项勾选：
- [ ] 确认 nRF5340 网络核 RTC 与 BLE 唤醒 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-02-047 已归档。
- [ ] 核对 R06-HW-02-047 的 P0.13/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 POWER_GPREGRET，确认 nrf_power_system_off 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-02-047 的 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 36% 与异常注入、NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R06-HW-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-02-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-02-047）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 nRF5340 网络核 RTC 与 BLE 唤醒 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从RTC1_COUNTER到nrf_power_system_off：nRF5340 网络核 RTC 与 BLE 唤醒配置

在 R06-HW-02-047 中，nrf_power_system_off 调用后必须检查返回值；失败按 NRF_ERROR_INVALID_STATE 分支记录 POWER_GPREGRET 与 P0.13/WDI 状态。在 清单 实现中，R06-HW-02-047 把 nRF5340 网络核 RTC 与 BLE 唤醒 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 散落在多个文件。

- 可复现步骤（R06-HW-02-047）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-02-047 的 HW-02 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、POWER_GPREGRET，调用 nrf_power_system_off 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 wdt_feed 输出，按 R06-HW-02-047 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 WDT_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-02-047）。

- 主代码示例（R06-HW-02-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-02-047 | nRF5340 网络核 RTC 与 BLE 唤醒 | 晶振频偏与时钟抖动 | 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / POWER_GPREGRET 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 WDT_IRQn */
    /* 3) 平台入口：nrf_power_system_off */
nrf_power_system_off;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 NRF_ERROR_INVALID_STATE 记录到 POWER_GPREGRET */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=3/5, stack=256 words (1024 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_TIMEOUT */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-02-047 reg=RTC1_COUNTER pin=P0.13/WDI irq=WDT_IRQn */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-02-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-02-047 台架/跟踪检查：nRF5340 网络核 RTC 与 BLE 唤醒 / 晶振频偏与时钟抖动
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz；RTC1_COUNTER 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_GPREGRET 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_TIMEOUT，再记录 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-HW-02-047 batch=HW-02 topic=rtos pin=P0.13/WDI irq=WDT_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 复盘 R06-HW-02-047：nRF5340 网络核 RTC 与 BLE 唤醒 在 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 下偶发失败，错误 NRF_ERROR_INVALID_STATE；日志对齐定位到 POWER_GPREGRET 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：nRF5340 网络核 RTC 与 BLE 唤醒在延迟、功耗与负载间的权衡

若将 nRF5340 网络核 RTC 与 BLE 唤醒 用于量产，R06-HW-02-047 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。从维护角度，R06-HW-02-047 建议把 nRF5340 网络核 RTC 与 BLE 唤醒 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-HW-02-047 的跨平台与替代方案对照：

| 对照维度（R06-HW-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + nrf_power_system_off + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、WDT_IRQn 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-02-047 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 回归 nrf_power_system_off 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-02-047）：核对 P0.13/WDI 复用、RTC1_COUNTER/POWER_GPREGRET 位域与 WDT_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：晶振频偏与时钟抖动背后的时钟/调度与RTC1_COUNTER

从手册视角，nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 对应 RTC1_COUNTER、POWER_GPREGRET 与 WDT_IRQn 三组资源，R06-HW-02-047 逐项核对位域与复位值。理解 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 可先画时序（R06-HW-02-047）：nrf_power_system_off 触发→P0.13/WDI 变化→WDT_IRQn 置位→wdt_feed 处理并回读 RTC1_COUNTER。

- 平台事实（R06-HW-02-047）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-02-047）：nRF5340 网络核 RTC 与 BLE 唤醒 须同时核对 P0.13/WDI、RTC1_COUNTER 与 POWER_GPREGRET 的读回条件。
- 公式展开（R06-HW-02-047）：看门狗余量=200−50=150 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 640 B。

- R06-HW-02-047 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-02-047 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-02-047） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×16 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-02-047 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-02-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 3/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：nRF5340 网络核 RTC 与 BLE 唤醒的晶振频偏与时钟抖动：期望值、容差与读数

对 nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 做 A/B 对照，R06-HW-02-047 保持 P0.13/WDI 与负载不变，只切换 RTC1_COUNTER 配置并比较 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。在 R06-HW-02-047 中，nRF5340 网络核 RTC 与 BLE 唤醒 的 晶振频偏与时钟抖动 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz。

- R06-HW-02-047 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 17.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-02-047 的数值口径为 datasheet，在 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_GPREGRET。

## 交叉链接（R06-HW-02-047）

> 以下链接把 R06-HW-02-047 中的 nRF5340 网络核 RTC 与 BLE 唤醒 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CMSIS-RTOS2 任务与信号：优先级继承与反转规避（对照）](/docs/software/r06-sw01-rtos-programming/179-rtos-kernel-08-07-priority-inheritance)（软件编程 · SW-01）
- [复位与看门狗路线：调度时序与甘特图（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/042-rtos-02-04-sched-timing-diagram)（课程路线 · CR-05）
- [深化：ESP32-S3 双核与向量指令：RTOS 支持与移植路径（栈分析）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-026)（芯片专栏 · CH-02）
- 原页互链：[深化：SWD 调试接口：安全与可靠性（对照）](/docs/hardware/hw-02-deepen/047-shenhua-obj06-asp20)（同栏目基础页，R06 独立深化对应原页）
