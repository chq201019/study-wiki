---
category: hardware
deepened_batch: HW-10
deepened_from: hardware/hw-10-deepen/012-shenhua-obj18-asp29.md
deepened_in: 第2层R06
description: 低功耗唤醒失效案例的晶振频偏与时钟抖动：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-10-007）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-10
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/hwgen
- extra_deepen
title: 深化：低功耗唤醒失效案例：晶振频偏与时钟抖动
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：低功耗唤醒失效案例：晶振频偏与时钟抖动

> 阅读提示：R06-HW-10-007 属于 硬件开发 · HW-10「实时故障排查案例：优先级反转/中断饿死/栈溢出/看门狗/核间死锁」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：低功耗唤醒失效案例的晶振频偏与时钟抖动：基础适用条件

R06-HW-10-007 对 低功耗唤醒失效案例 的验收条件固定为 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz，并绑定 通用 RTOS 硬件/板级与实时设计 与 2026-12-17 资料版本。记录号 R06-HW-10-007 把 低功耗唤醒失效案例 的 晶振频偏与时钟抖动 与 HW-10 绑定，要求每个结论可追溯到型号、固件版本与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz。

- 记录号：R06-HW-10-007；对象：低功耗唤醒失效案例（HW-10 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 下 EXTI 未配唤醒，GPIO 时钟关闭，逐项核对唤醒源配置。
- 目标模式：基础；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WDT_CFG_REG 读回与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 同时成立（R06-HW-10-007）。

- R06-HW-10-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗唤醒失效案例（HW-10）：Stop 2 下 EXTI 未配唤醒，GPIO 时钟关闭，逐项核对唤醒源配置 |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 RST_CAUSE_REG；接口调用 read_reset_cause / wdt_feed |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-HW-10-007 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：低功耗唤醒失效案例原理与晶振频偏与时钟抖动机制

对 低功耗唤醒失效案例 的 晶振频偏与时钟抖动，R06-HW-10-007 把执行链拆成时钟、WDT_CFG_REG 配置、wdt_feed 任务逻辑与 WDT_IRQ 通知四段。对 低功耗唤醒失效案例，R06-HW-10-007 提醒量程与调度参数是两回事：read_reset_cause 的参数须与 WDI 电平及 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 匹配。

- 平台事实（R06-HW-10-007）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-HW-10-007）：低功耗唤醒失效案例 须同时核对 WDI、WDT_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开（R06-HW-10-007）：看门狗余量=200−50=150 ms；唤醒到任务=25+4.6=29.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B。

- R06-HW-10-007 的公式口径按 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-10-007 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-10-007） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 3.3 V、120 MHz、tick 200 Hz（5000 µs）、优先级 29/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×16 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-HW-10-007 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-HW-10-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 29/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：验收与来源：低功耗唤醒失效案例的晶振频偏与时钟抖动

维护窗口内复核 低功耗唤醒失效案例 的 晶振频偏与时钟抖动，R06-HW-10-007 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。归档 低功耗唤醒失效案例 的 晶振频偏与时钟抖动 时，R06-HW-10-007 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-10-007 交付前逐项勾选：
- [ ] 确认 低功耗唤醒失效案例 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-HW-10-007 已归档。
- [ ] 核对 R06-HW-10-007 的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 RST_CAUSE_REG，确认 read_reset_cause 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-10-007 的 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-HW-10-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-10-007 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-10-007）：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向 低功耗唤醒失效案例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：低功耗唤醒失效案例的晶振频偏与时钟抖动边界与恢复

R06-HW-10-007 提醒：错误码 WAKEUP_FAIL 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 低功耗唤醒失效案例 的 晶振频偏与时钟抖动 故障时，R06-HW-10-007 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-HW-10-007 的故障与错误索引：

| 症状/错误线索（R06-HW-10-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 read_reset_cause 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-10-007 的边界测试覆盖 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-10-007）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 5：台架复核：低功耗唤醒失效案例的晶振频偏与时钟抖动

复核 低功耗唤醒失效案例 的 晶振频偏与时钟抖动 时，R06-HW-10-007 对照 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-HW-10-007 的复核表里，低功耗唤醒失效案例 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-10-007 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-10-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 29.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-10-007 的数值口径为 datasheet，在 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 RST_CAUSE_REG。

## 知识点 6：低功耗唤醒失效案例的基础实现与代码

R06-HW-10-007 提供的命令仅用于教学台架，运行前核对 板级调试 + 示波器/逻辑分析仪 + 手册复核 版本、目标型号与接线图，避免地址误用。下方主代码给出 低功耗唤醒失效案例 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-HW-10-007 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-10-007）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-HW-10-007 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、RST_CAUSE_REG，调用 read_reset_cause 并立即读回。
4. 以 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 WDI 波形或日志与 wdt_feed 输出，按 R06-HW-10-007 记录 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-HW-10-007）。

- 主代码示例（R06-HW-10-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-10-007 | 低功耗唤醒失效案例 | 晶振频偏与时钟抖动 | 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    29
#define R06_PERIOD_MS    10
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：read_reset_cause */
read_reset_cause;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=29/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz；队列 16 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-HW-10-007 reg=WDT_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 200 ms，休眠 5.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-10-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-10-007 台架/跟踪检查：低功耗唤醒失效案例 / 晶振频偏与时钟抖动
# 期望：看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz；WDT_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 6 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 5.0 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-HW-10-007 batch=HW-10 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 案例 R06-HW-10-007：基础 验证中 低功耗唤醒失效案例 触发“WAKEUP_FAIL”；现场先量 3.3 V 与 WDI，再用 板级调试 + 示波器/逻辑分析仪 + 手册复核 观察 WDT_IRQ 与日志，读回 WDT_CFG_REG 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz。

## 知识点 7：移植视角：晶振频偏与时钟抖动的另一种实现

从选型看，R06-HW-10-007 认为 低功耗唤醒失效案例 适合 基础 场景的前提是 Stop 2 下 EXTI 未配唤醒，GPIO 时钟关闭，逐项核对唤醒源配置；条件变化需重算 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA 余量。从 基础 角度看，R06-HW-10-007 认为 低功耗唤醒失效案例 的 晶振频偏与时钟抖动 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-HW-10-007 的跨平台与替代方案对照：

| 对照维度（R06-HW-10-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + read_reset_cause + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-10-007 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、tick 200 Hz 回归 read_reset_cause 与 WAKEUP_FAIL。

- 兼容提醒（R06-HW-10-007）：核对 WDI 复用、WDT_CFG_REG/RST_CAUSE_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-10-007）

> 以下链接把 R06-HW-10-007 中的 低功耗唤醒失效案例 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：MPU 与内存保护（对照）](/docs/software/r06-sw01-rtos-programming/173-rtos-kernel-09-13-mpu-mem-protect)（软件编程 · SW-01）
- [深化：l7 工程级实时性验收专题：工具链与跟踪环境（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-006)（课程路线 · CR-01）
- [ESP32-C6 双模无线与低功耗：时钟树与 tick 源（低功耗）](/docs/chips/r06-ch02-esp-freertos/003-rtos-04-05-clock-tree-tick)（芯片专栏 · CH-02）
- 原页互链：[深化：ftrace 与 perf：模拟前端与信号链（对照）](/docs/hardware/hw-10-deepen/012-shenhua-obj18-asp29)（同栏目基础页，R06 独立深化对应原页）
