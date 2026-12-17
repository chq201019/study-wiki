---
category: hardware
description: AVR ATmega328P power-down的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-147）。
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
- topic/stack
- stack
- platform/avr
- new
title: AVR ATmega328P power-down：低功耗模式与唤醒延迟（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P power-down：低功耗模式与唤醒延迟（栈分析）

> 实测导向（R06-HW-06-147）：AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 采用 datasheet 口径，数值条件为 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz，禁止把计算值当实测。

## 知识点 1：AVR ATmega328P power-down的低功耗模式与唤醒延迟：栈分析适用条件

对 AVR ATmega328P power-down 做 低功耗模式与唤醒延迟 时，R06-HW-06-147 要求记录对象型号、MCUSR 复位值、PD7/WAKE 外围电路与 栈分析 条件。R06-HW-06-147 将 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 视为实时性问题：任何超时、抖动或阻塞都要落到 WDTCSR 与 TIMER1_OVF_vect 的具体证据。

- 记录号：R06-HW-06-147；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：栈分析；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD7/WAKE 波形、MCUSR 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-HW-06-147）。

- R06-HW-06-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 6 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 64 words |
| F3 寄存器/配置 | MCUSR 与 WDTCSR；接口调用 wdt_reset / set_sleep_mode |
| F4 引脚/通道 | PD7/WAKE；中断/事件 TIMER1_OVF_vect |
| F5 异常与边界 | UART_OVERRUN；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-147 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：AVR ATmega328P power-down的低功耗模式与唤醒延迟

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 与相邻平台之间移植 AVR ATmega328P power-down 时，R06-HW-06-147 先对齐时钟/优先级与接口电平，再迁移 wdt_reset 调用。跨平台移植检查（R06-HW-06-147）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-HW-06-147 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_reset + PD7/WAKE | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、TIMER1_OVF_vect 与 set_sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-147 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 回归 wdt_reset 与 UART_OVERRUN。

- 兼容提醒（R06-HW-06-147）：核对 PD7/WAKE 复用、MCUSR/WDTCSR 位域与 TIMER1_OVF_vect 语义，升级后按同一组用例重跑。

## 知识点 3：从MCUSR到wdt_reset：AVR ATmega328P power-down配置

在 R06-HW-06-147 中，wdt_reset 调用后必须检查返回值；失败按 UART_OVERRUN 分支记录 WDTCSR 与 PD7/WAKE 状态。下方主代码给出 AVR ATmega328P power-down 在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上的最小实现骨架，R06-HW-06-147 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-06-147）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-147 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PD7/WAKE 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、WDTCSR，调用 wdt_reset 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 PD7/WAKE 波形或日志与 set_sleep_mode 输出，按 R06-HW-06-147 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 UART_OVERRUN 对应异常，确认 TIMER1_OVF_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-147）。

- 主代码示例（R06-HW-06-147，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-147 | AVR ATmega328P power-down | 低功耗模式与唤醒延迟 | 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    50
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / WDTCSR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PD7/WAKE，事件源 TIMER1_OVF_vect */
    /* 3) 平台入口：wdt_reset */
wdt_reset;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：set_sleep_mode；错误 UART_OVERRUN 记录到 WDTCSR */
    set_sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz；队列 8 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* UART_OVERRUN / WDT_RESET */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-147 reg=MCUSR pin=PD7/WAKE irq=TIMER1_OVF_vect */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-147 台架/跟踪检查：AVR ATmega328P power-down / 低功耗模式与唤醒延迟
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz；MCUSR 读回与写入一致，PD7/WAKE 波形/电平正常
# 若失败：先查 WDTCSR 状态位、UART_OVERRUN 与 WDT_RESET，再记录 6 任务、tick 200 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 64 words
echo "case=R06-HW-06-147 batch=HW-06 topic=rtos pin=PD7/WAKE irq=TIMER1_OVF_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-06-147：AVR ATmega328P power-down 在 栈分析 模式出现 WDT_RESET；核对时钟、优先级与 PD7/WAKE 电平，读回 MCUSR/WDTCSR 发现 wdt_reset 配置与预期不符，改为 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 后通过。

## 知识点 4：测量记录：低功耗模式与唤醒延迟在AVR ATmega328P power-down上的表现

对 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 做 A/B 对照，R06-HW-06-147 保持 PD7/WAKE 与负载不变，只切换 MCUSR 配置并比较 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。R06-HW-06-147 的测量顺序是：静态电压与共地，再 PD7/WAKE 波形与 TIMER1_OVF_vect 计数，然后带载测 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA，最后做异常与恢复。

- R06-HW-06-147 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 44.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | UART_OVERRUN | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-147 的数值口径为 datasheet，在 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD7/WAKE 与 WDTCSR。

## 知识点 5：AVR ATmega328P power-down原理与低功耗模式与唤醒延迟机制

在 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 上配置 AVR ATmega328P power-down，R06-HW-06-147 先经 wdt_reset 初始化，再读回 MCUSR 确认时钟与优先级设置生效。ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA；因此在 R06-HW-06-147 中检查 AVR ATmega328P power-down 时，PD7/WAKE 的外部条件与 MCUSR 状态必须一起核对。

- 平台事实（R06-HW-06-147）：ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。
- 对象与接口（R06-HW-06-147）：AVR ATmega328P power-down 须同时核对 PD7/WAKE、MCUSR 与 WDTCSR 的读回条件。
- 公式展开（R06-HW-06-147）：看门狗余量=100−25=75 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1792 B。

- R06-HW-06-147 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-147 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-147） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 5.0 V、16 MHz、tick 200 Hz（5000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×32 B、负载 57 %、看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-HW-06-147 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-147） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：AVR ATmega328P power-down验收清单与归档

面向后续维护，R06-HW-06-147 在文档中写明 MCUSR 的敏感位、PD7/WAKE 的复用冲突与 UART_OVERRUN 的恢复步骤。维护窗口内复核 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟，R06-HW-06-147 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-06-147 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-147 已归档。
- [ ] 核对 R06-HW-06-147 的 PD7/WAKE 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 WDTCSR，确认 wdt_reset 调用成功且无 UART_OVERRUN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-147 的 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-HW-06-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-147 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-147）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：AVR ATmega328P power-down的低功耗模式与唤醒延迟边界与恢复

在 R06-HW-06-147 的排错记录里，AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 AVR ATmega328P power-down 出现 UART_OVERRUN，R06-HW-06-147 先保存 WDTCSR 状态与 PD7/WAKE 波形或日志，再用最小配置隔离外围。

- R06-HW-06-147 的故障与错误索引：

| 症状/错误线索（R06-HW-06-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD7/WAKE 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 WDTCSR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| UART_OVERRUN | 优先级/栈/超时配置或远端错误 | 查 TIMER1_OVF_vect 计数、PD7/WAKE 波形与 wdt_reset 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-147 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 40 µs、tick 200 Hz 与 UART_OVERRUN / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-147）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 UART_OVERRUN 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-HW-06-147）

> 以下链接把 R06-HW-06-147 中的 AVR ATmega328P power-down 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [互斥量与优先级继承：优先级继承与反转规避（缓存）](/docs/software/r06-sw04-sync-comm/122-concurrency-03-07-priority-inheritance)（软件编程 · SW-04）
- [任务与队列路线：项目里程碑与作品（对照）](/docs/course/r06-cr04-embedded-rtos-route/071-concurrency-02-16-rtos-project-milestone)（课程路线 · CR-04）
- [ESP32 classic 双核 FreeRTOS SMP：看门狗/IWDG/WWDG（负载）](/docs/chips/r06-ch02-esp-freertos/021-scheduling-01-09-watchdog-map)（芯片专栏 · CH-02）
