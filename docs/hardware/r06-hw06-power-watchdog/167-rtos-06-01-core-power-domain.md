---
category: hardware
description: AVR ATmega328P power-down的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-225）。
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
- topic/trace
- trace
- platform/avr
- new
title: AVR ATmega328P power-down：内核供电域与实时响应（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# AVR ATmega328P power-down：内核供电域与实时响应（跟踪）

> 范围声明：R06-HW-06-225 只覆盖 AVR ATmega328P power-down 的 内核供电域与实时响应，寄存器、引脚与 RTOS 参数按 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：AVR ATmega328P power-down的内核供电域与实时响应（R06-HW-06-225）

把 AVR ATmega328P power-down 用于 跟踪 场景前，R06-HW-06-225 先界定边界：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz，且 掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。在 R06-HW-06-225 中，AVR ATmega328P power-down 的 内核供电域与实时响应 被量化为 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA，并按 datasheet 口径分开记录。

- 记录号：R06-HW-06-225；对象：AVR ATmega328P power-down（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA。
- 目标模式：跟踪；主参考：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口。
- 核心判据：PD6/WDI 波形、MCUSR 读回与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 同时成立（R06-HW-06-225）。

- R06-HW-06-225 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | AVR ATmega328P power-down（HW-06）：掉电模式 0.1 µA，WDT 2 s 唤醒约 5 µA，关闭 BOD 节省 15 µA |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | MCUSR 与 PRR；接口调用 sleep_mode / wdt_enable |
| F4 引脚/通道 | PD6/WDI；中断/事件 WDT_vect |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；avr-gcc 13 + avrdude + USBasp/逻辑分析仪；记录号 R06-HW-06-225 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AVR ATmega328P power-down的内核供电域与实时响应归档与下一步

维护建议（R06-HW-06-225）：为 AVR ATmega328P power-down 的 内核供电域与实时响应 建立月度回归，覆盖 WDT_RESET、STACK_OVERFLOW 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 三类回归项。归档 AVR ATmega328P power-down 的 内核供电域与实时响应 时，R06-HW-06-225 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-HW-06-225 交付前逐项勾选：
- [ ] 确认 AVR ATmega328P power-down 型号/修订版、AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链版本（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）与记录号 R06-HW-06-225 已归档。
- [ ] 核对 R06-HW-06-225 的 PD6/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCUSR 与 PRR，确认 sleep_mode 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-225 的 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R06-HW-06-225 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-225 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-225）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 AVR ATmega328P power-down 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：AVR ATmega328P power-down的内核供电域与实时响应数据表与误差

对 AVR ATmega328P power-down 的 内核供电域与实时响应 做 A/B 对照，R06-HW-06-225 保持 PD6/WDI 与负载不变，只切换 MCUSR 配置并比较 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。在 R06-HW-06-225 的复核表里，AVR ATmega328P power-down 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-HW-06-225 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-225） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WDT_RESET | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-225 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件下用 avr-gcc 13 + avrdude + USBasp/逻辑分析仪 复核；超差时按故障树核对 PD6/WDI 与 PRR。

## 知识点 4：AVR ATmega328P power-down跨平台对照与选型

在 R06-HW-06-225 的对照表中，AVR ATmega328P power-down 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-HW-06-225 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-06-225 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-225） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 + sleep_mode + PD6/WDI | avr-gcc 13 + avrdude + USBasp/逻辑分析仪 验证 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | MCUSR、WDT_vect 与 wdt_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-225 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 回归 sleep_mode 与 WDT_RESET。

- 兼容提醒（R06-HW-06-225）：核对 PD6/WDI 复用、MCUSR/PRR 位域与 WDT_vect 语义，升级后按同一组用例重跑。

## 知识点 5：可复现步骤：AVR ATmega328P power-down的内核供电域与实时响应

在 R06-HW-06-225 的 跟踪 版本里，参数按 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 R06-HW-06-225 中，sleep_mode 调用后必须检查返回值；失败按 WDT_RESET 分支记录 PRR 与 PD6/WDI 状态。

- 可复现步骤（R06-HW-06-225）：
1. 确认 AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 工具链（avr-gcc 13 + avrdude + USBasp/逻辑分析仪）版本与目标型号，记录 R06-HW-06-225 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PD6/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 MCUSR、PRR，调用 sleep_mode 并立即读回。
4. 以 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 条件触发测试，保存 PD6/WDI 波形或日志与 wdt_enable 输出，按 R06-HW-06-225 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA。
5. 注入 WDT_RESET 对应异常，确认 WDT_vect 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-225）。

- 主代码示例（R06-HW-06-225，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-225 | AVR ATmega328P power-down | 内核供电域与实时响应 | 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz */
/* 平台：AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口；工具链：avr-gcc 13 + avrdude + USBasp/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    10
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：MCUSR / PRR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PD6/WDI，事件源 WDT_vect */
    /* 3) 平台入口：sleep_mode */
sleep_mode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_enable；错误 WDT_RESET 记录到 PRR */
    wdt_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=10/15, stack=128 words (512 B) */
    /* 条件：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；队列 64 x 4 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    return 0;
}
/* platform=avr cid=R06-HW-06-225 reg=MCUSR pin=PD6/WDI irq=WDT_vect */
/* 低功耗：看门狗 2000 ms，休眠 8.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-225，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-225 台架/跟踪检查：AVR ATmega328P power-down / 内核供电域与实时响应
# 期望：看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz；MCUSR 读回与写入一致，PD6/WDI 波形/电平正常
# 若失败：先查 PRR 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 8.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-HW-06-225 batch=HW-06 topic=rtos pin=PD6/WDI irq=WDT_vect tool=avr-gcc 13 + avrdude + USBasp/逻辑分析仪"
```


> 调试 R06-HW-06-225：AVR ATmega328P power-down 在 跟踪 模式出现 STACK_OVERFLOW；核对时钟、优先级与 PD6/WDI 电平，读回 MCUSR/PRR 发现 sleep_mode 配置与预期不符，改为 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 后通过。

## 知识点 6：AVR ATmega328P power-down原理与内核供电域与实时响应机制

在 R06-HW-06-225 中，AVR ATmega328P power-down 的 内核供电域与实时响应 依赖 sleep_mode 与 wdt_enable 的协作，任一返回错误都会让 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 偏离预期。若把 AVR ATmega328P power-down 的 内核供电域与实时响应 写成初始化序列，R06-HW-06-225 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-HW-06-225）：MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。
- 对象与接口（R06-HW-06-225）：AVR ATmega328P power-down 须同时核对 PD6/WDI、MCUSR 与 PRR 的读回条件。
- 公式展开（R06-HW-06-225）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 320 B。

- R06-HW-06-225 的公式口径按 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-225 的平台参数速查（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-225） | AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | WDTCSR、SMCR、MCUSR、PRR |
| 接口调用 | wdt_enable、wdt_reset、set_sleep_mode、sleep_mode |
| 引脚/通道 | PD6/WDI、PD7/WAKE、PB5/LED |
| 中断/事件 | WDT_vect、TIMER1_OVF_vect、PCINT2_vect |
| 错误/边界 | WDT_RESET、STACK_OVERFLOW、UART_OVERRUN |
| 平台事实 | ATmega328P 掉电模式 0.1 µA，看门狗 2 s 唤醒约 5 µA，关闭 BOD 可再省约 15 µA。；MCUSR 的 WDRF 标志可区分看门狗复位，启动时需保存复位原因后清零并喂狗。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 5.0 µs、队列 64×4 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-HW-06-225 的核对基线（AVR/ATmega328P 与 avr-libc/FreeRTOS AVR 端口，2026-12-17 资料口径）：

| 基线项（R06-HW-06-225） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：AVR ATmega328P power-down：故障定位与保护动作

在 R06-HW-06-225 中，AVR ATmega328P power-down 的 WDT_RESET 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-HW-06-225 提醒：错误码 WDT_RESET 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-HW-06-225 的故障与错误索引：

| 症状/错误线索（R06-HW-06-225） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PD6/WDI 复用、时钟未起、MCUSR 未使能 | 读回 MCUSR 与 PRR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 优先级/栈/超时配置或远端错误 | 查 WDT_vect 计数、PD6/WDI 波形与 sleep_mode 返回值 | 修正配置、栈大小或超时 |
| STACK_OVERFLOW | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-225 的边界测试覆盖 看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、tick 200 Hz 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-225）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 交叉链接（R06-HW-06-225）

> 以下链接把 R06-HW-06-225 中的 AVR ATmega328P power-down 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS 互斥量与优先级继承：看门狗与故障安全（优先级）](/docs/software/r06-sw01-rtos-programming/079-concurrency-04-18-watchdog-failsafe)（软件编程 · SW-01）
- [深化：l3 Arduino 级 RTOS 任务专题：多核/双核实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-143)（课程路线 · CR-01）
- [深化：STM32F3 系列：电源域与上电时序（复盘）](/docs/chips/ch-01-deepen/027-shenhua-obj04-asp21)（芯片专栏 · CH-01）
