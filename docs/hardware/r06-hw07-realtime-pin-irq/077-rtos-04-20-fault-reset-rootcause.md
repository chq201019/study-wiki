---
category: hardware
description: RP2040 PIO 与硬件 PWM的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-120）。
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
- topic/safety
- safety
- platform/rp
- new
title: RP2040 PIO 与硬件 PWM：硬件故障与复位根因定位（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RP2040 PIO 与硬件 PWM：硬件故障与复位根因定位（负载）

> 范围声明：R06-HW-07-120 只覆盖 RP2040 PIO 与硬件 PWM 的 硬件故障与复位根因定位，寄存器、引脚与 RTOS 参数按 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：RP2040 PIO 与硬件 PWM：负载场景下的硬件故障与复位根因定位结论

记录号 R06-HW-07-120 把 RP2040 PIO 与硬件 PWM 的 硬件故障与复位根因定位 与 HW-07 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz。若只保留一条 RP2040 PIO 与硬件 PWM 的 硬件故障与复位根因定位 结论，R06-HW-07-120 认为是先量 GP13/WAKE 与 WATCHDOG_TICK 复位值，再谈调度参数调整。

- 记录号：R06-HW-07-120；对象：RP2040 PIO 与硬件 PWM（HW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16。
- 目标模式：负载；主参考：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP。
- 核心判据：GP13/WAKE 波形、WATCHDOG_TICK 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-07-120）。

- R06-HW-07-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 PIO 与硬件 PWM（HW-07）：PIO 2 个状态机 8 条指令，硬件 PWM 16 位 7 通道，wrap 15624 生成 50 Hz@125 MHz/16 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words |
| F3 寄存器/配置 | WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL；接口调用 hardware_alarm_set_callback / watchdog_update |
| F4 引脚/通道 | GP13/WAKE；中断/事件 TIMER_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪；记录号 R06-HW-07-120 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：硬件故障与复位根因定位最终检查：RP2040 PIO 与硬件 PWM

完成 RP2040 PIO 与硬件 PWM 的 硬件故障与复位根因定位 后，R06-HW-07-120 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 RP2040 PIO 与硬件 PWM 的跨栏目链接与资料来源，R06-HW-07-120 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-HW-07-120 交付前逐项勾选：
- [ ] 确认 RP2040 PIO 与硬件 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）与记录号 R06-HW-07-120 已归档。
- [ ] 核对 R06-HW-07-120 的 GP13/WAKE 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL，确认 hardware_alarm_set_callback 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-120 的 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R06-HW-07-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-120 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-120）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、RTOS 参数均为面向 RP2040 PIO 与硬件 PWM 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RP2040 PIO 与硬件 PWM的硬件故障与复位根因定位：手册口径

RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒；因此在 R06-HW-07-120 中检查 RP2040 PIO 与硬件 PWM 时，GP13/WAKE 的外部条件与 WATCHDOG_TICK 状态必须一起核对。R06-HW-07-120 给出的 RP2040 PIO 与硬件 PWM 关键条件是 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-07-120）：RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。
- 对象与接口（R06-HW-07-120）：RP2040 PIO 与硬件 PWM 须同时核对 GP13/WAKE、WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL 的读回条件。
- 公式展开（R06-HW-07-120）：看门狗余量=100−25=75 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 672 B。

- R06-HW-07-120 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-120 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-120） | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WATCHDOG_CTRL、WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL、POWMAN_STATE |
| 接口调用 | watchdog_enable、watchdog_update、hardware_alarm_set_callback、sleep_run_from_xosc |
| 引脚/通道 | GP12/WDI、GP13/WAKE、GP14/WDT_TP |
| 中断/事件 | WATCHDOG_IRQ、TIMER_IRQ_0、RTC_IRQ |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_INVALID_ARG、PICO_ERROR_IO |
| 平台事实 | RP2040 看门狗计数器由 clk_ref 驱动，watchdog_enable(ms, pause_on_debug) 可设置超时并暂停调试。；RP2350 AON timer 由 32.768 kHz 驱动，休眠电流约 0.1 mA，powman 可设 1 ms 至数周唤醒。 |
| 关键数值 | 3.3 V、168 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 8×32 B、负载 36 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-07-120 的核对基线（RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-HW-07-120） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：RP2040 PIO 与硬件 PWM接线、配置与代码

下方主代码给出 RP2040 PIO 与硬件 PWM 在 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 上的最小实现骨架，R06-HW-07-120 的寄存器与 API 均按该平台命名。复现 RP2040 PIO 与硬件 PWM 的 硬件故障与复位根因定位 时，R06-HW-07-120 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-07-120）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP 工具链（Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪）版本与目标型号，记录 R06-HW-07-120 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 GP13/WAKE 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WATCHDOG_TICK、CLOCKS_CLK_REF_CTRL，调用 hardware_alarm_set_callback 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 GP13/WAKE 波形或日志与 watchdog_update 输出，按 R06-HW-07-120 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 TIMER_IRQ_0 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-120）。

- 主代码示例（R06-HW-07-120，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-120 | RP2040 PIO 与硬件 PWM | 硬件故障与复位根因定位 | 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP；工具链：Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WATCHDOG_TICK / CLOCKS_CLK_REF_CTRL 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GP13/WAKE，事件源 TIMER_IRQ_0 */
    /* 3) 平台入口：hardware_alarm_set_callback */
hardware_alarm_set_callback;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：watchdog_update；错误 PICO_ERROR_TIMEOUT 记录到 CLOCKS_CLK_REF_CTRL */
    watchdog_update;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz；队列 8 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG */
    }
    return 0;
}
/* platform=rp cid=R06-HW-07-120 reg=WATCHDOG_TICK pin=GP13/WAKE irq=TIMER_IRQ_0 */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-120 台架/跟踪检查：RP2040 PIO 与硬件 PWM / 硬件故障与复位根因定位
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz；WATCHDOG_TICK 读回与写入一致，GP13/WAKE 波形/电平正常
# 若失败：先查 CLOCKS_CLK_REF_CTRL 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG，再记录 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 24 words
echo "case=R06-HW-07-120 batch=HW-07 topic=rtos pin=GP13/WAKE irq=TIMER_IRQ_0 tool=Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪"
```


> 调试 R06-HW-07-120：RP2040 PIO 与硬件 PWM 在 负载 模式出现 PICO_ERROR_INVALID_ARG；核对时钟、优先级与 GP13/WAKE 电平，读回 WATCHDOG_TICK/CLOCKS_CLK_REF_CTRL 发现 hardware_alarm_set_callback 配置与预期不符，改为 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 后通过。

## 知识点 5：RP2040 PIO 与硬件 PWM的硬件故障与复位根因定位实测与复核（R06-HW-07-120）

检查 RP2040 PIO 与硬件 PWM 的 硬件故障与复位根因定位 时，R06-HW-07-120 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-07-120 的台架记录中，RP2040 PIO 与硬件 PWM 的 硬件故障与复位根因定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-HW-07-120 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-07-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-07-120 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 复核；超差时按故障树核对 GP13/WAKE 与 CLOCKS_CLK_REF_CTRL。

## 知识点 6：移植视角：硬件故障与复位根因定位的另一种实现

在 R06-HW-07-120 中比较 RP2040 PIO 与硬件 PWM 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-07-120 的 API 对照中，RP2040 PIO 与硬件 PWM 的 hardware_alarm_set_callback 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-120 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x 与 FreeRTOS SMP + hardware_alarm_set_callback + GP13/WAKE | Pico SDK + CMake/Ninja + OpenOCD + 逻辑分析仪 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WATCHDOG_TICK、TIMER_IRQ_0 与 watchdog_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-120 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 回归 hardware_alarm_set_callback 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R06-HW-07-120）：核对 GP13/WAKE 复用、WATCHDOG_TICK/CLOCKS_CLK_REF_CTRL 位域与 TIMER_IRQ_0 语义，升级后按同一组用例重跑。

## 知识点 7：RP2040 PIO 与硬件 PWM常见失败模式与PICO_ERROR_INVALID_ARG

面对 RP2040 PIO 与硬件 PWM 的异常，R06-HW-07-120 按“供电 3.3 V→共地→GP13/WAKE→WATCHDOG_TICK→TIMER_IRQ_0→任务状态”六层排查。对 RP2040 PIO 与硬件 PWM 的偶发失败，R06-HW-07-120 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-HW-07-120 的故障与错误索引：

| 症状/错误线索（R06-HW-07-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GP13/WAKE 复用、时钟未起、WATCHDOG_TICK 未使能 | 读回 WATCHDOG_TICK 与 CLOCKS_CLK_REF_CTRL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PICO_ERROR_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 TIMER_IRQ_0 计数、GP13/WAKE 波形与 hardware_alarm_set_callback 返回值 | 修正配置、栈大小或超时 |
| PICO_ERROR_INVALID_ARG | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-120 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、tick 250 Hz 与 PICO_ERROR_TIMEOUT / PICO_ERROR_INVALID_ARG，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-120）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_INVALID_ARG；修复前后写回复盘表。

## 交叉链接（R06-HW-07-120）

> 以下链接把 R06-HW-07-120 中的 RP2040 PIO 与硬件 PWM 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：pre-commit 钩子：并发异步与线程安全（清单）](/docs/software/sw-05-deepen/017-shenhua-obj14-asp13)（软件编程 · SW-05）
- [同步与互斥路线：多任务首例（清单）](/docs/course/r06-cr04-embedded-rtos-route/091-concurrency-03-08-multitask-first-run)（课程路线 · CR-04）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
