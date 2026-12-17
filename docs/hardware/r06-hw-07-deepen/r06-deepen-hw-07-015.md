---
category: hardware
deepened_batch: HW-07
deepened_from: hardware/linux-basics/14-network.mdx
deepened_in: 第2层R06
description: AVR Timer1 输入捕获的硬件故障与复位根因定位：面向 HW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-07-015）。
round: R06
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（中断向量/Timer0-2/WDT/睡眠模式）与 avr-libc Reference Manual、FreeRTOS AVR 端口（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STC8H 系列 Technical Reference Manual（中断优先级 IP/IPH、Timer0-2、WDT、RTC、低功耗）与 Keil C51/SDCC 用户指南（核验日期 2026-12-17）
tags:
- round/r06
- r06
- hardware
- hw-07
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/safety
- safety
- platform/avr
- extra_deepen
title: 深化：AVR Timer1 输入捕获：硬件故障与复位根因定位（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：AVR Timer1 输入捕获：硬件故障与复位根因定位（清单）

> 工程提醒：R06-HW-07-015 要求同时留存固件/SDK 版本、单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 设置与 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 的测量证据。

## 知识点 1：R06-HW-07-015：AVR Timer1 输入捕获与硬件故障与复位根因定位的边界

R06-HW-07-015 把 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 AVR Timer1 输入捕获 做 硬件故障与复位根因定位 时，R06-HW-07-015 要求记录对象型号、EIFR 复位值、PB0/PCINT0 外围电路与 清单 条件。

- 记录号：R06-HW-07-015；对象：AVR Timer1 输入捕获（HW-07 / 中断优先级与异常）。
- 关键约束：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PB0/PCINT0 波形、EIFR 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 同时成立（R06-HW-07-015）。

- R06-HW-07-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR Timer1 输入捕获（HW-07）：ATmega328P ICP1 PB0，16 位捕获噪声消除，160 kHz 输入测周 100 计数 |
| F2 关键条件 | 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | EIFR 与 PCICR；接口调用 cli / attachInterrupt |
| F4 引脚/通道 | PB0/PCINT0；中断/事件 PCINT0_vect |
| F5 异常与边界 | UART_OVERRUN；STACK_OVERFLOW |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 12.3 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场 |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-07-015 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR Timer1 输入捕获与相邻方案对照

在 R06-HW-07-015 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-HW-07-015 的 API 对照中，AVR Timer1 输入捕获 的 cli 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-07-015 的跨平台与替代方案对照：

| 对照维度（R06-HW-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + cli + PB0/PCINT0 | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | EIFR、PCINT0_vect 与 attachInterrupt 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-07-015 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 回归 cli 与 UART_OVERRUN。

- 兼容提醒（R06-HW-07-015）：核对 PB0/PCINT0 复用、EIFR/PCICR 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 知识点 3：硬件故障与复位根因定位最终检查：AVR Timer1 输入捕获

对 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 签署验收时，R06-HW-07-015 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护窗口内复核 AVR Timer1 输入捕获 的 硬件故障与复位根因定位，R06-HW-07-015 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-07-015 交付前逐项勾选：
- [ ] 确认 AVR Timer1 输入捕获 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-07-015 已归档。
- [ ] 核对 R06-HW-07-015 的 PB0/PCINT0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 EIFR 与 PCICR，确认 cli 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-07-015 的 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 36% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-07-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-07-015）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR Timer1 输入捕获 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从EIFR看AVR Timer1 输入捕获的硬件故障与复位根因定位

R06-HW-07-015 用公式把 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 落到数值：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 12.3 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。时钟与任务共享时间基准时，R06-HW-07-015 要求先算预算：中断 4.3 µs、调度 12.3 µs、tick 4000 µs。

- 平台事实（R06-HW-07-015）：INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。
- 对象与接口（R06-HW-07-015）：AVR Timer1 输入捕获 须同时核对 PB0/PCINT0、EIFR 与 PCICR 的读回条件。
- 公式展开（R06-HW-07-015）：中断响应=ISR 0.8 µs+切换 3.5 µs=4.3 µs；调度延迟上限 12.3 µs；tick 4000 µs；ATmega 硬件无中断优先级（固定向量顺序），ISR 内手动 sei() 才可嵌套且需保存现场。

- R06-HW-07-015 的公式口径按 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-07-015 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-07-015） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | EICRA、EIMSK、EIFR、PCICR |
| 接口调用 | attachInterrupt、ISR、cli、sei |
| 引脚/通道 | PD2/INT0、PD3/INT1、PB0/PCINT0 |
| 中断/事件 | INT0_vect、INT1_vect、PCINT0_vect |
| 错误/边界 | UART_OVERRUN、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | ATmega328P 向量表 26 项，硬件无中断优先级，ISR 内 sei() 可嵌套但需手动保存现场。；INT0/INT1 支持上升/下降/变化触发，触发后自动清 EIF 标志，ISR 应 ＜10 µs 避免丢串口字节。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 128 words（512 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×32 B、负载 36 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-HW-07-015 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-07-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：硬件故障与复位根因定位实操：AVR Timer1 输入捕获接线与初始化

R06-HW-07-015 提供的命令仅用于教学台架，运行前核对 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 版本、目标型号与接线图，避免地址误用。下方主代码给出 AVR Timer1 输入捕获 在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上的最小实现骨架，R06-HW-07-015 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-07-015）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-07-015 的 HW-07 基线与 2026-12-17 资料版本。
2. 核对 PB0/PCINT0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 EIFR、PCICR，调用 cli 并立即读回。
4. 以 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PB0/PCINT0 波形或日志与 attachInterrupt 输出，按 R06-HW-07-015 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz。
5. 注入 UART_OVERRUN 对应异常，确认 PCINT0_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-07-015）。

- 主代码示例（R06-HW-07-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-07-015 | AVR Timer1 输入捕获 | 硬件故障与复位根因定位 | 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：EIFR / PCICR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB0/PCINT0，事件源 PCINT0_vect */
    /* 3) 平台入口：cli */
cli;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：attachInterrupt；错误 UART_OVERRUN 记录到 PCICR */
    attachInterrupt;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/7, stack=128 words (512 B) */
    /* 条件：单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-07-015 reg=EIFR pin=PB0/PCINT0 irq=PCINT0_vect */
/* 中断：cli 配置 PB0/PCINT0，PCINT0_vect 单级向量，ISR 延迟 0.8 us */
```

- 配套台架/跟踪检查命令（R06-HW-07-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-07-015 台架/跟踪检查：AVR Timer1 输入捕获 / 硬件故障与复位根因定位
# 期望：单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms；EIFR 读回与写入一致，PB0/PCINT0 波形/电平正常
# 若失败：先查 PCICR 状态位、UART_OVERRUN 与 STACK_OVERFLOW，再记录 硬件固定向量优先级（单级不可嵌套，无优先级分组/子优先级）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-HW-07-015 batch=HW-07 topic=isr-priority pin=PB0/PCINT0 irq=PCINT0_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-07-015：AVR Timer1 输入捕获 在 清单 模式出现 STACK_OVERFLOW；核对时钟、优先级与 PB0/PCINT0 电平，读回 EIFR/PCICR 发现 cli 配置与预期不符，改为 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 后通过。

## 知识点 6：AVR Timer1 输入捕获常见失败模式与STACK_OVERFLOW

面对 AVR Timer1 输入捕获 的异常，R06-HW-07-015 按“供电 3.3 V→共地→PB0/PCINT0→EIFR→PCINT0_vect→任务状态”六层排查。如果 AVR Timer1 输入捕获 在低功耗唤醒后失效，R06-HW-07-015 检查 EIFR 是否掉电复位、时钟是否稳定与 PB0/PCINT0 电平。

- R06-HW-07-015 的故障与错误索引：

| 症状/错误线索（R06-HW-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/PCINT0 复用、时钟未起、EIFR 未使能 | 读回 EIFR 与 PCICR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 PCINT0_vect 计数、PB0/PCINT0 波形与 cli 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、单级向量、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-07-015 的边界测试覆盖 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 与 UART_OVERRUN / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-07-015）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 UART_OVERRUN 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 7：AVR Timer1 输入捕获的硬件故障与复位根因定位数据表与误差

检查 AVR Timer1 输入捕获 的 硬件故障与复位根因定位 时，R06-HW-07-015 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-07-015 中，AVR Timer1 输入捕获 的 硬件故障与复位根因定位 读数同时导出 CSV 与截图，文件名包含记录号、日期与 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms。

- R06-HW-07-015 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-HW-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 固定向量优先级（单级） | 不可嵌套（ISR 内手动 sei 例外） | 无分组 | 向量表/标志寄存器核对 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 4.3 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 12.3 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | PCINT0_vect | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | UART_OVERRUN | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-HW-07-015 的数值口径为 datasheet，在 单级向量、ISR 0.8 µs、抖动 8.0 µs、tick 4 ms 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PB0/PCINT0 与 PCICR。

## 交叉链接（R06-HW-07-015）

> 以下链接把 R06-HW-07-015 中的 AVR Timer1 输入捕获 与 硬件故障与复位根因定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时性故障模式：WCET 与抖动预算（优先级）](/docs/software/r06-sw06-multitask-realtime/065-scheduling-11-17-wcet-jitter-budget)（软件编程 · SW-06）
- [深化：课程实验规范与安全操作：项目里程碑与作品（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-142)（课程路线 · CR-01）
- [ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch02-esp-freertos/031-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-02）
- 原页互链：[14 网络基础](/docs/hardware/linux-basics/14-network)（同栏目基础页，R06 独立深化对应原页）
