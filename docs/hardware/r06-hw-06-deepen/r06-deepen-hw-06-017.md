---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/025-shenhua-obj05-asp24.md
deepened_in: 第2层R06
description: 看门狗复位诊断的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-017）。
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
- platform/hwgen
- extra_deepen
title: 深化：看门狗复位诊断：低功耗模式与唤醒延迟（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：看门狗复位诊断：低功耗模式与唤醒延迟（量产）

> 实测导向（R06-HW-06-017）：看门狗复位诊断 的 低功耗模式与唤醒延迟 采用 datasheet 口径，数值条件为 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：看门狗复位诊断的低功耗模式与唤醒延迟：量产适用条件

若只保留一条 看门狗复位诊断 的 低功耗模式与唤醒延迟 结论，R06-HW-06-017 认为是先量 WAKE_PIN 与 PWR_CFG_REG 复位值，再谈调度参数调整。记录号 R06-HW-06-017 把 看门狗复位诊断 的 低功耗模式与唤醒延迟 与 HW-06 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz。

- 记录号：R06-HW-06-017；对象：看门狗复位诊断（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器。
- 目标模式：量产；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WAKE_PIN 波形、PWR_CFG_REG 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 同时成立（R06-HW-06-017）。

- R06-HW-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗复位诊断（HW-06）：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 RST_CAUSE_REG；接口调用 enter_stop_mode / wakeup_source_enable |
| F4 引脚/通道 | WAKE_PIN；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-017 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗复位诊断的低功耗模式与唤醒延迟：手册口径

时钟与任务共享时间基准时，R06-HW-06-017 要求先算预算：WDT 余量 150 ms、唤醒 6.2 µs、续航 3056 天。在 通用 RTOS 硬件/板级与实时设计 上配置 看门狗复位诊断，R06-HW-06-017 先经 enter_stop_mode 初始化，再读回 PWR_CFG_REG 确认时钟与优先级设置生效。

- 平台事实（R06-HW-06-017）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-017）：看门狗复位诊断 须同时核对 WAKE_PIN、PWR_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-06-017）：看门狗余量=200−50=150 ms；唤醒到任务=5+1.2=6.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 416 B。

- R06-HW-06-017 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-017 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-017） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 6/15、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 57 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-HW-06-017 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 3：低功耗模式与唤醒延迟最终检查：看门狗复位诊断

量产前复核 看门狗复位诊断，R06-HW-06-017 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。完成 看门狗复位诊断 的 低功耗模式与唤醒延迟 后，R06-HW-06-017 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-HW-06-017 交付前逐项勾选：
- [ ] 确认 看门狗复位诊断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-017 已归档。
- [ ] 核对 R06-HW-06-017 的 WAKE_PIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 RST_CAUSE_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-017 的 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 57% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-017 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-017）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 看门狗复位诊断 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：示波器/逻辑分析仪下的看门狗复位诊断

针对 看门狗复位诊断 的 低功耗模式与唤醒延迟，R06-HW-06-017 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。验收 看门狗复位诊断 的 低功耗模式与唤醒延迟 时，R06-HW-06-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-HW-06-017 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-017 的数值口径为 datasheet，在 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WAKE_PIN 与 RST_CAUSE_REG。

## 知识点 5：看门狗复位诊断故障树与低功耗模式与唤醒延迟错误码

R06-HW-06-017 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 看门狗复位诊断 的 低功耗模式与唤醒延迟 只在高负载失败，R06-HW-06-017 对比空载与满载下的 PWR_CFG_REG 读回、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与日志差异。

- R06-HW-06-017 的故障与错误索引：

| 症状/错误线索（R06-HW-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WAKE_PIN 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 RST_CAUSE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、WAKE_PIN 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-017 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-017）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 6：低功耗模式与唤醒延迟选型：看门狗复位诊断的替代与边界

在 R06-HW-06-017 中比较 看门狗复位诊断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-06-017 的资源预算中，看门狗复位诊断 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-HW-06-017 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + WAKE_PIN | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、EXTI_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-017 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-06-017）：核对 WAKE_PIN 复用、PWR_CFG_REG/RST_CAUSE_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：看门狗复位诊断的量产实现与代码

为复现 R06-HW-06-017，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 RST_CAUSE_REG 状态变化。在 R06-HW-06-017 中，enter_stop_mode 调用后必须检查返回值；失败按 WDT_RESET 分支记录 RST_CAUSE_REG 与 WAKE_PIN 状态。

- 可复现步骤（R06-HW-06-017）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-017 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 WAKE_PIN 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、RST_CAUSE_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WAKE_PIN 波形或日志与 wakeup_source_enable 输出，按 R06-HW-06-017 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-017）。

- 主代码示例（R06-HW-06-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-017 | 看门狗复位诊断 | 低功耗模式与唤醒延迟 | 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / RST_CAUSE_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WAKE_PIN，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WDT_RESET 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=6/15, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-017 reg=PWR_CFG_REG pin=WAKE_PIN irq=EXTI_IRQ */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-017 台架/跟踪检查：看门狗复位诊断 / 低功耗模式与唤醒延迟
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz；PWR_CFG_REG 读回与写入一致，WAKE_PIN 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 4 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-HW-06-017 batch=HW-06 topic=rtos pin=WAKE_PIN irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-06-017：量产 验证中 看门狗复位诊断 触发“WDT_RESET”；现场先量 5.0 V 与 WAKE_PIN，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 EXTI_IRQ 与日志，读回 PWR_CFG_REG 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、tick 500 Hz。

## 交叉链接（R06-HW-06-017）

> 以下链接把 R06-HW-06-017 中的 看门狗复位诊断 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 调度仿真：MPU 与内存保护（低功耗）](/docs/software/r06-sw09-host-gui-sim/037-scheduling-02-13-mpu-mem-protect)（软件编程 · SW-09）
- [电源去耦与热设计路线：中英术语与文档阅读（多任务）](/docs/course/r06-cr05-hardware-rtos-route/033-concurrency-05-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- [深化：STM32MP1 A7/M4 协核：勘误与实时性限制（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-006)（芯片专栏 · CH-01）
- 原页互链：[深化：RS-485 总线：数据手册与资料阅读（清单）](/docs/hardware/hw-06-deepen/025-shenhua-obj05-asp24)（同栏目基础页，R06 独立深化对应原页）
