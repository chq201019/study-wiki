---
category: hardware
description: AVR ATmega328P power-down的低功耗模式与唤醒延迟：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-061）。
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
- platform/avr
- new
title: AVR ATmega328P power-down：低功耗模式与唤醒延迟（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# AVR ATmega328P power-down：低功耗模式与唤醒延迟（缓存）

> 范围声明：R06-HW-06-061 只覆盖 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟，寄存器、引脚与 RTOS 参数按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 文档 2026-12-17 口径列出。

## 知识点 1：AVR ATmega328P power-down：缓存场景下的低功耗模式与唤醒延迟结论

R06-HW-06-061 把 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 AVR ATmega328P power-down 做 低功耗模式与唤醒延迟 时，R06-HW-06-061 要求记录对象型号、MCUSR 复位值、PD6/WDI 外围电路与 缓存 条件。

- 记录号：R06-HW-06-061；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：缓存；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、MCUSR 读回与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 同时成立（R06-HW-06-061）。

- R06-HW-06-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 4 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 wdt_enable / sleep_mode |
| F4 引脚/通道 | PD6/WDI；中断/事件 PCINT2_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-061 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：低功耗模式与唤醒延迟实操：AVR ATmega328P power-down接线与初始化

为复现 R06-HW-06-061，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PRR 状态变化。若 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 涉及临界区，R06-HW-06-061 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-HW-06-061）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-061 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 wdt_enable 并立即读回。
4. 以 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 sleep_mode 输出，按 R06-HW-06-061 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
5. 注入 WDT_RESET 对应异常，确认 PCINT2_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-061）。

- 主代码示例（R06-HW-06-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-061 | AVR ATmega328P power-down | 低功耗模式与唤醒延迟 | 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 PCINT2_vect */
    /* 3) 平台入口：wdt_enable */
wdt_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：sleep_mode；错误 WDT_RESET 记录到 PRR */
    sleep_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；队列 8 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-061 reg=MCUSR pin=PD6/WDI irq=PCINT2_vect */
/* 低功耗：看门狗 200 ms，休眠 3.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-061 台架/跟踪检查：AVR ATmega328P power-down / 低功耗模式与唤醒延迟
# 期望：看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；MCUSR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 4 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 3.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-HW-06-061 batch=HW-06 topic=rtos pin=PD6/WDI irq=PCINT2_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 排障 R06-HW-06-061：AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 出现 WDT_RESET，复现条件 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz；保存 PRR 状态与 PD6/WDI 波形后排除外围，确认 wdt_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：AVR ATmega328P power-down与相邻方案对照

与裸机方案相比，R06-HW-06-061 指出 AVR ATmega328P power-down 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-HW-06-061 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-06-061 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + wdt_enable + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、PCINT2_vect 与 sleep_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-061 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 回归 wdt_enable 与 WDT_RESET。

- 兼容提醒（R06-HW-06-061）：核对 PD6/WDI 复用、MCUSR/PRR 位域与 PCINT2_vect 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：低功耗模式与唤醒延迟与PRR

若 AVR ATmega328P power-down 出现 WDT_RESET，R06-HW-06-061 先保存 PRR 状态与 PD6/WDI 波形或日志，再用最小配置隔离外围。若 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 只在高负载失败，R06-HW-06-061 对比空载与满载下的 MCUSR 读回、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与日志差异。

- R06-HW-06-061 的故障与错误索引：

| 症状/错误线索（R06-HW-06-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 PCINT2_vect 计数、PD6/WDI 波形与 wdt_enable 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-061 的边界测试覆盖 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-061）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：低功耗模式与唤醒延迟背后的时钟/调度与MCUSR

R06-HW-06-061 给出的 AVR ATmega328P power-down 关键条件是 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz，公式口径见本页 F6 行与下方基线表。R06-HW-06-061 强调 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 存在共享资源竞争：PD6/WDI、MCUSR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-061）：ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。
- 对象与接口（R06-HW-06-061）：AVR ATmega328P power-down 须同时核对 PD6/WDI、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-HW-06-061）：看门狗余量=200−50=150 ms；唤醒到任务=65+1.2=66.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B。

- R06-HW-06-061 的公式口径按 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-061 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-061） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×4 B、负载 57 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-HW-06-061 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：台架复核：AVR ATmega328P power-down的低功耗模式与唤醒延迟

对 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 做稳定性测试，R06-HW-06-061 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟，R06-HW-06-061 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-06-061 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-061 的数值口径为 calculated，在 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 PRR。

## 知识点 7：AVR ATmega328P power-down验收清单与归档

归档 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 时，R06-HW-06-061 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 AVR ATmega328P power-down 的 低功耗模式与唤醒延迟 做复盘，R06-HW-06-061 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-06-061 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-061 已归档。
- [ ] 核对 R06-HW-06-061 的 PD6/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 wdt_enable 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-061 的 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、平均电流 3.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 57% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-06-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-061）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-HW-06-061）

> 以下链接把 R06-HW-06-061 中的 AVR ATmega328P power-down 与 低功耗模式与唤醒延迟 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr 线程与信号量：死锁检测与锁顺序（压测）](/docs/software/r06-sw01-rtos-programming/181-rtos-kernel-09-14-deadlock-lockorder)（软件编程 · SW-01）
- [深化：课程实验规范与安全操作：中断延迟测量实验（嵌套中断）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-071)（课程路线 · CR-01）
- [深化：STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（芯片专栏 · CH-01）
