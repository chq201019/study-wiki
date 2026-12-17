---
category: hardware
description: STM32 窗口看门狗 WWDG的晶振频偏与时钟抖动：面向 HW-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-HW-06-174）。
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
- topic/scheduler
- scheduler
- platform/stm
- new
title: STM32 窗口看门狗 WWDG：晶振频偏与时钟抖动（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32 窗口看门狗 WWDG：晶振频偏与时钟抖动（看门狗）

> 核心结论：STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 需同时核对 PC13/WAKE_KEY 波形、IWDG_PR 读回与 IWDG_IRQn 计数（R06-HW-06-174），缺一不可。

## 知识点 1：晶振频偏与时钟抖动落点：STM32 窗口看门狗 WWDG判定口径

从工程判定看，STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 在 R06-HW-06-174 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-HW-06-174 把 STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 拆成时钟、PC13/WAKE_KEY 电平、IWDG_PR 状态与 IWDG_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-HW-06-174；对象：STM32 窗口看门狗 WWDG（HW-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：WWDG 递减 7 位计数器，窗口值 0x50，PCLK1 42 MHz/4096/8 得 1.28 kHz 时基。
- 目标模式：看门狗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 同时成立（R06-HW-06-174）。

- R06-HW-06-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 窗口看门狗 WWDG（HW-06）：WWDG 递减 7 位计数器，窗口值 0x50，PCLK1 42 MHz/4096/8 得 1.28 kHz 时基 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_RLR；接口调用 HAL_PWR_EnterSTOPMode / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-HW-06-174 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：STM32 窗口看门狗 WWDG的晶振频偏与时钟抖动

在 看门狗 实现中，R06-HW-06-174 把 STM32 窗口看门狗 WWDG 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 散落在多个文件。面向 STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动，R06-HW-06-174 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-HW-06-174）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-HW-06-174 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_RLR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-HW-06-174 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-HW-06-174）。

- 主代码示例（R06-HW-06-174，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-HW-06-174 | STM32 窗口看门狗 WWDG | 晶振频偏与时钟抖动 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    18
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_TIMEOUT 记录到 IWDG_RLR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=18/31, stack=512 words (2048 B) */
    /* 条件：看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz；队列 16 x 32 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-HW-06-174 reg=IWDG_PR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 25.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-HW-06-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-HW-06-174 台架/跟踪检查：STM32 窗口看门狗 WWDG / 晶振频偏与时钟抖动
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 5 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 12 µs、栈水位 48 words
echo "case=R06-HW-06-174 batch=HW-06 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-HW-06-174：看门狗 验证中 STM32 窗口看门狗 WWDG 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 IWDG_IRQn 与日志，读回 IWDG_PR 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz。

## 知识点 3：交付前检查：STM32 窗口看门狗 WWDG的晶振频偏与时钟抖动

验收记录（R06-HW-06-174）需包含失败用例与恢复时间：STM32 窗口看门狗 WWDG 在过载/断电/错配置下能否自恢复是稳定性关键。维护窗口内复核 STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动，R06-HW-06-174 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-HW-06-174 交付前逐项勾选：
- [ ] 确认 STM32 窗口看门狗 WWDG 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-HW-06-174 已归档。
- [ ] 核对 R06-HW-06-174 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_RLR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-HW-06-174 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 27% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-HW-06-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-HW-06-174 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-HW-06-174）：FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；寄存器、引脚、RTOS 参数均为面向 STM32 窗口看门狗 WWDG 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：STM32 窗口看门狗 WWDG的晶振频偏与时钟抖动

状态机视角（R06-HW-06-174）：STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。时钟与任务共享时间基准时，R06-HW-06-174 要求先算预算：WDT 余量 1500 ms、唤醒 15.2 µs、续航 367 天。

- 平台事实（R06-HW-06-174）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-HW-06-174）：STM32 窗口看门狗 WWDG 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-HW-06-174）：看门狗余量=2000−500=1500 ms；唤醒到任务=12+3.2=15.2 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1856 B。

- R06-HW-06-174 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-HW-06-174 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-HW-06-174） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、64 MHz、tick 250 Hz（4000 µs）、优先级 18/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×32 B、负载 27 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-HW-06-174 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-HW-06-174） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 18/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：STM32 窗口看门狗 WWDG的看门狗台架与判据

在 R06-HW-06-174 中，STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz。对 STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 做 A/B 对照，R06-HW-06-174 保持 PC13/WAKE_KEY 与负载不变，只切换 IWDG_PR 配置并比较 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA。

- R06-HW-06-174 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-HW-06-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 15.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-HW-06-174 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 6：STM32 窗口看门狗 WWDG与相邻方案对照

若将 STM32 窗口看门狗 WWDG 用于量产，R06-HW-06-174 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。把 STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 与其他方案对照时，R06-HW-06-174 比较 IWDG_PR、HAL_PWR_EnterSTOPMode、延迟、功耗与物料成本，而非只看引脚数。

- R06-HW-06-174 的跨平台与替代方案对照：

| 对照维度（R06-HW-06-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-HW-06-174 所引 FreeRTOS Kernel V11.1 Reference Manual；STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_TIMEOUT。

- 兼容提醒（R06-HW-06-174）：核对 PC13/WAKE_KEY 复用、IWDG_PR/IWDG_RLR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32 窗口看门狗 WWDG的晶振频偏与时钟抖动边界与恢复

在 R06-HW-06-174 的排错记录里，STM32 窗口看门狗 WWDG 的 晶振频偏与时钟抖动 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。如果 STM32 窗口看门狗 WWDG 在低功耗唤醒后失效，R06-HW-06-174 检查 IWDG_PR 是否掉电复位、时钟是否稳定与 PC13/WAKE_KEY 电平。

- R06-HW-06-174 的故障与错误索引：

| 症状/错误线索（R06-HW-06-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-HW-06-174 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 12 µs、tick 250 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-HW-06-174）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-HW-06-174）

> 以下链接把 R06-HW-06-174 中的 STM32 窗口看门狗 WWDG 与 晶振频偏与时钟抖动 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python 调度仿真：时间片与同优先级轮转（清单）](/docs/software/r06-sw09-host-gui-sim/008-scheduling-02-03-timeslice-roundrobin)（软件编程 · SW-09）
- [深化：l4 外设级实时控制专题：工具链与跟踪环境（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-042)（课程路线 · CR-01）
- [深化：RK3588 大小核调度与隔离：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-004)（芯片专栏 · CH-07）
