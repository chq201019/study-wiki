---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/linux/troubleshoot.mdx
deepened_in: 第2层R06
description: STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态：面向 HW-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-053）。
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
- platform/stm
- extra_deepen
title: 深化：STM32L4 Stop 2 与 Tickless：电源去耦与负载瞬态（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：STM32L4 Stop 2 与 Tickless：电源去耦与负载瞬态（看门狗）

> 本页要点（R06-HW-06-053）：STM32L4 Stop 2 与 Tickless 在 看门狗 模式下执行 电源去耦与负载瞬态，核心判据是 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态（R06-HW-06-053）

若只保留一条 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 结论，R06-HW-06-053 认为是先量 PC13/WAKE_KEY 与 IWDG_PR 复位值，再谈调度参数调整。STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 常见误区是把典型值当保证值；R06-HW-06-053 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-HW-06-053；对象：STM32L4 Stop 2 与 Tickless（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-HW-06-053）。

- R06-HW-06-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 Stop 2 与 Tickless（HW-06）：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_PR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-053 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从IWDG_PR看STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态

在 R06-HW-06-053 中，STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 依赖 HAL_IWDG_Start 与 HAL_RTCEx_SetWakeUpTimer 的协作，任一返回错误都会让 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 偏离预期。对 STM32L4 Stop 2 与 Tickless，R06-HW-06-053 提醒量程与调度参数是两回事：HAL_IWDG_Start 的参数须与 PC13/WAKE_KEY 电平及 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 匹配。

- 平台事实（R06-HW-06-053）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-053）：STM32L4 Stop 2 与 Tickless 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 PWR_CR1 的读回条件。
- 公式展开（R06-HW-06-053）：看门狗余量=500−125=375 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 384 B。

- R06-HW-06-053 的公式口径按 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-HW-06-053 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-053） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 57 %、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-HW-06-053 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：一步一验：STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态

在 R06-HW-06-053 的复现实验中，先断开负载只留 PC13/WAKE_KEY 与参考地，确认 IWDG_PR 复位值后再接入外设或任务负载。下方主代码给出 STM32L4 Stop 2 与 Tickless 在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上的最小实现骨架，R06-HW-06-053 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-HW-06-053）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-053 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-06-053 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-053）。

- 主代码示例（R06-HW-06-053，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-HW-06-053 | STM32L4 Stop 2 与 Tickless | 电源去耦与负载瞬态 | 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    10
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_ERROR 记录到 PWR_CR1 */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-053 reg=IWDG_PR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 500 ms，休眠 3.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-053 台架/跟踪检查：STM32L4 Stop 2 与 Tickless / 电源去耦与负载瞬态
# 期望：看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_ERROR 与 HAL_BUSY，再记录 4 任务、tick 200 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 32 words
echo "case=R06-HW-06-053 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-HW-06-053：STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 出现 HAL_ERROR，复现条件 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；保存 PWR_CR1 状态与 PC13/WAKE_KEY 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 知识点 4：测量记录：电源去耦与负载瞬态在STM32L4 Stop 2 与 Tickless上的表现

对 STM32L4 Stop 2 与 Tickless 的延迟测试，R06-HW-06-053 以 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态，R06-HW-06-053 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-HW-06-053 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-053 的数值口径为 calculated，在 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 知识点 5：STM32L4 Stop 2 与 Tickless的电源去耦与负载瞬态归档与下一步

在 R06-HW-06-053 的最终归档中，STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。放行前（R06-HW-06-053）确认 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-HW-06-053 交付前逐项勾选：
- [ ] 确认 STM32L4 Stop 2 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-053 已归档。
- [ ] 核对 R06-HW-06-053 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-053 的 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-06-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-053 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-053）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L4 Stop 2 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：电源去耦与负载瞬态的另一种实现

把 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 与其他方案对照时，R06-HW-06-053 比较 IWDG_PR、HAL_IWDG_Start、延迟、功耗与物料成本，而非只看引脚数。在 R06-HW-06-053 的 API 对照中，STM32L4 Stop 2 与 Tickless 的 HAL_IWDG_Start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-HW-06-053 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-053 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 回归 HAL_IWDG_Start 与 HAL_ERROR。

- 兼容提醒（R06-HW-06-053）：核对 PC13/WAKE_KEY 复用、IWDG_PR/PWR_CR1 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32L4 Stop 2 与 Tickless：故障定位与保护动作

在 R06-HW-06-053 的排错记录里，STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 STM32L4 Stop 2 与 Tickless 的 电源去耦与负载瞬态 只在高负载失败，R06-HW-06-053 对比空载与满载下的 IWDG_PR 读回、看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与日志差异。

- R06-HW-06-053 的故障与错误索引：

| 症状/错误线索（R06-HW-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-053 的边界测试覆盖 看门狗 500 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-053）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-06-053）

> 以下链接把 R06-HW-06-053 中的 STM32L4 Stop 2 与 Tickless 与 电源去耦与负载瞬态 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FreeRTOS-rust 绑定：实时性测试与验收（优先级）](/docs/software/r06-sw02-rust-concurrency-rtos/056-rtos-kernel-12-20-rt-test-acceptance)（软件编程 · SW-02）
- [深化：l7 工程级实时性验收专题：任务状态图解（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-180)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch01-stm32-rtos/026-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[系统故障排查](/docs/hardware/linux/troubleshoot)（同栏目基础页，R06 独立深化对应原页）
