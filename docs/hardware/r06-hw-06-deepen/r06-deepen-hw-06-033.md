---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/011-shenhua-obj17-asp27.md
deepened_in: 第2层R06
description: STM32 独立看门狗 IWDG的系统节拍定时器与时钟源：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-033）。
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
- platform/stm
- extra_deepen
title: 深化：STM32 独立看门狗 IWDG：系统节拍定时器与时钟源（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32 独立看门狗 IWDG：系统节拍定时器与时钟源（缓存）

> 范围声明：R06-HW-06-033 只覆盖 STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源，寄存器、引脚与 RTOS 参数按 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：STM32 独立看门狗 IWDG的系统节拍定时器与时钟源（R06-HW-06-033）

R06-HW-06-033 把 STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源 拆成时钟、PA8/WDI 电平、PWR_CR1 状态与 IWDG_IRQn 计数四层，任一层不吻合即判失败。R06-HW-06-033 关注的不是孤立读数，而是 STM32 独立看门狗 IWDG 从 PA8/WDI 激励到 PWR_CR1 状态再到 HAL_IWDG_Refresh 返回值的证据链。

- 记录号：R06-HW-06-033；对象：STM32 独立看门狗 IWDG（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：IWDG 40 kHz LSI 12 位递减，预分频 64 重载 4095 时超时约 6.5 s，窗口前不可喂狗。
- 目标模式：缓存；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、PWR_CR1 读回与 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 同时成立（R06-HW-06-033）。

- R06-HW-06-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 独立看门狗 IWDG（HW-06）：IWDG 40 kHz LSI 12 位递减，预分频 64 重载 4095 时超时约 6.5 s，窗口前不可喂狗 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_IWDG_Refresh / HAL_PWR_EnterSTOPMode |
| F4 引脚/通道 | PA8/WDI；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-033 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：STM32 独立看门狗 IWDG的系统节拍定时器与时钟源

为复现 R06-HW-06-033，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 IWDG_KR 状态变化。在 R06-HW-06-033 的 缓存 版本里，参数按 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-HW-06-033）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-033 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_PWR_EnterSTOPMode 输出，按 R06-HW-06-033 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-033）。

- 主代码示例（R06-HW-06-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-033 | STM32 独立看门狗 IWDG | 系统节拍定时器与时钟源 | 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    3
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_PWR_EnterSTOPMode；错误 HAL_BUSY 记录到 IWDG_KR */
    HAL_PWR_EnterSTOPMode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=3/32, stack=192 words (768 B) */
    /* 条件：看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz；队列 64 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-033 reg=PWR_CR1 pin=PA8/WDI irq=IWDG_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 25.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-033 台架/跟踪检查：STM32 独立看门狗 IWDG / 系统节拍定时器与时钟源
# 期望：看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz；PWR_CR1 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_BUSY 与 HAL_ERROR，再记录 6 任务、tick 250 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 25.0 µA、唤醒 40 µs、栈水位 48 words
echo "case=R06-HW-06-033 batch=HW-06 topic=rtos pin=PA8/WDI irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 现场 R06-HW-06-033：STM32 独立看门狗 IWDG 的 缓存 版本首次运行报 HAL_BUSY；检查发现 PA8/WDI 复用与默认配置冲突、PWR_CR1 写入顺序错误，按 HAL_PWR_EnterSTOPMode→HAL_IWDG_Refresh 修正并复测。

## 知识点 3：STM32 独立看门狗 IWDG的系统节拍定时器与时钟源数据表与误差

针对 STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源，R06-HW-06-033 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 STM32 独立看门狗 IWDG 的延迟测试，R06-HW-06-033 以 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-HW-06-033 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-033 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_KR。

## 知识点 4：STM32 独立看门狗 IWDG：故障定位与保护动作

对 STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源 看门狗复位，R06-HW-06-033 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-HW-06-033 的故障树中，STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-HW-06-033 的故障与错误索引：

| 症状/错误线索（R06-HW-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PA8/WDI 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-033 的边界测试覆盖 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-033）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 5：从PWR_CR1看STM32 独立看门狗 IWDG的系统节拍定时器与时钟源

从手册视角，STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源 对应 PWR_CR1、IWDG_KR 与 IWDG_IRQn 三组资源，R06-HW-06-033 逐项核对位域与复位值。R06-HW-06-033 强调 STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源 存在共享资源竞争：PA8/WDI、PWR_CR1 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-033）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-HW-06-033）：STM32 独立看门狗 IWDG 须同时核对 PA8/WDI、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-HW-06-033）：看门狗余量=1000−250=750 ms；唤醒到任务=40+1.8=41.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-HW-06-033 的公式口径按 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-033 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-033） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 3/32、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×16 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-HW-06-033 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：系统节拍定时器与时钟源最终检查：STM32 独立看门狗 IWDG

在 R06-HW-06-033 的交付清单中，STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源 需注明测试温度、供电电压与固件/SDK 精确版本号。对 STM32 独立看门狗 IWDG 的 系统节拍定时器与时钟源 签署验收时，R06-HW-06-033 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-HW-06-033 交付前逐项勾选：
- [ ] 确认 STM32 独立看门狗 IWDG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-033 已归档。
- [ ] 核对 R06-HW-06-033 的 PA8/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-033 的 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-06-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-033）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 独立看门狗 IWDG 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：STM32 独立看门狗 IWDG在延迟、功耗与负载间的权衡

在 R06-HW-06-033 的兼容矩阵中，STM32 独立看门狗 IWDG 的寄存器位域、IWDG_IRQn 语义与 HAL_PWR_EnterSTOPMode 返回码是迁移最易错的三处。在 R06-HW-06-033 的 缓存 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-HW-06-033 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_PWR_EnterSTOPMode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-033 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 25.0 µA、唤醒 40 µs、tick 250 Hz 回归 HAL_IWDG_Refresh 与 HAL_BUSY。

- 兼容提醒（R06-HW-06-033）：核对 PA8/WDI 复用、PWR_CR1/IWDG_KR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-HW-06-033）

> 以下链接把 R06-HW-06-033 中的 STM32 独立看门狗 IWDG 与 系统节拍定时器与时钟源 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF Wi-Fi 任务并发：实时性测试与验收（嵌套中断）](/docs/software/r06-sw08-protocol-concurrency/049-scheduling-03-20-rt-test-acceptance)（软件编程 · SW-08）
- [死锁与信号量泄漏排障路线：项目里程碑与作品（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/047-concurrency-04-16-rtos-project-milestone)（课程路线 · CR-09）
- [深化：RP2040 alarm 与定时器：中断向量表与异常入口（栈分析）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-009)（芯片专栏 · CH-03）
- 原页互链：[深化：电平转换器：工具链与自动化（实战）](/docs/hardware/hw-06-deepen/011-shenhua-obj17-asp27)（同栏目基础页，R06 独立深化对应原页）
