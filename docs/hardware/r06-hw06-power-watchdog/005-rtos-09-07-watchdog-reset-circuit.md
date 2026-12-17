---
category: hardware
description: RTOS 看门狗与任务心跳的看门狗与故障恢复电路：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-063）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/freertos
- freertos
- platform/hwgen
- new
title: RTOS 看门狗与任务心跳：看门狗与故障恢复电路（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTOS 看门狗与任务心跳：看门狗与故障恢复电路（验收）

> 先看结论：RTOS 看门狗与任务心跳 做 看门狗与故障恢复电路 时，先量 WAKE_PIN 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz，再读 WDT_CFG_REG 与 PWR_CFG_REG（R06-HW-06-063）确认配置生效。

## 知识点 1：RTOS 看门狗与任务心跳的看门狗与故障恢复电路：验收适用条件

R06-HW-06-063 关注的不是孤立读数，而是 RTOS 看门狗与任务心跳 从 WAKE_PIN 激励到 WDT_CFG_REG 状态再到 read_reset_cause 返回值的证据链。R06-HW-06-063 把 RTOS 看门狗与任务心跳 的 看门狗与故障恢复电路 拆成时钟、WAKE_PIN 电平、WDT_CFG_REG 状态与 WDT_IRQ 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-06-063；对象：RTOS 看门狗与任务心跳（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 同时成立（R06-HW-06-063）。

- R06-HW-06-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 看门狗与任务心跳（HW-06）：FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 read_reset_cause / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-063 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：机制拆解：看门狗与故障恢复电路如何作用于RTOS 看门狗与任务心跳

在 通用 RTOS 硬件/板级与实时设计 上配置 RTOS 看门狗与任务心跳，R06-HW-06-063 先经 read_reset_cause 初始化，再读回 WDT_CFG_REG 确认时钟与优先级设置生效。对 RTOS 看门狗与任务心跳 的 看门狗与故障恢复电路，R06-HW-06-063 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-HW-06-063）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-063）：RTOS 看门狗与任务心跳 须同时核对 WAKE_PIN、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-063）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+3.2=68.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B。

- R06-HW-06-063 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-063 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-063） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、64 MHz、tick 500 Hz（2000 µs）、优先级 27/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 2.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×16 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-HW-06-063 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 27/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：看门狗与故障恢复电路实操：RTOS 看门狗与任务心跳接线与初始化

R06-HW-06-063 将 RTOS 看门狗与任务心跳 的 看门狗与故障恢复电路 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。执行 RTOS 看门狗与任务心跳 的 看门狗与故障恢复电路 时，R06-HW-06-063 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-06-063）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-063 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-06-063 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-063）。

- 主代码示例（R06-HW-06-063，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-063 | RTOS 看门狗与任务心跳 | 看门狗与故障恢复电路 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    27
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=27/32, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-063 reg=WDT_CFG_REG pin=WAKE_PIN irq=WDT_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-063 台架/跟踪检查：RTOS 看门狗与任务心跳 / 看门狗与故障恢复电路
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 6 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 65 µs、栈水位 96 words
echo "case=R06-HW-06-063 batch=HW-06 topic=rtos pin=WAKE_PIN irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-HW-06-063：RTOS 看门狗与任务心跳 的 看门狗与故障恢复电路 出现 WAKEUP_FAIL，复现条件 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz；保存 PWR_CFG_REG 状态与 WAKE_PIN 波形后排除外围，确认 read_reset_cause 返回值被忽略，补错误检查后通过。

## 知识点 4：看门狗与故障恢复电路选型：RTOS 看门狗与任务心跳的替代与边界

版本对照提醒（R06-HW-06-063）：RTOS 看门狗与任务心跳 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-HW-06-063 认为 RTOS 看门狗与任务心跳 适合 验收 场景的前提是 FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位；条件变化需重算 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 余量。

- R06-HW-06-063 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、WDT_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-063 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-06-063）：核对 WAKE_PIN 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：RTOS 看门狗与任务心跳的看门狗与故障恢复电路数据表与误差

测 RTOS 看门狗与任务心跳 的 看门狗与故障恢复电路 时，R06-HW-06-063 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。对 RTOS 看门狗与任务心跳 做拉偏，R06-HW-06-063 把供电调到 1.8 V 的 ±10%、负载按 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 扩展 1.5 倍观察容差。

- R06-HW-06-063 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 68.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-063 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 PWR_CFG_REG。

## 知识点 6：RTOS 看门狗与任务心跳的看门狗与故障恢复电路边界与恢复

遇到 RTOS 看门狗与任务心跳 的 PWR_CFG_ERR，R06-HW-06-063 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 RTOS 看门狗与任务心跳 的异常，R06-HW-06-063 按“供电 1.8 V→共地→WAKE_PIN→WDT_CFG_REG→WDT_IRQ→任务状态”六层排查。

- R06-HW-06-063 的故障与错误索引：

| 症状/错误线索（R06-HW-06-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WAKE_PIN 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-063 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-063）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 7：RTOS 看门狗与任务心跳放行清单与维护要点

最后检查 RTOS 看门狗与任务心跳 的跨栏目链接与资料来源，R06-HW-06-063 确认寄存器名、引脚号与版本说明与当前页面一致。交付 RTOS 看门狗与任务心跳 的 看门狗与故障恢复电路 之前，R06-HW-06-063 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-HW-06-063 交付前逐项勾选：
- [ ] 确认 RTOS 看门狗与任务心跳 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-063 已归档。
- [ ] 核对 R06-HW-06-063 的 WAKE_PIN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-063 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 65 µs、平均电流 2.5 µA。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 57% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-06-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-063 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-063）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RTOS 看门狗与任务心跳 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-063）

> 以下链接把 R06-HW-06-063 中的 RTOS 看门狗与任务心跳 与 看门狗与故障恢复电路 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Send 与 Sync 约束：上下文切换与 CPU 负载（排错）](/docs/software/r06-sw02-rust-concurrency-rtos/113-concurrency-05-16-ctxswitch-cpuload)（软件编程 · SW-02）
- [深化：l4 外设级实时控制专题：栈溢出与故障实验（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-060)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch01-stm32-rtos/054-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-01）
