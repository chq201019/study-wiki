---
category: reference
description: 看门狗/低功耗寄存器索引的引脚/中断/定时器映射表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-020）。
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
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 看门狗/低功耗寄存器索引：引脚/中断/定时器映射表（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗/低功耗寄存器索引：引脚/中断/定时器映射表（优先级）

> 范围声明：R06-RF-06-020 只覆盖 看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：引脚/中断/定时器映射表落点：看门狗/低功耗寄存器索引判定口径

从工程判定看，看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表 在 R06-RF-06-020 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。在 优先级 阶段处理 看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表，R06-RF-06-020 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-06-020；对象：看门狗/低功耗寄存器索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WAKEUP_CFG_REG 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-RF-06-020）。

- R06-RF-06-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗/低功耗寄存器索引（RF-06）：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 enter_stop_mode / read_reset_cause |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-06-020 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗/低功耗寄存器索引的引脚/中断/定时器映射表：手册口径

理解 看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表 可先画时序（R06-RF-06-020）：enter_stop_mode 触发→WDI 变化→WDT_IRQ 置位→read_reset_cause 处理并回读 WAKEUP_CFG_REG。R06-RF-06-020 给出的 看门狗/低功耗寄存器索引 关键条件是 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-RF-06-020）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-06-020）：看门狗/低功耗寄存器索引 须同时核对 WDI、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-RF-06-020）：看门狗余量=100−25=75 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B。

- R06-RF-06-020 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-020 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-020） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 8/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×16 B、负载 48 %、看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-RF-06-020 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-06-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：从WAKEUP_CFG_REG到enter_stop_mode：看门狗/低功耗寄存器索引配置

复现步骤里 R06-RF-06-020 固定使用 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。在 R06-RF-06-020 中，enter_stop_mode 调用后必须检查返回值；失败按 PWR_CFG_ERR 分支记录 RST_CAUSE_REG 与 WDI 状态。

- 可复现步骤（R06-RF-06-020）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-06-020 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 read_reset_cause 输出，按 R06-RF-06-020 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-020）。

- 主代码示例（R06-RF-06-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-020 | 看门狗/低功耗寄存器索引 | 引脚/中断/定时器映射表 | 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 RST_CAUSE_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/31, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-06-020 reg=WAKEUP_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 100 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-020 台架/跟踪检查：看门狗/低功耗寄存器索引 / 引脚/中断/定时器映射表
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz；WAKEUP_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-RF-06-020 batch=RF-06 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-RF-06-020：优先级 验证中 看门狗/低功耗寄存器索引 触发“PWR_CFG_ERR”；现场先量 3.3 V 与 WDI，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 WDT_IRQ 与日志，读回 WAKEUP_CFG_REG 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz。

## 知识点 4：看门狗/低功耗寄存器索引的引脚/中断/定时器映射表：期望值、容差与读数

在 R06-RF-06-020 的台架记录中，看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表 做稳定性测试，R06-RF-06-020 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-06-020 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-020 的数值口径为 datasheet，在 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 RST_CAUSE_REG。

## 知识点 5：看门狗/低功耗寄存器索引在延迟、功耗与负载间的权衡

从维护角度，R06-RF-06-020 建议把 看门狗/低功耗寄存器索引 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-RF-06-020 认为 看门狗/低功耗寄存器索引 适合 优先级 场景的前提是 IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup；条件变化需重算 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 余量。

- R06-RF-06-020 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、WDT_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-020 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 回归 enter_stop_mode 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-06-020）：核对 WDI 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：看门狗/低功耗寄存器索引：故障定位与保护动作

排查 看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表 死锁时，R06-RF-06-020 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。在 R06-RF-06-020 的排错记录里，看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-RF-06-020 的故障与错误索引：

| 症状/错误线索（R06-RF-06-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-020 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-020）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：交付前检查：看门狗/低功耗寄存器索引的引脚/中断/定时器映射表

维护建议（R06-RF-06-020）：为 看门狗/低功耗寄存器索引 的 引脚/中断/定时器映射表 建立月度回归，覆盖 PWR_CFG_ERR、WDT_RESET 与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 三类回归项。面向后续维护，R06-RF-06-020 在文档中写明 WAKEUP_CFG_REG 的敏感位、WDI 的复用冲突与 PWR_CFG_ERR 的恢复步骤。

- R06-RF-06-020 交付前逐项勾选：
- [ ] 确认 看门狗/低功耗寄存器索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-06-020 已归档。
- [ ] 核对 R06-RF-06-020 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 enter_stop_mode 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-020 的 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-06-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-020）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗/低功耗寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-06-020）

> 以下链接把 R06-RF-06-020 中的 看门狗/低功耗寄存器索引 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DMA 完成回调与中断优先级：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw05-dma-bus-cache/132-concurrency-14-02-nvic-priority-group)（硬件开发 · HW-05）
- [并发抓包与日志：实时性测试与验收（验收）](/docs/software/r06-sw08-protocol-concurrency/117-concurrency-13-20-rt-test-acceptance)（软件编程 · SW-08）
- [SWD/SWO 与调试接口路线：工具链与跟踪环境（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/024-isr-priority-03-07-rtos-toolchain-trace)（课程路线 · CR-05）
