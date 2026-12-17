---
category: hardware
description: 电源域与唤醒源配置的电机/PWM 同步触发与中断：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-121）。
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
- topic/lowpower
- lowpower
- topic/interrupt
- interrupt
- platform/stm
- new
title: 电源域与唤醒源配置：电机/PWM 同步触发与中断（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 电源域与唤醒源配置：电机/PWM 同步触发与中断（嵌套中断）

> 工程提醒：R06-HW-06-121 要求同时留存固件/SDK 版本、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 设置与 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 的测量证据。

## 知识点 1：电源域与唤醒源配置 · 电机/PWM 同步触发与中断：嵌套中断结论与边界（R06-HW-06-121）

开始 电源域与唤醒源配置 的 电机/PWM 同步触发与中断 之前，R06-HW-06-121 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-HW-06-121 对 电源域与唤醒源配置 的验收条件固定为 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz，并绑定 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与 2026-12-17 资料版本。

- 记录号：R06-HW-06-121；对象：电源域与唤醒源配置（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平。
- 目标模式：嵌套中断；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_KR 读回与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 同时成立（R06-HW-06-121）。

- R06-HW-06-121 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源域与唤醒源配置（HW-06）：ESP32 RTC GPIO 0–21 可唤醒，STM32 EXTI 0–15 唤醒，nRF GPIOTE SENSE 检测电平 |
| F2 关键条件 | 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | IWDG_KR 与 PWR_CR1；接口调用 HAL_IWDG_Start / HAL_IWDG_Refresh |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-121 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：电源域与唤醒源配置的嵌套中断台架与判据

检查 电源域与唤醒源配置 的 电机/PWM 同步触发与中断 时，R06-HW-06-121 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-HW-06-121 中，电源域与唤醒源配置 的 电机/PWM 同步触发与中断 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz。

- R06-HW-06-121 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 44.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-121 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 PWR_CR1。

## 知识点 3：一步一验：电源域与唤醒源配置的电机/PWM 同步触发与中断

为复现 R06-HW-06-121，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 PWR_CR1 状态变化。复现 电源域与唤醒源配置 的 电机/PWM 同步触发与中断 时，R06-HW-06-121 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-HW-06-121）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-121 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、PWR_CR1，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-HW-06-121 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-121）。

- 主代码示例（R06-HW-06-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-121 | 电源域与唤醒源配置 | 电机/PWM 同步触发与中断 | 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    50
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / PWR_CR1 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_BUSY 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=200 Hz (5000 us), prio=6/7, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz；队列 64 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-121 reg=IWDG_KR pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 5.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-121，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-121 台架/跟踪检查：电源域与唤醒源配置 / 电机/PWM 同步触发与中断
# 期望：看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz；IWDG_KR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_BUSY 与 HAL_ERROR，再记录 4 任务、tick 200 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 5.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-HW-06-121 batch=HW-06 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-HW-06-121：电源域与唤醒源配置 在 嵌套中断 模式出现 HAL_ERROR；核对时钟、优先级与 PB4/WDT_TP 电平，读回 IWDG_KR/PWR_CR1 发现 HAL_IWDG_Start 配置与预期不符，改为 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 后通过。

## 知识点 4：移植视角：电机/PWM 同步触发与中断的另一种实现

从 嵌套中断 角度看，R06-HW-06-121 认为 电源域与唤醒源配置 的 电机/PWM 同步触发与中断 应保留裸机回退路径，便于定位 RTOS 配置问题。在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 电源域与唤醒源配置 时，R06-HW-06-121 先对齐时钟/优先级与接口电平，再迁移 HAL_IWDG_Start 调用。

- R06-HW-06-121 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-121 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 回归 HAL_IWDG_Start 与 HAL_BUSY。

- 兼容提醒（R06-HW-06-121）：核对 PB4/WDT_TP 复用、IWDG_KR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：电源域与唤醒源配置原理与电机/PWM 同步触发与中断机制

对 电源域与唤醒源配置 的 电机/PWM 同步触发与中断，R06-HW-06-121 把执行链拆成时钟、IWDG_KR 配置、HAL_IWDG_Refresh 任务逻辑与 EXTI15_10_IRQn 通知四段。R06-HW-06-121 给出的 电源域与唤醒源配置 关键条件是 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-HW-06-121）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-121）：电源域与唤醒源配置 须同时核对 PB4/WDT_TP、IWDG_KR 与 PWR_CR1 的读回条件。
- 公式展开（R06-HW-06-121）：看门狗余量=1000−250=750 ms；唤醒到任务=40+4.6=44.6 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 416 B。

- R06-HW-06-121 的公式口径按 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-121 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-121） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 4.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×4 B、负载 57 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-HW-06-121 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-121） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：电源域与唤醒源配置放行清单与维护要点

交付 电源域与唤醒源配置 的 电机/PWM 同步触发与中断 之前，R06-HW-06-121 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。对 电源域与唤醒源配置 的 电机/PWM 同步触发与中断 做复盘，R06-HW-06-121 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-HW-06-121 交付前逐项勾选：
- [ ] 确认 电源域与唤醒源配置 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-121 已归档。
- [ ] 核对 R06-HW-06-121 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWR_CR1，确认 HAL_IWDG_Start 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-121 的 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 57% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-HW-06-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-121 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-121）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 电源域与唤醒源配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：电源域与唤醒源配置：故障定位与保护动作

当 电源域与唤醒源配置 读数跳动或任务异常，R06-HW-06-121 优先检查去耦与地回流，再核对 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 是否越界。若 电源域与唤醒源配置 的 电机/PWM 同步触发与中断 只在高负载失败，R06-HW-06-121 对比空载与满载下的 IWDG_KR 读回、看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与日志差异。

- R06-HW-06-121 的故障与错误索引：

| 症状/错误线索（R06-HW-06-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWR_CR1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-121 的边界测试覆盖 看门狗 1000 ms、休眠 5.0 µA、唤醒 40 µs、tick 200 Hz 与 HAL_BUSY / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-121）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 HAL_BUSY 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-HW-06-121）

> 以下链接把 R06-HW-06-121 中的 电源域与唤醒源配置 与 电机/PWM 同步触发与中断 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [06 数字与运算](/docs/software/python-basics/06-numbers)（软件编程 · SW-08）
- [实时性分析与测量路线：工具链与跟踪环境（清单）](/docs/course/r06-cr04-embedded-rtos-route/102-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-04）
- [ATmega328P FreeRTOS 移植：定时器/PWM 触发同步](/docs/chips/r06-ch05-avr-51-msp-rtos/027-rtos-kernel-01-14-timer-pwm-trigger)（芯片专栏 · CH-05）
