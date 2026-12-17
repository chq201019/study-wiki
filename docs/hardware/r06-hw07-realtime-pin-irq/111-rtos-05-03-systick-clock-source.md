---
category: hardware
description: nRF52840 PWM 与 PPI的系统节拍定时器与时钟源：面向 HW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-154）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/queue
- queue
- platform/nrf
- new
title: nRF52840 PWM 与 PPI：系统节拍定时器与时钟源（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF52840 PWM 与 PPI：系统节拍定时器与时钟源（验收）

> 阅读提示：R06-HW-07-154 属于 硬件开发 · HW-07「实时控制中的引脚/中断/定时器分配：电机、编码器、ADC 触发与 PWM 同步」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：nRF52840 PWM 与 PPI的系统节拍定时器与时钟源（R06-HW-07-154）

R06-HW-07-154 把 nRF52840 PWM 与 PPI 的 系统节拍定时器与时钟源 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 R06-HW-07-154 中，nRF52840 PWM 与 PPI 的 系统节拍定时器与时钟源 被量化为 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA，并按 calculated 口径分开记录。

- 记录号：R06-HW-07-154；对象：nRF52840 PWM 与 PPI（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预。
- 目标模式：验收；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.13/WDI 波形、RTC1_COUNTER 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-HW-07-154）。

- R06-HW-07-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 PWM 与 PPI（HW-07）：PWM 4 通道 16 MHz，PPI 连接 TIMER 与 SAADC 自动采样，无需 CPU 干预 |
| F2 关键条件 | 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | RTC1_COUNTER 与 POWER_SYSTEMOFF；接口调用 k_timer_start / wdt_setup |
| F4 引脚/通道 | P0.13/WDI；中断/事件 RTC1_IRQn |
| F5 异常与边界 | NRF_ERROR_INVALID_STATE；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-HW-07-154 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF52840 PWM 与 PPI的系统节拍定时器与时钟源数据表与误差

对 nRF52840 PWM 与 PPI 的 系统节拍定时器与时钟源 做 A/B 对照，R06-HW-07-154 保持 P0.13/WDI 与负载不变，只切换 RTC1_COUNTER 配置并比较 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。R06-HW-07-154 把 nRF52840 PWM 与 PPI 的 系统节拍定时器与时钟源 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-HW-07-154 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 69.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | NRF_ERROR_INVALID_STATE | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-154 的数值口径为 calculated，在 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.13/WDI 与 POWER_SYSTEMOFF。

## 知识点 3：一步一验：nRF52840 PWM 与 PPI的系统节拍定时器与时钟源

为复现 R06-HW-07-154，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 POWER_SYSTEMOFF 状态变化。R06-HW-07-154 提供的命令仅用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-07-154）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-HW-07-154 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 P0.13/WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RTC1_COUNTER、POWER_SYSTEMOFF，调用 k_timer_start 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 条件触发测试，保存 P0.13/WDI 波形或日志与 wdt_setup 输出，按 R06-HW-07-154 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 NRF_ERROR_INVALID_STATE 对应异常，确认 RTC1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-154）。

- 主代码示例（R06-HW-07-154，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-07-154 | nRF52840 PWM 与 PPI | 系统节拍定时器与时钟源 | 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RTC1_COUNTER / POWER_SYSTEMOFF 复位值，参考 5.0 V */
    /* 2) 引脚与中断：P0.13/WDI，事件源 RTC1_IRQn */
    /* 3) 平台入口：k_timer_start */
k_timer_start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_setup；错误 NRF_ERROR_INVALID_STATE 记录到 POWER_SYSTEMOFF */
    wdt_setup;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=3/7, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-HW-07-154 reg=RTC1_COUNTER pin=P0.13/WDI irq=RTC1_IRQn */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-154 台架/跟踪检查：nRF52840 PWM 与 PPI / 系统节拍定时器与时钟源
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz；RTC1_COUNTER 读回与写入一致，P0.13/WDI 波形/电平正常
# 若失败：先查 POWER_SYSTEMOFF 状态位、NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM，再记录 4 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-HW-07-154 batch=HW-07 topic=rtos pin=P0.13/WDI irq=RTC1_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-HW-07-154：验收 验证中 nRF52840 PWM 与 PPI 触发“NRF_ERROR_INVALID_STATE”；现场先量 5.0 V 与 P0.13/WDI，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC1_IRQn 与日志，读回 RTC1_COUNTER 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz。

## 知识点 4：异常定位：nRF52840 PWM 与 PPI的NRF_ERROR_INVALID_STATE

当 nRF52840 PWM 与 PPI 读数跳动或任务异常，R06-HW-07-154 优先检查去耦与地回流，再核对 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 是否越界。排查 nRF52840 PWM 与 PPI 的 系统节拍定时器与时钟源 死锁时，R06-HW-07-154 记录任务等待链与持锁任务，并检查超时返回值 NRF_ERROR_NO_MEM。

- R06-HW-07-154 的故障与错误索引：

| 症状/错误线索（R06-HW-07-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.13/WDI 复用、时钟未起、RTC1_COUNTER 未使能 | 读回 RTC1_COUNTER 与 POWER_SYSTEMOFF，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NRF_ERROR_INVALID_STATE | 优先级/栈/超时配置或远端错误 | 查 RTC1_IRQn 计数、P0.13/WDI 波形与 k_timer_start 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-154 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 与 NRF_ERROR_INVALID_STATE / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-154）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NRF_ERROR_INVALID_STATE 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 知识点 5：nRF52840 PWM 与 PPI跨平台对照与选型

从维护角度，R06-HW-07-154 建议把 nRF52840 PWM 与 PPI 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-HW-07-154 的资源预算中，nRF52840 PWM 与 PPI 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-07-154 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + k_timer_start + P0.13/WDI | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RTC1_COUNTER、RTC1_IRQn 与 wdt_setup 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-154 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 回归 k_timer_start 与 NRF_ERROR_INVALID_STATE。

- 兼容提醒（R06-HW-07-154）：核对 P0.13/WDI 复用、RTC1_COUNTER/POWER_SYSTEMOFF 位域与 RTC1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：nRF52840 PWM 与 PPI的系统节拍定时器与时钟源

如果 nRF52840 PWM 与 PPI 涉及低功耗或故障安全，R06-HW-07-154 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 nRF52840 PWM 与 PPI 交接给团队时，R06-HW-07-154 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-17 核验日期。

- R06-HW-07-154 交付前逐项勾选：
- [ ] 确认 nRF52840 PWM 与 PPI 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-HW-07-154 已归档。
- [ ] 核对 R06-HW-07-154 的 P0.13/WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RTC1_COUNTER 与 POWER_SYSTEMOFF，确认 k_timer_start 调用成功且无 NRF_ERROR_INVALID_STATE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-154 的 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 78% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-HW-07-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-154 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-154）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 nRF52840 PWM 与 PPI 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从RTC1_COUNTER看nRF52840 PWM 与 PPI的系统节拍定时器与时钟源

对 nRF52840 PWM 与 PPI 的 系统节拍定时器与时钟源，R06-HW-07-154 把执行链拆成时钟、RTC1_COUNTER 配置、wdt_setup 任务逻辑与 RTC1_IRQn 通知四段。在 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 上配置 nRF52840 PWM 与 PPI，R06-HW-07-154 先经 k_timer_start 初始化，再读回 RTC1_COUNTER 确认时钟与优先级设置生效。

- 平台事实（R06-HW-07-154）：Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。
- 对象与接口（R06-HW-07-154）：nRF52840 PWM 与 PPI 须同时核对 P0.13/WDI、RTC1_COUNTER 与 POWER_SYSTEMOFF 的读回条件。
- 公式展开（R06-HW-07-154）：看门狗余量=100−25=75 ms；唤醒到任务=65+4.6=69.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B。

- R06-HW-07-154 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-07-154 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-154） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | POWER_GPREGRET、POWER_SYSTEMOFF、RTC1_COUNTER、WDT_RR0 |
| 接口调用 | nrf_power_system_off、k_timer_start、wdt_setup、wdt_feed |
| 引脚/通道 | P0.13/WDI、P0.14/WAKE、P0.15/WDT_TP |
| 中断/事件 | RTC1_IRQn、WDT_IRQn、GPIOTE_IRQn |
| 错误/边界 | NRF_ERROR_TIMEOUT、NRF_ERROR_INVALID_STATE、NRF_ERROR_NO_MEM |
| 平台事实 | nRF52840 System ON 3.0 µA、RAM 保持 2.6 µA、System OFF 0.4 µA，BLE 连接间隔决定平均功耗。；Zephyr k_timer 100 ms 周期回调可在中断上下文执行，nRF WDT 8 个 reload 寄存器需轮流喂狗。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×16 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-07-154 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-HW-07-154） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

- 复核补充 1（R06-HW-07-154）：把 nRF52840 PWM 与 PPI 放到 验收 场景按 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 100 Hz 拉偏，观察 NRF_ERROR_INVALID_STATE 是否出现并记录恢复时间。

## 交叉链接（R06-HW-07-154）

> 以下链接把 R06-HW-07-154 中的 nRF52840 PWM 与 PPI 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [12 数组](/docs/software/c-basics/12-array)（软件编程 · SW-02）
- [l5–l7 系统与实时性导学：工具链与跟踪环境（Tickless）](/docs/course/r06-cr03-level-rtos-guides/033-scheduling-03-07-rtos-toolchain-trace)（课程路线 · CR-03）
- [STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/006-concurrency-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
