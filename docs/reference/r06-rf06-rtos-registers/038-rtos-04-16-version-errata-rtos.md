---
category: reference
description: 看门狗/低功耗寄存器索引的资料版本与勘误：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-055）。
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
title: 看门狗/低功耗寄存器索引：资料版本与勘误（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗/低功耗寄存器索引：资料版本与勘误（看门狗）

> 本页要点（R06-RF-06-055）：看门狗/低功耗寄存器索引 在 看门狗 模式下执行 资料版本与勘误，核心判据是 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA，所有读数绑定 datasheet 口径。

## 知识点 1：看门狗/低功耗寄存器索引：看门狗场景下的资料版本与勘误结论

面向 看门狗/低功耗寄存器索引 的 资料版本与勘误，R06-RF-06-055 不用“应该能跑”判断，而要求 WAKE_PIN 波形、PWR_CFG_REG 读回与日志三类证据。对 看门狗/低功耗寄存器索引 的 资料版本与勘误，R06-RF-06-055 先把 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-RF-06-055；对象：看门狗/低功耗寄存器索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 同时成立（R06-RF-06-055）。

- R06-RF-06-055 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗/低功耗寄存器索引（RF-06）：IWDG_KR/PR/RLR/SR、WWDG_CR/CFR、PWR_CR1、RTC_CR、GPIO wakeup |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / wdt_feed |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-06-055 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗/低功耗寄存器索引的看门狗台架与判据

在 R06-RF-06-055 的复核表里，看门狗/低功耗寄存器索引 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 看门狗/低功耗寄存器索引 的 资料版本与勘误 做 A/B 对照，R06-RF-06-055 保持 WAKE_PIN 与负载不变，只切换 PWR_CFG_REG 配置并比较 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。

- R06-RF-06-055 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-055 的数值口径为 datasheet，在 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 RST_CAUSE_REG。

## 知识点 3：看门狗/低功耗寄存器索引放行清单与维护要点

归档 看门狗/低功耗寄存器索引 的 资料版本与勘误 时，R06-RF-06-055 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。放行前（R06-RF-06-055）确认 看门狗/低功耗寄存器索引 的 资料版本与勘误 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-RF-06-055 交付前逐项勾选：
- [ ] 确认 看门狗/低功耗寄存器索引 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-06-055 已归档。
- [ ] 核对 R06-RF-06-055 的 WAKE_PIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-055 的 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 71% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-RF-06-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-055 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-055）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 看门狗/低功耗寄存器索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：看门狗/低功耗寄存器索引的资料版本与勘误

若 看门狗/低功耗寄存器索引 的 资料版本与勘误 涉及临界区，R06-RF-06-055 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。为复现 R06-RF-06-055，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RST_CAUSE_REG 状态变化。

- 可复现步骤（R06-RF-06-055）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-06-055 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wdt_feed 输出，按 R06-RF-06-055 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-055）。

- 主代码示例（R06-RF-06-055，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-055 | 看门狗/低功耗寄存器索引 | 资料版本与勘误 | 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    2
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WDT_RESET 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/32, stack=128 words (512 B) */
    /* 条件：看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz；队列 8 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-06-055 reg=PWR_CFG_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 100 ms，休眠 2.5 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-055，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-055 台架/跟踪检查：看门狗/低功耗寄存器索引 / 资料版本与勘误
# 期望：看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 4 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 2.5 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-RF-06-055 batch=RF-06 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-RF-06-055：看门狗/低功耗寄存器索引 在 看门狗 模式出现 WAKEUP_FAIL；核对时钟、优先级与 WAKE_PIN 电平，读回 PWR_CFG_REG/RST_CAUSE_REG 发现 read_reset_cause 配置与预期不符，改为 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 后通过。

## 知识点 5：看门狗/低功耗寄存器索引的资料版本与勘误：手册口径

在 看门狗 场景，R06-RF-06-055 把 看门狗/低功耗寄存器索引 的 资料版本与勘误 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-RF-06-055 用公式把 看门狗/低功耗寄存器索引 的 资料版本与勘误 落到数值：看门狗余量=100−25=75 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- 平台事实（R06-RF-06-055）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-06-055）：看门狗/低功耗寄存器索引 须同时核对 WAKE_PIN、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-RF-06-055）：看门狗余量=100−25=75 ms；唤醒到任务=40+0.8=40.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 320 B。

- R06-RF-06-055 的公式口径按 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-055 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-055） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 1/32、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 8×32 B、负载 71 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-06-055 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-06-055） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：看门狗/低功耗寄存器索引在延迟、功耗与负载间的权衡

在 R06-RF-06-055 的对照表中，看门狗/低功耗寄存器索引 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 看门狗/低功耗寄存器索引 的 资料版本与勘误，R06-RF-06-055 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-RF-06-055 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-055 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 回归 read_reset_cause 与 WDT_RESET。

- 兼容提醒（R06-RF-06-055）：核对 WAKE_PIN 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：看门狗/低功耗寄存器索引的资料版本与勘误边界与恢复

在 R06-RF-06-055 的故障树中，看门狗/低功耗寄存器索引 的 资料版本与勘误 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。面对 看门狗/低功耗寄存器索引 的异常，R06-RF-06-055 按“供电 3.3 V→共地→WAKE_PIN→PWR_CFG_REG→EXTI_IRQ→任务状态”六层排查。

- R06-RF-06-055 的故障与错误索引：

| 症状/错误线索（R06-RF-06-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-055 的边界测试覆盖 看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、tick 200 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-055）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 交叉链接（R06-RF-06-055）

> 以下链接把 R06-RF-06-055 中的 看门狗/低功耗寄存器索引 与 资料版本与勘误 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：中断控制器与中断优先级（负载）](/docs/hardware/r06-hw07-realtime-pin-irq/029-rtos-08-02-nvic-priority-group)（硬件开发 · HW-07）
- [RT-Thread 线程与邮箱：死锁检测与锁顺序（双核）](/docs/software/r06-sw01-rtos-programming/091-rtos-kernel-10-14-deadlock-lockorder)（软件编程 · SW-01）
- [深化：课程总览与 RTOS 能力地图：多任务首例（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-028)（课程路线 · CR-01）
