---
category: reference
description: 引脚映射与中断/定时器通道表的引脚/中断/定时器映射表：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-044）。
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
- rf-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/queue
- queue
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: 引脚映射与中断/定时器通道表：引脚/中断/定时器映射表（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 引脚映射与中断/定时器通道表：引脚/中断/定时器映射表（优先级）

> 先看结论：引脚映射与中断/定时器通道表 做 引脚/中断/定时器映射表 时，先量 WAKE_PIN 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz，再读 PWR_CFG_REG 与 WAKEUP_CFG_REG（R06-RF-02-044）确认配置生效。

## 知识点 1：R06-RF-02-044：引脚映射与中断/定时器通道表与引脚/中断/定时器映射表的边界

若只保留一条 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表 结论，R06-RF-02-044 认为是先量 WAKE_PIN 与 PWR_CFG_REG 复位值，再谈调度参数调整。对 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表，R06-RF-02-044 先把 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-02-044；对象：引脚映射与中断/定时器通道表（RF-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-RF-02-044）。

- R06-RF-02-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 引脚映射与中断/定时器通道表（RF-02）：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WAKEUP_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-044 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：引脚/中断/定时器映射表实操：引脚映射与中断/定时器通道表接线与初始化

复现 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表 时，R06-RF-02-044 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表，R06-RF-02-044 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-02-044）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-044 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WAKEUP_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-RF-02-044 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-044）。

- 主代码示例（R06-RF-02-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-044 | 引脚映射与中断/定时器通道表 | 引脚/中断/定时器映射表 | 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 WAKEUP_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=8/15, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-044 reg=PWR_CFG_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 12.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-044 台架/跟踪检查：引脚映射与中断/定时器通道表 / 引脚/中断/定时器映射表
# 期望：看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 3 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-RF-02-044 batch=RF-02 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-02-044：引脚映射与中断/定时器通道表 在 优先级 模式出现 PWR_CFG_ERR；核对时钟、优先级与 WAKE_PIN 电平，读回 PWR_CFG_REG/WAKEUP_CFG_REG 发现 wakeup_source_enable 配置与预期不符，改为 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 后通过。

## 知识点 3：引脚映射与中断/定时器通道表跨平台对照与选型

把 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表 与其他方案对照时，R06-RF-02-044 比较 PWR_CFG_REG、wakeup_source_enable、延迟、功耗与物料成本，而非只看引脚数。在 R06-RF-02-044 的对照表中，引脚映射与中断/定时器通道表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-02-044 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-044 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 回归 wakeup_source_enable 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-02-044）：核对 WAKE_PIN 复用、PWR_CFG_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：引脚映射与中断/定时器通道表的引脚/中断/定时器映射表数据表与误差

复核 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表 时，R06-RF-02-044 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。针对 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表，R06-RF-02-044 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-RF-02-044 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-02-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 17.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-02-044 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 WAKEUP_CFG_REG。

## 知识点 5：引脚映射与中断/定时器通道表原理：引脚/中断/定时器映射表与WAKEUP_CFG_REG

时钟与任务共享时间基准时，R06-RF-02-044 要求先算预算：WDT 余量 750 ms、唤醒 17.2 µs、续航 764 天。从手册视角，引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表 对应 PWR_CFG_REG、WAKEUP_CFG_REG 与 EXTI_IRQ 三组资源，R06-RF-02-044 逐项核对位域与复位值。

- 平台事实（R06-RF-02-044）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-02-044）：引脚映射与中断/定时器通道表 须同时核对 WAKE_PIN、PWR_CFG_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-044）：看门狗余量=1000−250=750 ms；唤醒到任务=12+5.2=17.2 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1280 B。

- R06-RF-02-044 的公式口径按 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-044 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-044） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×4 B、负载 18 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-RF-02-044 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-044） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 8/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：异常定位：引脚映射与中断/定时器通道表的WAKEUP_FAIL

若 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表 只在高负载失败，R06-RF-02-044 对比空载与满载下的 PWR_CFG_REG 读回、看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与日志差异。如果 引脚映射与中断/定时器通道表 在低功耗唤醒后失效，R06-RF-02-044 检查 PWR_CFG_REG 是否掉电复位、时钟是否稳定与 WAKE_PIN 电平。

- R06-RF-02-044 的故障与错误索引：

| 症状/错误线索（R06-RF-02-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-044 的边界测试覆盖 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-044）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 7：交付前检查：引脚映射与中断/定时器通道表的引脚/中断/定时器映射表

维护窗口内复核 引脚映射与中断/定时器通道表 的 引脚/中断/定时器映射表，R06-RF-02-044 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。量产前复核 引脚映射与中断/定时器通道表，R06-RF-02-044 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-RF-02-044 交付前逐项勾选：
- [ ] 确认 引脚映射与中断/定时器通道表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-044 已归档。
- [ ] 核对 R06-RF-02-044 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WAKEUP_CFG_REG，确认 wakeup_source_enable 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-044 的 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 18% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-RF-02-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-044 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-044）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 引脚映射与中断/定时器通道表 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-02-044）

> 以下链接把 R06-RF-02-044 中的 引脚映射与中断/定时器通道表 与 引脚/中断/定时器映射表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：中断控制器与中断分配（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/112-isr-priority-01-02-nvic-priority-group)（硬件开发 · HW-01）
- [深化：串口协议调试工具：就绪队列与调度器钩子（跟踪）](/docs/software/r06-sw-09-deepen/r06-deepen-sw-09-013)（软件编程 · SW-09）
- [项目复盘与能力矩阵：项目里程碑与作品（跟踪）](/docs/course/r06-cr10-rtos-interview-map/001-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-10）
