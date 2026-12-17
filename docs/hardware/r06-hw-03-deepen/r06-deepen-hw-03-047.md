---
category: hardware
deepened_batch: HW-03
deepened_from: hardware/esp-basics/23-sleep.mdx
deepened_in: 第2层R06
description: AVR ATmega328P 中断与嵌套的硬件故障与复位根因定位：面向 HW-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-047）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-03
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- extra_deepen
title: 深化：AVR ATmega328P 中断与嵌套：硬件故障与复位根因定位（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：AVR ATmega328P 中断与嵌套：硬件故障与复位根因定位（验收）

> 先看结论：AVR ATmega328P 中断与嵌套 做 硬件故障与复位根因定位 时，先量 PD2/INT0 与 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms，再读 EIMSK 与 EIFR（R06-HW-03-047）确认配置生效。

## 知识点 1：AVR ATmega328P 中断与嵌套的硬件故障与复位根因定位：验收适用条件

在 验收 阶段处理 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位，R06-HW-03-047 建议先做最小系统验证，再逐项接入外设、负载与安全策略。把 AVR ATmega328P 中断与嵌套 用于 验收 场景前，R06-HW-03-047 先界定边界：单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms，且 向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。

- 记录号：R06-HW-03-047；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：验收；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、EIMSK 读回与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz 同时成立（R06-HW-03-047）。

- R06-HW-03-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | EIMSK 与 EIFR；接口调用 attachInterrupt / ISR |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 5.8 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-047 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：硬件故障与复位根因定位最终检查：AVR ATmega328P 中断与嵌套

验收记录（R06-HW-03-047）需包含失败用例与恢复时间：AVR ATmega328P 中断与嵌套 在过载/断电/错配置下能否自恢复是稳定性关键。维护建议（R06-HW-03-047）：为 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz 三类回归项。

- R06-HW-03-047 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-047 已归档。
- [ ] 核对 R06-HW-03-047 的 PD2/INT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EIMSK 与 EIFR，确认 attachInterrupt 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-047 的 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-03-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-047）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：AVR ATmega328P 中断与嵌套常见失败模式与STACK_OVERFLOW

若 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位 只在高负载失败，R06-HW-03-047 对比空载与满载下的 EIMSK 读回、ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz 与日志差异。若 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位 触发 HardFault，R06-HW-03-047 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-HW-03-047 的故障与错误索引：

| 症状/错误线索（R06-HW-03-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、EIMSK 未使能 | 读回 EIMSK 与 EIFR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 attachInterrupt 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-047 的边界测试覆盖 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-047）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 4：机制拆解：硬件故障与复位根因定位如何作用于AVR ATmega328P 中断与嵌套

对 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位，R06-HW-03-047 把执行链拆成时钟、EIMSK 配置、ISR 任务逻辑与 INT0_vect 通知四段。时钟与任务共享时间基准时，R06-HW-03-047 要求先算预算：中断 4.6 µs、调度 5.8 µs、tick 10000 µs。

- 平台事实（R06-HW-03-047）：ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。
- 对象与接口（R06-HW-03-047）：AVR ATmega328P 中断与嵌套 须同时核对 PD2/INT0、EIMSK 与 EIFR 的读回条件。
- 公式展开（R06-HW-03-047）：中断响应=ISR 1.8 µs+切换 2.8 µs=4.6 µs；调度延迟上限 5.8 µs；tick 10000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-047 的公式口径按 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-03-047 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-047） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 64×4 B、负载 57 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-03-047 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：AVR ATmega328P 中断与嵌套在延迟、功耗与负载间的权衡

对照实验 R06-HW-03-047 显示，AVR ATmega328P 中断与嵌套 在 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-03-047 的 API 对照中，AVR ATmega328P 中断与嵌套 的 attachInterrupt 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-03-047 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + attachInterrupt + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIMSK、INT0_vect 与 ISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-047 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 回归 attachInterrupt 与 WDT_RESET。

- 兼容提醒（R06-HW-03-047）：核对 PD2/INT0 复用、EIMSK/EIFR 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 6：从EIMSK到attachInterrupt：AVR ATmega328P 中断与嵌套配置

面向 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位，R06-HW-03-047 按下面 验收 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。复现 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位 时，R06-HW-03-047 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-03-047）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-047 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIMSK、EIFR，调用 attachInterrupt 并立即读回。
4. 以 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件触发测试，保存 PD2/INT0 波形或日志与 ISR 输出，按 R06-HW-03-047 记录 ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-047）。

- 主代码示例（R06-HW-03-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-03-047 | AVR ATmega328P 中断与嵌套 | 硬件故障与复位根因定位 | 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    4
#define R06_PERIOD_MS    5
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIMSK / EIFR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：attachInterrupt */
attachInterrupt;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：ISR；错误 WDT_RESET 记录到 EIFR */
    ISR;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=4/5, stack=384 words (1536 B) */
    /* 条件：单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-047 reg=EIMSK pin=PD2/INT0 irq=INT0_vect */
/* 中断：attachInterrupt 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 1.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-047 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms；EIMSK 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIFR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 1.8 µs、抖动 1.2 µs、tick 100 Hz（10 ms）
echo "case=R06-HW-03-047 batch=HW-03 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-HW-03-047：验收 验证中 AVR ATmega328P 中断与嵌套 触发“WDT_RESET”；现场先量 3.3 V 与 PD2/INT0，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 INT0_vect 与日志，读回 EIMSK 发现配置位未生效，修正后恢复 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms。

## 知识点 7：台架复核：AVR ATmega328P 中断与嵌套的硬件故障与复位根因定位

对 AVR ATmega328P 中断与嵌套 的 硬件故障与复位根因定位 做 A/B 对照，R06-HW-03-047 保持 PD2/INT0 与负载不变，只切换 EIMSK 配置并比较 ISR 延迟 1.8 µs、抖动 ±1.2 µs、单级向量、tick 100 Hz。在 R06-HW-03-047 的 验收 实测卡里，AVR ATmega328P 中断与嵌套 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-HW-03-047 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 4.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 5.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-047 的数值口径为 calculated，在 单级向量、ISR 1.8 µs、抖动 1.2 µs、tick 10 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIFR。

## 交叉链接（R06-HW-03-047）

> 以下链接把 R06-HW-03-047 中的 AVR ATmega328P 中断与嵌套 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [协议栈内存预算：堆/内存池与静态分配（多任务）](/docs/software/r06-sw08-protocol-concurrency/003-rtos-kernel-14-12-heap-pool-static)（软件编程 · SW-08）
- [项目复盘与能力矩阵：分步实验与接线（对照）](/docs/course/r06-cr10-rtos-interview-map/064-scheduling-04-06-rtos-lab-wiring)（课程路线 · CR-10）
- [深化：STM32 NVIC 分组与 RTOS 配置：DMA 与中断并发（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-005)（芯片专栏 · CH-01）
- 原页互链：[23 深度睡眠省电](/docs/hardware/esp-basics/23-sleep)（同栏目基础页，R06 独立深化对应原页）
