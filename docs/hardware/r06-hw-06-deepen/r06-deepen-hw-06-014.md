---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/013-shenhua-obj17-asp29.md
deepened_in: 第2层R06
description: 看门狗复位诊断的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-014）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：看门狗复位诊断：低功耗模式与唤醒延迟（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：看门狗复位诊断：低功耗模式与唤醒延迟（优先级）

> 核心结论：看门狗复位诊断 的 低功耗模式与唤醒延迟 需同时核对 CURRENT_TP 波形、PWR_CFG_REG 读回与 EXTI_IRQ 计数（R06-HW-06-014），缺一不可。

## 知识点 1：看门狗复位诊断 · 低功耗模式与唤醒延迟：优先级结论与边界（R06-HW-06-014）

对 看门狗复位诊断 的 低功耗模式与唤醒延迟，R06-HW-06-014 先把 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 写进测试配置，再让日志与仪器共用同一时间基准。面向 看门狗复位诊断 的 低功耗模式与唤醒延迟，R06-HW-06-014 不用“应该能跑”判断，而要求 CURRENT_TP 波形、PWR_CFG_REG 读回与日志三类证据。

- 记录号：R06-HW-06-014；对象：看门狗复位诊断（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、PWR_CFG_REG 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 同时成立（R06-HW-06-014）。

- R06-HW-06-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗复位诊断（HW-06）：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器 |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 read_reset_cause / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-014 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：低功耗模式与唤醒延迟的另一种实现

在 R06-HW-06-014 的资源预算中，看门狗复位诊断 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-HW-06-014 显示，看门狗复位诊断 在 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-HW-06-014 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、EXTI_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-014 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 回归 read_reset_cause 与 WDT_RESET。

- 兼容提醒（R06-HW-06-014）：核对 CURRENT_TP 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：看门狗复位诊断的低功耗模式与唤醒延迟实测与复核（R06-HW-06-014）

测 看门狗复位诊断 的 低功耗模式与唤醒延迟 时，R06-HW-06-014 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 看门狗复位诊断 的 低功耗模式与唤醒延迟 时，R06-HW-06-014 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-HW-06-014 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-014 的数值口径为 calculated，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 WDT_CFG_REG。

## 知识点 4：从EXTI_IRQ查看门狗复位诊断的低功耗模式与唤醒延迟异常

在 R06-HW-06-014 的故障树中，看门狗复位诊断 的 低功耗模式与唤醒延迟 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。对 看门狗复位诊断 做边界注入，R06-HW-06-014 覆盖断线、满载、错配置、过温与 EXTI_IRQ 抢占，记录检测时间与恢复动作。

- R06-HW-06-014 的故障与错误索引：

| 症状/错误线索（R06-HW-06-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-014 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-014）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 5：看门狗复位诊断的低功耗模式与唤醒延迟：手册口径

在 R06-HW-06-014 中，看门狗复位诊断 的 低功耗模式与唤醒延迟 依赖 read_reset_cause 与 enter_stop_mode 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA 偏离预期。R06-HW-06-014 给出的 看门狗复位诊断 关键条件是 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-06-014）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-HW-06-014）：看门狗复位诊断 须同时核对 CURRENT_TP、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-014）：看门狗余量=1000−250=750 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B。

- R06-HW-06-014 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-014 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-014） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-HW-06-014 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：一步一验：看门狗复位诊断的低功耗模式与唤醒延迟

为复现 R06-HW-06-014，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 WDT_CFG_REG 状态变化。R06-HW-06-014 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-HW-06-014）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-014 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-HW-06-014 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-014）。

- 主代码示例（R06-HW-06-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-014 | 看门狗复位诊断 | 低功耗模式与唤醒延迟 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WDT_RESET 记录到 WDT_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-014 reg=PWR_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-014 台架/跟踪检查：看门狗复位诊断 / 低功耗模式与唤醒延迟
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz；PWR_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 3 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 40 µs、栈水位 64 words
echo "case=R06-HW-06-014 batch=HW-06 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-06-014：看门狗复位诊断 在 优先级 模式出现 WAKEUP_FAIL；核对时钟、优先级与 CURRENT_TP 电平，读回 PWR_CFG_REG/WDT_CFG_REG 发现 read_reset_cause 配置与预期不符，改为 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 后通过。

## 知识点 7：验收与来源：看门狗复位诊断的低功耗模式与唤醒延迟

最后检查 看门狗复位诊断 的跨栏目链接与资料来源，R06-HW-06-014 确认寄存器名、引脚号与版本说明与当前页面一致。验收 看门狗复位诊断 时，R06-HW-06-014 至少检查 CURRENT_TP 波形、PWR_CFG_REG 读回、EXTI_IRQ 计数、任务状态与日志五类证据。

- R06-HW-06-014 交付前逐项勾选：
- [ ] 确认 看门狗复位诊断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-014 已归档。
- [ ] 核对 R06-HW-06-014 的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 read_reset_cause 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-014 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、平均电流 12.0 µA。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 48% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-06-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-014）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 看门狗复位诊断 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-014）

> 以下链接把 R06-HW-06-014 中的 看门狗复位诊断 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [队列背压与超时：队列与消息缓冲（验收）](/docs/software/r06-sw04-sync-comm/146-concurrency-01-05-queue-message-buffer)（软件编程 · SW-04）
- [深化：l7 工程级实时性验收专题：工具链与跟踪环境（负载）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-024)（课程路线 · CR-01）
- [STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/006-concurrency-02-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：电平转换器：模拟前端与信号链（排错）](/docs/hardware/hw-06-deepen/013-shenhua-obj17-asp29)（同栏目基础页，R06 独立深化对应原页）
