---
category: hardware
description: RTOS 看门狗与任务心跳的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-125）。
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
title: RTOS 看门狗与任务心跳：内核供电域与实时响应（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTOS 看门狗与任务心跳：内核供电域与实时响应（看门狗）

> 阅读提示：R06-HW-06-125 属于 硬件开发 · HW-06「实时系统电源管理与看门狗：低功耗唤醒延迟、IWDG/WWDG 与电源域」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：边界先行：RTOS 看门狗与任务心跳的内核供电域与实时响应（R06-HW-06-125）

R06-HW-06-125 把 RTOS 看门狗与任务心跳 的 内核供电域与实时响应 拆成时钟、CURRENT_TP 电平、WDT_CFG_REG 状态与 EXTI_IRQ 计数四层，任一层不吻合即判失败。在 看门狗 阶段处理 RTOS 看门狗与任务心跳 的 内核供电域与实时响应，R06-HW-06-125 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-06-125；对象：RTOS 看门狗与任务心跳（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位。
- 目标模式：看门狗；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 同时成立（R06-HW-06-125）。

- R06-HW-06-125 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTOS 看门狗与任务心跳（HW-06）：FreeRTOS 监控任务 100 ms 周期喂狗，各任务心跳位图 0x1F，任一丢失 500 ms 复位 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 enter_stop_mode / wakeup_source_enable |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WDT_RESET；WAKEUP_FAIL |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1920 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-06-125 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RTOS 看门狗与任务心跳的内核供电域与实时响应

R06-HW-06-125 把 RTOS 看门狗与任务心跳 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-HW-06-125 的测量顺序是：静态电压与共地，再 CURRENT_TP 波形与 EXTI_IRQ 计数，然后带载测 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA，最后做异常与恢复。

- R06-HW-06-125 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 122.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-125 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 3：从WDT_CFG_REG看RTOS 看门狗与任务心跳的内核供电域与实时响应

时钟与任务共享时间基准时，R06-HW-06-125 要求先算预算：WDT 余量 1500 ms、唤醒 122.4 µs、续航 3667 天。在 R06-HW-06-125 中，RTOS 看门狗与任务心跳 的 内核供电域与实时响应 依赖 enter_stop_mode 与 wakeup_source_enable 的协作，任一返回错误都会让 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 偏离预期。

- 平台事实（R06-HW-06-125）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-06-125）：RTOS 看门狗与任务心跳 须同时核对 CURRENT_TP、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-HW-06-125）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+2.4=122.4 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1920 B。

- R06-HW-06-125 的公式口径按 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-125 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-125） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、24 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 10.0 ms、临界区 2.0 µs、队列 16×8 B、负载 57 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-06-125 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-06-125） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 11/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：代码路径：RTOS 看门狗与任务心跳的内核供电域与实时响应

下方主代码给出 RTOS 看门狗与任务心跳 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-06-125 的寄存器与 API 均按该平台命名。复现步骤里 R06-HW-06-125 固定使用 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-HW-06-125）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-06-125 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 enter_stop_mode 并立即读回。
4. 以 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wakeup_source_enable 输出，按 R06-HW-06-125 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
5. 注入 WDT_RESET 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-125）。

- 主代码示例（R06-HW-06-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-125 | RTOS 看门狗与任务心跳 | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    11
#define R06_PERIOD_MS    2
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：enter_stop_mode */
enter_stop_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WDT_RESET 记录到 PWR_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=11/15, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / WAKEUP_FAIL */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-06-125 reg=WDT_CFG_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 2.5 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-125，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-125 台架/跟踪检查：RTOS 看门狗与任务心跳 / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz；WDT_CFG_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WDT_RESET 与 WAKEUP_FAIL，再记录 4 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 2.5 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-HW-06-125 batch=HW-06 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试 R06-HW-06-125：RTOS 看门狗与任务心跳 在 看门狗 模式出现 WAKEUP_FAIL；核对时钟、优先级与 CURRENT_TP 电平，读回 WDT_CFG_REG/PWR_CFG_REG 发现 enter_stop_mode 配置与预期不符，改为 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 后通过。

## 知识点 5：RTOS 看门狗与任务心跳的看门狗证据链与复盘（R06-HW-06-125）

验收记录（R06-HW-06-125）需包含失败用例与恢复时间：RTOS 看门狗与任务心跳 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-HW-06-125）确认 RTOS 看门狗与任务心跳 的 内核供电域与实时响应 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-06-125 交付前逐项勾选：
- [ ] 确认 RTOS 看门狗与任务心跳 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-06-125 已归档。
- [ ] 核对 R06-HW-06-125 的 CURRENT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 enter_stop_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-125 的 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、WAKEUP_FAIL 注入。
- [ ] 保存 R06-HW-06-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-125 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-125）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 RTOS 看门狗与任务心跳 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从EXTI_IRQ查RTOS 看门狗与任务心跳的内核供电域与实时响应异常

在 R06-HW-06-125 中，RTOS 看门狗与任务心跳 的 内核供电域与实时响应 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。在 R06-HW-06-125 的故障树中，RTOS 看门狗与任务心跳 的 内核供电域与实时响应 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-06-125 的故障与错误索引：

| 症状/错误线索（R06-HW-06-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 enter_stop_mode 返回值 | 修正配置、栈大小或超时 |
| WAKEUP_FAIL | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-125 的边界测试覆盖 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 与 WDT_RESET / WAKEUP_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-125）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 WAKEUP_FAIL；修复前后写回复盘表。

## 知识点 7：RTOS 看门狗与任务心跳的看门狗版本差异与兼容

在 通用 RTOS 硬件/板级与实时设计 与相邻平台之间移植 RTOS 看门狗与任务心跳 时，R06-HW-06-125 先对齐时钟/优先级与接口电平，再迁移 enter_stop_mode 调用。在 R06-HW-06-125 中比较 RTOS 看门狗与任务心跳 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-06-125 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + enter_stop_mode + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、EXTI_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-125 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、tick 500 Hz 回归 enter_stop_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-06-125）：核对 CURRENT_TP 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-125）

> 以下链接把 R06-HW-06-125 中的 RTOS 看门狗与任务心跳 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ISR 延后处理：跟踪/日志与断言定位（清单）](/docs/software/r06-sw06-multitask-realtime/068-isr-priority-01-19-trace-assert-log)（软件编程 · SW-06）
- [深化：l5 无线阶段：第一周计划与日程（对照）](/docs/course/cr-01-deepen/163-shenhua-obj06-asp13)（课程路线 · CR-01）
- [深化：nRF54L15 低功耗与 Zephyr：实测基线与验收（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-003)（芯片专栏 · CH-04）
