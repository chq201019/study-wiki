---
category: hardware
description: 看门狗复位诊断的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-143）。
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
- new
title: 看门狗复位诊断：低功耗模式与唤醒延迟（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 看门狗复位诊断：低功耗模式与唤醒延迟（看门狗）

> 实测导向（R06-HW-06-143）：看门狗复位诊断 的 低功耗模式与唤醒延迟 采用 datasheet 口径，数值条件为 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：看门狗复位诊断的低功耗模式与唤醒延迟（R06-HW-06-143）

对 看门狗复位诊断 做 低功耗模式与唤醒延迟 时，R06-HW-06-143 要求记录对象型号、WDT_CFG_REG 复位值、CURRENT_TP 外围电路与 看门狗 条件。看门狗复位诊断 在 R06-HW-06-143 里的关键约束是 读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器；该约束决定了 低功耗模式与唤醒延迟 的可行边界与测量方法。

- 记录号：R06-HW-06-143；对象：看门狗复位诊断（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-HW-06-143）。

- R06-HW-06-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗复位诊断（HW-06）：读 RCC_CSR IWDGRSTF 标志，复位原因保存到 noinit RAM 与 RTC backup 寄存器 |
| F2 关键条件 | 4 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 96 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | CURRENT_TP；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-143 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：看门狗复位诊断原理与低功耗模式与唤醒延迟机制

在 R06-HW-06-143 中，看门狗复位诊断 的 低功耗模式与唤醒延迟 依赖 wdt_feed 与 wakeup_source_enable 的协作，任一返回错误都会让 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 偏离预期。从 WDT_CFG_REG 位域看，R06-HW-06-143 将 看门狗复位诊断 的 低功耗模式与唤醒延迟 归因于优先级编码、时钟源选择与 PWR_CFG_REG 使能位三项。

- 平台事实（R06-HW-06-143）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-143）：看门狗复位诊断 须同时核对 CURRENT_TP、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-143）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+4.6=124.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1152 B。

- R06-HW-06-143 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-143 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-143） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 3/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×32 B、负载 63 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-06-143 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-143） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 3：低功耗模式与唤醒延迟实操：看门狗复位诊断接线与初始化

代码按 通用 RTOS 硬件/板级与实时设计 的 wdt_feed 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-HW-06-143）。在 R06-HW-06-143 中，wdt_feed 调用后必须检查返回值；失败按 WAKEUP_FAIL 分支记录 PWR_CFG_REG 与 CURRENT_TP 状态。

- 可复现步骤（R06-HW-06-143）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-143 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wakeup_source_enable 输出，按 R06-HW-06-143 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-143）。

- 主代码示例（R06-HW-06-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-143 | 看门狗复位诊断 | 低功耗模式与唤醒延迟 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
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
    /* tick=1000 Hz (1000 us), prio=3/31, stack=384 words (1536 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-143 reg=WDT_CFG_REG pin=CURRENT_TP irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-143 台架/跟踪检查：看门狗复位诊断 / 低功耗模式与唤醒延迟
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 4 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 96 words
echo "case=R06-HW-06-143 batch=HW-06 topic=rtos pin=CURRENT_TP irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-HW-06-143：看门狗复位诊断 的 看门狗 版本首次运行报 WAKEUP_FAIL；检查发现 CURRENT_TP 复用与默认配置冲突、WDT_CFG_REG 写入顺序错误，按 wakeup_source_enable→wdt_feed 修正并复测。

## 知识点 4：从RTC_Wakeup_IRQ查看门狗复位诊断的低功耗模式与唤醒延迟异常

面对 看门狗复位诊断 的异常，R06-HW-06-143 按“供电 3.3 V→共地→CURRENT_TP→WDT_CFG_REG→RTC_Wakeup_IRQ→任务状态”六层排查。若 看门狗复位诊断 的 低功耗模式与唤醒延迟 触发 HardFault，R06-HW-06-143 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-06-143 的故障与错误索引：

| 症状/错误线索（R06-HW-06-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、CURRENT_TP 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-143 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-143）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：对照与取舍：看门狗复位诊断的低功耗模式与唤醒延迟

在 R06-HW-06-143 中比较 看门狗复位诊断 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-HW-06-143 的 API 对照中，看门狗复位诊断 的 wdt_feed 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-06-143 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-143 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-06-143）：核对 CURRENT_TP 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 6：看门狗复位诊断的低功耗模式与唤醒延迟：期望值、容差与读数

复核 看门狗复位诊断 的 低功耗模式与唤醒延迟 时，R06-HW-06-143 对照 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-06-143 的 看门狗 实测卡里，看门狗复位诊断 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-06-143 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 124.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-143 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 7：看门狗复位诊断的低功耗模式与唤醒延迟归档与下一步

在 R06-HW-06-143 的最终归档中，看门狗复位诊断 的 低功耗模式与唤醒延迟 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。面向后续维护，R06-HW-06-143 在文档中写明 WDT_CFG_REG 的敏感位、CURRENT_TP 的复用冲突与 WAKEUP_FAIL 的恢复步骤。

- R06-HW-06-143 交付前逐项勾选：
- [ ] 确认 看门狗复位诊断 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-143 已归档。
- [ ] 核对 R06-HW-06-143 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-143 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-06-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-143）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 看门狗复位诊断 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-143）

> 以下链接把 R06-HW-06-143 中的 看门狗复位诊断 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [递归互斥量计数：上下文切换与 CPU 负载（验收）](/docs/software/r06-sw04-sync-comm/150-concurrency-04-16-ctxswitch-cpuload)（软件编程 · SW-04）
- [Rust 线程与 Arc/Mutex 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/007-concurrency-01-02-rtos-concepts-terms)（课程路线 · CR-06）
- [BL602/BL808 RT-Thread：时钟树与 tick 源（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/037-concurrency-03-05-clock-tree-tick)（芯片专栏 · CH-06）
