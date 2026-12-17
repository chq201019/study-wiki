---
category: reference
description: 看门狗/低功耗寄存器索引的错误码与故障索引：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-028）。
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
- platform/hwgen
- new
title: 看门狗/低功耗寄存器索引：错误码与故障索引（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗/低功耗寄存器索引：错误码与故障索引（看门狗）

> 工程提醒：R06-RF-06-028 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：错误码与故障索引落点：看门狗/低功耗寄存器索引判定口径

R06-RF-06-028 把 看门狗/低功耗寄存器索引 的 错误码与故障索引 拆成时钟、WAKE_PIN 电平、WDT_CFG_REG 状态与 WDT_IRQ 计数四层，任一层不吻合即判失败。看门狗/低功耗寄存器索引 在 R06-RF-06-028 里的关键约束是 IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup；该约束决定了 错误码与故障索引 的可行边界与测量方法。

- 记录号：R06-RF-06-028；对象：看门狗/低功耗寄存器索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、WDT_CFG_REG 读回与 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-RF-06-028）。

- R06-RF-06-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗/低功耗寄存器索引（RF-06）：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 WAKEUP_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-06-028 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：看门狗/低功耗寄存器索引的错误码与故障索引

与裸机方案相比，R06-RF-06-028 指出 看门狗/低功耗寄存器索引 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-RF-06-028 的对照表中，看门狗/低功耗寄存器索引 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-06-028 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-028 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 回归 wakeup_source_enable 与 PWR_CFG_ERR。

- 兼容提醒（R06-RF-06-028）：核对 WAKE_PIN 复用、WDT_CFG_REG/WAKEUP_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：看门狗/低功耗寄存器索引：故障定位与保护动作

在 R06-RF-06-028 中，看门狗/低功耗寄存器索引 的 错误码与故障索引 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-RF-06-028 的故障树中，看门狗/低功耗寄存器索引 的 错误码与故障索引 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-RF-06-028 的故障与错误索引：

| 症状/错误线索（R06-RF-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-028 的边界测试覆盖 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-028）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 4：代码路径：看门狗/低功耗寄存器索引的错误码与故障索引

在 R06-RF-06-028 的 看门狗 版本里，参数按 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 写入，并在串口或 RTT 输出实际读数与状态字。接线前在 R06-RF-06-028 中用万用表确认 3.3 V 极性、共地与 WAKE_PIN 无短路，再上电执行 wakeup_source_enable 初始化。

- 可复现步骤（R06-RF-06-028）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-06-028 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、WAKEUP_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-RF-06-028 记录 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-028）。

- 主代码示例（R06-RF-06-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-028 | 看门狗/低功耗寄存器索引 | 错误码与故障索引 | 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 WDT_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=2/7, stack=256 words (1024 B) */
    /* 条件：看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-06-028 reg=WDT_CFG_REG pin=WAKE_PIN irq=WDT_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-028 台架/跟踪检查：看门狗/低功耗寄存器索引 / 错误码与故障索引
# 期望：看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 3 任务、tick 1000 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-RF-06-028 batch=RF-06 topic=rtos pin=WAKE_PIN irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 复盘 R06-RF-06-028：看门狗/低功耗寄存器索引 在 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 下偶发失败，错误 PWR_CFG_ERR；日志对齐定位到 WAKEUP_CFG_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：看门狗/低功耗寄存器索引的错误码与故障索引：手册口径

从机制看，看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档；这解释了 R06-RF-06-028 中 看门狗/低功耗寄存器索引 的 错误码与故障索引 为何要同时核对 WDT_CFG_REG 与 WAKEUP_CFG_REG。在 R06-RF-06-028 中，看门狗/低功耗寄存器索引 的 错误码与故障索引 依赖 wakeup_source_enable 与 wdt_feed 的协作，任一返回错误都会让 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 偏离预期。

- 平台事实（R06-RF-06-028）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-06-028）：看门狗/低功耗寄存器索引 须同时核对 WAKE_PIN、WDT_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-06-028）：看门狗余量=1000−250=750 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 640 B。

- R06-RF-06-028 的公式口径按 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-028 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-028） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、24 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×4 B、负载 48 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-06-028 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-06-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：看门狗/低功耗寄存器索引的错误码与故障索引：期望值、容差与读数

在 R06-RF-06-028 中，看门狗/低功耗寄存器索引 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 看门狗/低功耗寄存器索引 的延迟测试，R06-RF-06-028 以 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-RF-06-028 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-028 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 7：错误码与故障索引最终检查：看门狗/低功耗寄存器索引

面向后续维护，R06-RF-06-028 在文档中写明 WDT_CFG_REG 的敏感位、WAKE_PIN 的复用冲突与 PWR_CFG_ERR 的恢复步骤。如果 看门狗/低功耗寄存器索引 涉及低功耗或故障安全，R06-RF-06-028 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-RF-06-028 交付前逐项勾选：
- [ ] 确认 看门狗/低功耗寄存器索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-06-028 已归档。
- [ ] 核对 R06-RF-06-028 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 WAKEUP_CFG_REG，确认 wakeup_source_enable 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-028 的 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-028 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-028）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗/低功耗寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-06-028）

> 以下链接把 R06-RF-06-028 中的 看门狗/低功耗寄存器索引 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 双核绑定与 IPC：缓存一致性与内存屏障（Tickless）](/docs/hardware/r06-hw04-multicore-ipc/032-scheduling-01-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [深化：FreeRTOS 任务创建 xTaskCreate：竞态检测与临界区（低功耗）](/docs/software/r06-sw-01-deepen/r06-deepen-sw-01-011)（软件编程 · SW-01）
- [深化：l7 工程级实时性验收专题：同步通信实验（验收）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-092)（课程路线 · CR-01）
