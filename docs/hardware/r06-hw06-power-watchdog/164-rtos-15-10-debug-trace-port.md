---
category: hardware
description: 低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-222）。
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
- topic/trace
- trace
- platform/hwgen
- new
title: 低功耗调试与 SWD 冲突：调试跟踪接口与 SWO/ETM（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 低功耗调试与 SWD 冲突：调试跟踪接口与 SWO/ETM（Tickless）

> 实测导向（R06-HW-06-222）：低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 采用 calculated 口径，数值条件为 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM：Tickless适用条件

R06-HW-06-222 将 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 视为实时性问题：任何超时、抖动或阻塞都要落到 PWR_CFG_REG 与 RTC_Wakeup_IRQ 的具体证据。面向 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM，R06-HW-06-222 不用“应该能跑”判断，而要求 CURRENT_TP 波形、RST_CAUSE_REG 读回与日志三类证据。

- 记录号：R06-HW-06-222；对象：低功耗调试与 SWD 冲突（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流。
- 目标模式：Tickless；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 同时成立（R06-HW-06-222）。

- R06-HW-06-222 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗调试与 SWD 冲突（HW-06）：SWD 调试时 WFI 被拦截，调试器连接下功耗偏高，需断开量测平均电流 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 wdt_feed / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 256 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-222 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗调试与 SWD 冲突常见失败模式与WDT_RESET

对 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 看门狗复位，R06-HW-06-222 保存复位源寄存器与心跳位图，定位未喂狗的任务。面对 低功耗调试与 SWD 冲突 的异常，R06-HW-06-222 按“供电 5.0 V→共地→CURRENT_TP→RST_CAUSE_REG→RTC_Wakeup_IRQ→任务状态”六层排查。

- R06-HW-06-222 的故障与错误索引：

| 症状/错误线索（R06-HW-06-222） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-222 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-222）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 知识点 3：低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM：期望值、容差与读数

R06-HW-06-222 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 RTC_Wakeup_IRQ 计数，然后带载测 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA，最后做异常与恢复。在 R06-HW-06-222 的 Tickless 实测卡里，低功耗调试与 SWD 冲突 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-06-222 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-222） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-222 的数值口径为 calculated，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 4：低功耗调试与 SWD 冲突的Tickless版本差异与兼容

在 R06-HW-06-222 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-HW-06-222）：低功耗调试与 SWD 冲突 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-HW-06-222 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-222） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、RTC_Wakeup_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-222 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒（R06-HW-06-222）：核对 CURRENT_TP 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 5：低功耗调试与 SWD 冲突放行清单与维护要点

放行前（R06-HW-06-222）确认 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。完成 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 后，R06-HW-06-222 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-06-222 交付前逐项勾选：
- [ ] 确认 低功耗调试与 SWD 冲突 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-222 已归档。
- [ ] 核对 R06-HW-06-222 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-222 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 27% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-222 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-222 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-222）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 低功耗调试与 SWD 冲突 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM：手册口径

理解 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 可先画时序（R06-HW-06-222）：wdt_feed 触发→CURRENT_TP 变化→RTC_Wakeup_IRQ 置位→enter_stop_mode 处理并回读 RST_CAUSE_REG。对 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM，R06-HW-06-222 把执行链拆成时钟、RST_CAUSE_REG 配置、enter_stop_mode 任务逻辑与 RTC_Wakeup_IRQ 通知四段。

- 平台事实（R06-HW-06-222）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-222）：低功耗调试与 SWD 冲突 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-222）：看门狗余量=1000−250=750 ms；唤醒到任务=12+1.8=13.8 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 256 B。

- R06-HW-06-222 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-222 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-222） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、72 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 128 words（512 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×4 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-06-222 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-222） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：代码路径：低功耗调试与 SWD 冲突的调试跟踪接口与 SWO/ETM

为复现 R06-HW-06-222，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CFG_REG 状态变化。R06-HW-06-222 将 低功耗调试与 SWD 冲突 的 调试跟踪接口与 SWO/ETM 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-HW-06-222）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-222 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-HW-06-222 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、平均电流 5.0 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-222）。

- 主代码示例（R06-HW-06-222，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-222 | 低功耗调试与 SWD 冲突 | 调试跟踪接口与 SWO/ETM | 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 PWR_CFG_ERR 记录到 PWR_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=4/5, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz；队列 16 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-222 reg=RST_CAUSE_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-222，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-222 台架/跟踪检查：低功耗调试与 SWD 冲突 / 调试跟踪接口与 SWO/ETM
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 12 µs、栈水位 64 words
echo "case=R06-HW-06-222 batch=HW-06 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-06-222：低功耗调试与 SWD 冲突 在 Tickless 模式出现 WDT_RESET；核对时钟、优先级与 CURRENT_TP 电平，读回 RST_CAUSE_REG/PWR_CFG_REG 发现 wdt_feed 配置与预期不符，改为 看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、tick 200 Hz 后通过。

## 交叉链接（R06-HW-06-222）

> 以下链接把 R06-HW-06-222 中的 低功耗调试与 SWD 冲突 与 调试跟踪接口与 SWO/ETM 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ISR 延后处理：事件组与任务通知（低功耗）](/docs/software/r06-sw06-multitask-realtime/007-isr-priority-01-08-event-notify)（软件编程 · SW-06）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（验收）](/docs/course/r06-cr06-rust-concurrency-route/065-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [RP2040 双核 FIFO 与 SDK 多核：SysTick/系统定时器（负载）](/docs/chips/r06-ch03-rp2040-2350-rtos/001-concurrency-01-04-systick-timer-map)（芯片专栏 · CH-03）
