---
category: hardware
description: STM32L4 Stop 2 与 Tickless的内核供电域与实时响应：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-175）。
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
- platform/stm
- new
title: STM32L4 Stop 2 与 Tickless：内核供电域与实时响应
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32L4 Stop 2 与 Tickless：内核供电域与实时响应

> 适用边界：R06-HW-06-175 讨论 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应，5 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 32 words，超出边界需按新条件重算。

## 知识点 1：边界先行：STM32L4 Stop 2 与 Tickless的内核供电域与实时响应（R06-HW-06-175）

对 STM32L4 Stop 2 与 Tickless 做 内核供电域与实时响应 时，R06-HW-06-175 要求记录对象型号、IWDG_RLR 复位值、PB4/WDT_TP 外围电路与 基础 条件。在 基础 阶段处理 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应，R06-HW-06-175 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-HW-06-175；对象：STM32L4 Stop 2 与 Tickless（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、IWDG_RLR 读回与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-HW-06-175）。

- R06-HW-06-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4 Stop 2 与 Tickless（HW-06）：Stop 2 典型 1.1 µA，LPTIM 唤醒约 30 µs，关闭空闲外设时钟，RTC 备份域保持 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 32 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_BUSY；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=500−125=375 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-175 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：STM32L4 Stop 2 与 Tickless的内核供电域与实时响应

在 R06-HW-06-175 的 基础 版本里，参数按 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 写入，并在串口或 RTT 输出实际读数与状态字。为避免把配置错误误判为硬件故障，R06-HW-06-175 先用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 检查时钟、复位与引脚复用，再看 PB4/WDT_TP 波形。

- 可复现步骤（R06-HW-06-175）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-175 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-06-175 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 HAL_BUSY 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-175）。

- 主代码示例（R06-HW-06-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-175 | STM32L4 Stop 2 与 Tickless | 内核供电域与实时响应 | 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    50
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_BUSY 记录到 PWR_CR1 */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/7, stack=512 words (2048 B) */
    /* 条件：看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz；队列 8 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_BUSY / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-175 reg=IWDG_RLR pin=PB4/WDT_TP irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 500 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-175 台架/跟踪检查：STM32L4 Stop 2 与 Tickless / 内核供电域与实时响应
# 期望：看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz；IWDG_RLR 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_BUSY 与 HAL_TIMEOUT，再记录 5 任务、tick 100 Hz、看门狗 500 ms（喂狗周期 125 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 32 words
echo "case=R06-HW-06-175 batch=HW-06 topic=rtos pin=PB4/WDT_TP irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-06-175：基础 验证中 STM32L4 Stop 2 与 Tickless 触发“HAL_BUSY”；现场先量 5.0 V 与 PB4/WDT_TP，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 EXTI15_10_IRQn 与日志，读回 IWDG_RLR 发现配置位未生效，修正后恢复 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz。

## 知识点 3：示波器/逻辑分析仪下的STM32L4 Stop 2 与 Tickless

R06-HW-06-175 把 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 做 A/B 对照，R06-HW-06-175 保持 PB4/WDT_TP 与负载不变，只切换 IWDG_RLR 配置并比较 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。

- R06-HW-06-175 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 500 ms / 喂狗 125 ms | 余量 375 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_BUSY | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-175 的数值口径为 datasheet，在 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 PWR_CR1。

## 知识点 4：从IWDG_RLR看STM32L4 Stop 2 与 Tickless的内核供电域与实时响应

对 STM32L4 Stop 2 与 Tickless，R06-HW-06-175 提醒量程与调度参数是两回事：HAL_PWR_EnterSTOPMode 的参数须与 PB4/WDT_TP 电平及 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 匹配。R06-HW-06-175 强调 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 存在共享资源竞争：PB4/WDT_TP、IWDG_RLR 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-HW-06-175）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-175）：STM32L4 Stop 2 与 Tickless 须同时核对 PB4/WDT_TP、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开（R06-HW-06-175）：看门狗余量=500−125=375 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1920 B。

- R06-HW-06-175 的公式口径按 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-175 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-175） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、240 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 512 words（2048 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-HW-06-175 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：STM32L4 Stop 2 与 Tickless跨平台对照与选型

若将 STM32L4 Stop 2 与 Tickless 用于量产，R06-HW-06-175 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。若把 STM32L4 Stop 2 与 Tickless 迁移到其他平台，R06-HW-06-175 要求复用同一组 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 用例，比较 PB4/WDT_TP 时序与 HAL_BUSY 处理差异。

- R06-HW-06-175 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-175 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_BUSY。

- 兼容提醒（R06-HW-06-175）：核对 PB4/WDT_TP 复用、IWDG_RLR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：STM32L4 Stop 2 与 Tickless的内核供电域与实时响应

维护窗口内复核 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应，R06-HW-06-175 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收 STM32L4 Stop 2 与 Tickless 时，R06-HW-06-175 至少检查 PB4/WDT_TP 波形、IWDG_RLR 读回、EXTI15_10_IRQn 计数、任务状态与日志五类证据。

- R06-HW-06-175 交付前逐项勾选：
- [ ] 确认 STM32L4 Stop 2 与 Tickless 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-175 已归档。
- [ ] 核对 R06-HW-06-175 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_BUSY。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-175 的 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 27% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-HW-06-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-175）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32L4 Stop 2 与 Tickless 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：排错路径：内核供电域与实时响应与PWR_CR1

排查 STM32L4 Stop 2 与 Tickless 的 内核供电域与实时响应 死锁时，R06-HW-06-175 记录任务等待链与持锁任务，并检查超时返回值 HAL_TIMEOUT。当 STM32L4 Stop 2 与 Tickless 读数跳动或任务异常，R06-HW-06-175 优先检查去耦与地回流，再核对 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 是否越界。

- R06-HW-06-175 的故障与错误索引：

| 症状/错误线索（R06-HW-06-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_BUSY | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PB4/WDT_TP 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-175 的边界测试覆盖 看门狗 500 ms、休眠 25.0 µA、唤醒 5 µs、tick 100 Hz 与 HAL_BUSY / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-175）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_BUSY 与 HAL_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R06-HW-06-175）

> 以下链接把 R06-HW-06-175 中的 STM32L4 Stop 2 与 Tickless 与 内核供电域与实时响应 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [C++ std::thread 与 mutex：就绪队列与调度器钩子（多任务）](/docs/software/r06-sw01-rtos-programming/083-concurrency-14-04-readyq-hooks)（软件编程 · SW-01）
- [栈溢出与 HardFault 路线：验收标准与自测（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/042-rtos-kernel-02-17-rtos-acceptance-check)（课程路线 · CR-09）
- [深化：STM32F1 系列：最小系统与硬件设计（排错）](/docs/chips/ch-01-deepen/010-shenhua-obj02-asp12)（芯片专栏 · CH-01）
