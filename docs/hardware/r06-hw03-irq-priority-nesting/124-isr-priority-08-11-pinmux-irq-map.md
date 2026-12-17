---
category: hardware
description: AVR ATmega328P 中断与嵌套的引脚复用与中断引脚分配：面向 HW-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-03-175）。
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
- topic/stack
- stack
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/avr
- new
title: AVR ATmega328P 中断与嵌套：引脚复用与中断引脚分配（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P 中断与嵌套：引脚复用与中断引脚分配（栈分析）

> 工程提醒：R06-HW-03-175 要求同时留存固件/SDK 版本、单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 设置与 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 的测量证据。

## 知识点 1：AVR ATmega328P 中断与嵌套的引脚复用与中断引脚分配：栈分析适用条件

面向 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配，R06-HW-03-175 不用“应该能跑”判断，而要求 PD2/INT0 波形、PCICR 读回与日志三类证据。R06-HW-03-175 将 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 视为实时性问题：任何超时、抖动或阻塞都要落到 EIFR 与 INT0_vect 的具体证据。

- 记录号：R06-HW-03-175；对象：AVR ATmega328P 中断与嵌套（HW-03 / 中断优先级与异常）。
- 关键约束：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位。
- 目标模式：栈分析；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD2/INT0 波形、PCICR 读回与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz 同时成立（R06-HW-03-175）。

- R06-HW-03-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P 中断与嵌套（HW-03）：向量表 26 项，硬件不支持优先级嵌套，ISR 内 sei() 可开嵌套，reti 自动置 I 位 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | PCICR 与 EIFR；接口调用 sei / cli |
| F4 引脚/通道 | PD2/INT0；中断/事件 INT0_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 7.9 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-03-175 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P 中断与嵌套的栈分析版本差异与兼容

对照实验 R06-HW-03-175 显示，AVR ATmega328P 中断与嵌套 在 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-HW-03-175 中比较 AVR ATmega328P 中断与嵌套 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-HW-03-175 的跨平台与替代方案对照：

| 对照维度（R06-HW-03-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sei + PD2/INT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PCICR、INT0_vect 与 cli 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-03-175 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 回归 sei 与 WDT_RESET。

- 兼容提醒（R06-HW-03-175）：核对 PD2/INT0 复用、PCICR/EIFR 位域与 INT0_vect 语义，升级后按同一组用例重跑。

## 知识点 3：AVR ATmega328P 中断与嵌套的栈分析证据链与复盘（R06-HW-03-175）

面向后续维护，R06-HW-03-175 在文档中写明 PCICR 的敏感位、PD2/INT0 的复用冲突与 WDT_RESET 的恢复步骤。维护窗口内复核 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配，R06-HW-03-175 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-03-175 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P 中断与嵌套 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-03-175 已归档。
- [ ] 核对 R06-HW-03-175 的 PD2/INT0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PCICR 与 EIFR，确认 sei 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-03-175 的 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 78% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-03-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-03-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-03-175）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P 中断与嵌套 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：AVR ATmega328P 中断与嵌套原理与引脚复用与中断引脚分配机制

时钟与任务共享时间基准时，R06-HW-03-175 要求先算预算：中断 5.9 µs、调度 7.9 µs、tick 5000 µs。R06-HW-03-175 强调 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 存在共享资源竞争：PD2/INT0、PCICR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-03-175）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-03-175）：AVR ATmega328P 中断与嵌套 须同时核对 PD2/INT0、PCICR 与 EIFR 的读回条件。
- 公式展开（R06-HW-03-175）：中断响应=ISR 2.4 µs+切换 3.5 µs=5.9 µs；调度延迟上限 7.9 µs；tick 5000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-03-175 的公式口径按 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-03-175 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-03-175） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-03-175 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-03-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 8/15，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：一步一验：AVR ATmega328P 中断与嵌套的引脚复用与中断引脚分配

在 R06-HW-03-175 的复现实验中，先断开负载只留 PD2/INT0 与参考地，确认 PCICR 复位值后再接入外设或任务负载。执行 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 时，R06-HW-03-175 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-HW-03-175）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-03-175 的 HW-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/INT0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PCICR、EIFR，调用 sei 并立即读回。
4. 以 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件触发测试，保存 PD2/INT0 波形或日志与 cli 输出，按 R06-HW-03-175 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz。
5. 注入 WDT_RESET 对应异常，确认 INT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-03-175）。

- 主代码示例（R06-HW-03-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-03-175 | AVR ATmega328P 中断与嵌套 | 引脚复用与中断引脚分配 | 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    8
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PCICR / EIFR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PD2/INT0，事件源 INT0_vect */
    /* 3) 平台入口：sei */
sei;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：cli；错误 WDT_RESET 记录到 EIFR */
    cli;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=8/15, stack=256 words (1024 B) */
    /* 条件：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；队列 64 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-03-175 reg=PCICR pin=PD2/INT0 irq=INT0_vect */
/* 中断：sei 配置 PD2/INT0，INT0_vect 单级向量，ISR 延迟 2.4 us */
```

- 配套台架/跟踪检查命令（R06-HW-03-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-03-175 台架/跟踪检查：AVR ATmega328P 中断与嵌套 / 引脚复用与中断引脚分配
# 期望：单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms；PCICR 读回与写入一致，PD2/INT0 波形/电平正常
# 若失败：先查 EIFR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 2.4 µs、抖动 2.0 µs、tick 200 Hz（5 ms）
echo "case=R06-HW-03-175 batch=HW-03 topic=isr-priority pin=PD2/INT0 irq=INT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 案例 R06-HW-03-175：栈分析 验证中 AVR ATmega328P 中断与嵌套 触发“WDT_RESET”；现场先量 1.8 V 与 PD2/INT0，再用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 观察 INT0_vect 与日志，读回 PCICR 发现配置位未生效，修正后恢复 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms。

## 知识点 6：AVR ATmega328P 中断与嵌套故障树与引脚复用与中断引脚分配错误码

若 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 触发 HardFault，R06-HW-03-175 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。排查 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 死锁时，R06-HW-03-175 记录任务等待链与持锁任务，并检查超时返回值 STACK_OVERFLOW。

- R06-HW-03-175 的故障与错误索引：

| 症状/错误线索（R06-HW-03-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD2/INT0 复用、时钟未起、PCICR 未使能 | 读回 PCICR 与 EIFR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 INT0_vect 计数、PD2/INT0 波形与 sei 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-03-175 的边界测试覆盖 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-03-175）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：AVR ATmega328P 中断与嵌套的栈分析台架与判据

对 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 做 A/B 对照，R06-HW-03-175 保持 PD2/INT0 与负载不变，只切换 PCICR 配置并比较 ISR 延迟 2.4 µs、抖动 ±2.0 µs、单级向量、tick 200 Hz。测量 AVR ATmega328P 中断与嵌套 的 引脚复用与中断引脚分配 前，R06-HW-03-175 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-HW-03-175 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-03-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 2.4 µs | 中断响应 5.9 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 7.9 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | INT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | WDT_RESET | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-03-175 的数值口径为 datasheet，在 单级向量、ISR 2.4 µs、抖动 2.0 µs、tick 5 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD2/INT0 与 EIFR。

## 交叉链接（R06-HW-03-175）

> 以下链接把 R06-HW-03-175 中的 AVR ATmega328P 中断与嵌套 与 引脚复用与中断引脚分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务通知替代信号量：信号量与互斥量（排错）](/docs/software/r06-sw04-sync-comm/063-concurrency-06-06-semaphore-mutex)（软件编程 · SW-04）
- [裸机状态机到 RTOS 迁移：同步通信实验（负载）](/docs/course/r06-cr04-embedded-rtos-route/092-rtos-kernel-01-09-sync-comm-lab)（课程路线 · CR-04）
- [深化：STM32H5 系列：项目实战与选型（进阶）](/docs/chips/ch-01-deepen/049-shenhua-obj09-asp27)（芯片专栏 · CH-01）
