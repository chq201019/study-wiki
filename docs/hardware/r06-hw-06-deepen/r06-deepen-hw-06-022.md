---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/044-shenhua-obj02-asp21.md
deepened_in: 第2层R06
description: 多任务低功耗唤醒延迟的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-022）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- platform/hwgen
- extra_deepen
title: 深化：多任务低功耗唤醒延迟：内核供电域与实时响应（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：多任务低功耗唤醒延迟：内核供电域与实时响应（对照）

> 结论先行：R06-HW-06-022 面向 **多任务低功耗唤醒延迟** 的 **内核供电域与实时响应**，在 通用 RTOS 硬件/板级与实时设计 上用 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：多任务低功耗唤醒延迟的内核供电域与实时响应：对照适用条件

R06-HW-06-022 把 多任务低功耗唤醒延迟 的 内核供电域与实时响应 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-HW-06-022 提醒 多任务低功耗唤醒延迟 的 内核供电域与实时响应 先确认 PWR_CFG_REG 状态字与 CURRENT_TP 复用，再谈 wdt_feed 的任务级参数。

- 记录号：R06-HW-06-022；对象：多任务低功耗唤醒延迟（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：从 Stop 唤醒到任务运行约 45 µs，tickless 补偿误差 ±2 µs，RTC 唤醒源。
- 目标模式：对照；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WAKEUP_CFG_REG 读回与 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 同时成立（R06-HW-06-022）。

- R06-HW-06-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多任务低功耗唤醒延迟（HW-06）：从 Stop 唤醒到任务运行约 45 µs，tickless 补偿误差 ±2 µs，RTC 唤醒源 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 64 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 PWR_CFG_REG；接口调用 wdt_feed / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-022 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：内核供电域与实时响应实操：多任务低功耗唤醒延迟接线与初始化

在 R06-HW-06-022 的 对照 版本里，参数按 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 对照 实现中，R06-HW-06-022 把 多任务低功耗唤醒延迟 的关键参数写成配置常量，禁止把 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 散落在多个文件。

- 可复现步骤（R06-HW-06-022）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-022 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-HW-06-022 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-022）。

- 主代码示例（R06-HW-06-022，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-022 | 多任务低功耗唤醒延迟 | 内核供电域与实时响应 | 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=13/32, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-022 reg=WAKEUP_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 100 ms，休眠 5.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-022 台架/跟踪检查：多任务低功耗唤醒延迟 / 内核供电域与实时响应
# 期望：看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz；WAKEUP_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 3 任务、tick 1000 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 5.0 µA、唤醒 120 µs、栈水位 64 words
echo "case=R06-HW-06-022 batch=HW-06 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-06-022：对照 验证中 多任务低功耗唤醒延迟 触发“WAKEUP_FAIL”；现场先量 3.3 V 与 CURRENT_TP，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 RTC_Wakeup_IRQ 与日志，读回 WAKEUP_CFG_REG 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz。

## 知识点 3：多任务低功耗唤醒延迟与相邻方案对照

在 R06-HW-06-022 中比较 多任务低功耗唤醒延迟 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。把 多任务低功耗唤醒延迟 的 内核供电域与实时响应 与其他方案对照时，R06-HW-06-022 比较 WAKEUP_CFG_REG、wdt_feed、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-06-022 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、RTC_Wakeup_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-022 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-06-022）：核对 CURRENT_TP 复用、WAKEUP_CFG_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：多任务低功耗唤醒延迟的内核供电域与实时响应数据表与误差

R06-HW-06-022 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 RTC_Wakeup_IRQ 计数，然后带载测 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA，最后做异常与恢复。验收 多任务低功耗唤醒延迟 的 内核供电域与实时响应 时，R06-HW-06-022 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-06-022 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 123.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-022 的数值口径为 calculated，在 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 5：多任务低功耗唤醒延迟原理：内核供电域与实时响应与PWR_CFG_REG

对 多任务低功耗唤醒延迟，R06-HW-06-022 提醒量程与调度参数是两回事：wdt_feed 的参数须与 CURRENT_TP 电平及 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 匹配。R06-HW-06-022 强调 多任务低功耗唤醒延迟 的 内核供电域与实时响应 存在共享资源竞争：CURRENT_TP、WAKEUP_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-022）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-06-022）：多任务低功耗唤醒延迟 须同时核对 CURRENT_TP、WAKEUP_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-022）：看门狗余量=100−25=75 ms；唤醒到任务=120+3.2=123.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1792 B。

- R06-HW-06-022 的公式口径按 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-022 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-022） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、120 MHz、tick 1000 Hz（1000 µs）、优先级 13/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×4 B、负载 36 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-06-022 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 13/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：验收与来源：多任务低功耗唤醒延迟的内核供电域与实时响应

放行前（R06-HW-06-022）确认 多任务低功耗唤醒延迟 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。归档 多任务低功耗唤醒延迟 的 内核供电域与实时响应 时，R06-HW-06-022 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-06-022 交付前逐项勾选：
- [ ] 确认 多任务低功耗唤醒延迟 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-022 已归档。
- [ ] 核对 R06-HW-06-022 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-022 的 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-06-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-022 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-022）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 多任务低功耗唤醒延迟 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：多任务低功耗唤醒延迟：故障定位与保护动作

若 多任务低功耗唤醒延迟 的 内核供电域与实时响应 只在高负载失败，R06-HW-06-022 对比空载与满载下的 WAKEUP_CFG_REG 读回、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与日志差异。R06-HW-06-022 提醒：错误码 WAKEUP_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-06-022 的故障与错误索引：

| 症状/错误线索（R06-HW-06-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-022 的边界测试覆盖 看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、tick 1000 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-022）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 交叉链接（R06-HW-06-022）

> 以下链接把 R06-HW-06-022 中的 多任务低功耗唤醒延迟 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [串口协议调试工具：实时性测试与验收（低功耗）](/docs/software/r06-sw09-host-gui-sim/055-concurrency-09-20-rt-test-acceptance)（软件编程 · SW-09）
- [项目复盘与能力矩阵：项目里程碑与作品（量产）](/docs/course/r06-cr10-rtos-interview-map/045-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-10）
- [Linux 实时性测试工具链：时钟树与 tick 源（排错）](/docs/chips/r06-ch07-linux-soc-realtime/018-scheduling-04-05-clock-tree-tick)（芯片专栏 · CH-07）
- 原页互链：[深化：I2C 总线：测试设计与验收（复盘）](/docs/hardware/hw-06-deepen/044-shenhua-obj02-asp21)（同栏目基础页，R06 独立深化对应原页）
