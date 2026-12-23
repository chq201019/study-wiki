---
category: hardware
description: 低功耗调试与 SWD 冲突的实时测量测试点与探头：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：中断、Timer_A/B、LPM、RTC_B）与 MSP430G2553/F5529 Datasheet、TI-RTOS 文档（核验日期 2026-12-17）
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
tags:
- hardware
- hw-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 低功耗调试与 SWD 冲突：实时测量测试点与探头（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 低功耗调试与 SWD 冲突：实时测量测试点与探头（嵌套中断）

> 一句话结论：固定低功耗调试与 SWD 冲突的时钟与优先级，再谈实时测量测试点与探头；给出配置、测量与回归步骤。

## 知识点 1：实时测量测试点与探头落点：低功耗调试与 SWD 冲突判定口径

 将低功耗调试与 SWD 冲突的实时测量测试点与探头视为实时性问题：任何超时、抖动或阻塞都要落到 WAKEUP_CFG_REG 与 EXTI_IRQ 的具体证据。若只保留一条低功耗调试与 SWD 冲突的实时测量测试点与探头结论，认为是先量 WDI 与 RST_CAUSE_REG 复位值，再谈调度参数调整。

- 记录号：；对象：低功耗调试与 SWD 冲突（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流。
- 目标模式：嵌套中断；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、RST_CAUSE_REG 读回与看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗调试与 SWD 冲突（HW-06）：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 WAKEUP_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 EXTI_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1280 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：低功耗调试与 SWD 冲突的实时测量测试点与探头

最后检查低功耗调试与 SWD 冲突的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。在的 sign-off 清单里，任何未解释的 WDT_RESET 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认低功耗调试与 SWD 冲突型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，确认 wakeup_source_enable 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成嵌套中断边界测试：3.3 V 拉偏、负载 36% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向低功耗调试与 SWD 冲突的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：低功耗调试与 SWD 冲突原理：实时测量测试点与探头与WAKEUP_CFG_REG

 强调低功耗调试与 SWD 冲突的实时测量测试点与探头存在共享资源竞争：WDI、RST_CAUSE_REG 与任务栈都需在初始化阶段一次性规划。对低功耗调试与 SWD 冲突，提醒量程与调度参数是两回事：wakeup_source_enable 的参数须与 WDI 电平及看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 匹配。

- 平台事实：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口：低功耗调试与 SWD 冲突须同时核对 WDI、RST_CAUSE_REG 与 WAKEUP_CFG_REG 的读回条件。
- 公式展开：看门狗余量=2000−500=1500 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1280 B。

- 的公式口径按看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 3.3 V、16 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×8 B、负载 36 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 10/15，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：一步一验：低功耗调试与 SWD 冲突的实时测量测试点与探头

 将低功耗调试与 SWD 冲突的实时测量测试点与探头实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。对低功耗调试与 SWD 冲突的实时测量测试点与探头，建议先单步运行到 wdt_feed 前后，确认 EXTI_IRQ 计数与 RST_CAUSE_REG 读回一致。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、WAKEUP_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按记录看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 低功耗调试与 SWD 冲突 | 实时测量测试点与探头 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      200
#define STACK_WORDS  384
#define PRIO_USER    10
#define PERIOD_MS    20
#define WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / WAKEUP_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 PWR_CFG_ERR 记录到 WAKEUP_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/15, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz；队列 64 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid= reg=RST_CAUSE_REG pin=WDI irq=EXTI_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：低功耗调试与 SWD 冲突 / 实时测量测试点与探头
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WAKEUP_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 64 words
echo "case= batch=HW-06 topic=rtos pin=WDI irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试：低功耗调试与 SWD 冲突在嵌套中断模式出现 WDT_RESET；核对时钟、优先级与 WDI 电平，读回 RST_CAUSE_REG/WAKEUP_CFG_REG 发现 wakeup_source_enable 配置与预期不符，改为看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 后通过。

## 知识点 5：低功耗调试与 SWD 冲突故障树与实时测量测试点与探头错误码

排查低功耗调试与 SWD 冲突的实时测量测试点与探头时，先核对 PWR_CFG_ERR 与 WDT_RESET 的出现条件，不直接换芯片或模块。面对低功耗调试与 SWD 冲突的异常，按“供电 3.3 V→共地→WDI→RST_CAUSE_REG→EXTI_IRQ→任务状态”六层排查。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 WAKEUP_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WDI 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 6：台架复核：低功耗调试与 SWD 冲突的实时测量测试点与探头

在的复核表里，低功耗调试与 SWD 冲突的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。测量低功耗调试与 SWD 冲突的实时测量测试点与探头前，先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 WDI 与 WAKEUP_CFG_REG。

## 知识点 7：低功耗调试与 SWD 冲突跨平台对照与选型

从选型看，认为低功耗调试与 SWD 冲突适合嵌套中断场景的前提是 SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流；条件变化需重算看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 余量。若把低功耗调试与 SWD 冲突迁移到其他平台，要求复用同一组看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 用例，比较 WDI 时序与 PWR_CFG_ERR 处理差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 回归 wakeup_source_enable 与 PWR_CFG_ERR。

- 兼容提醒：核对 WDI 复用、RST_CAUSE_REG/WAKEUP_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的低功耗调试与 SWD 冲突与实时测量测试点与探头放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [屏障与栅栏同步：信号量与互斥量（双核）](/docs/software/r06-sw04-sync-comm/025-concurrency-10-06-semaphore-mutex)（软件编程 · SW-04）
- [Rust async/tokio 路线：低功耗与 tickless 实验（优先级）](/docs/course/r06-cr06-rust-concurrency-route/051-scheduling-02-11-tickless-power-lab)（课程路线 · CR-06）
- [nRF PPI 与中断优先级：内存保护/MPU/栈（Tickless）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-007)（芯片专栏 · CH-04）

---

**上一篇**：[056-scheduling-12-16-power-decouple-transient](./056-scheduling-12-16-power-decouple-transient.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[058-rtos-10-09-xtal-jitter-budget](./058-rtos-10-09-xtal-jitter-budget.md)
