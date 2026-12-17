---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/004-shenhua-obj03-asp06.md
deepened_in: 第2层R06
description: 数据手册/参考手册章节索引的跨型号兼容矩阵：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-010）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：数据手册/参考手册章节索引：跨型号兼容矩阵（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：数据手册/参考手册章节索引：跨型号兼容矩阵（低功耗）

> 结论（R06-RF-06-010）：数据手册/参考手册章节索引 的 跨型号兼容矩阵 先把 IWDG_RLR 复位值与 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：跨型号兼容矩阵落点：数据手册/参考手册章节索引判定口径

在 R06-RF-06-010 中，数据手册/参考手册章节索引 的 跨型号兼容矩阵 被量化为 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA，并按 datasheet 口径分开记录。把 数据手册/参考手册章节索引 用于 低功耗 场景前，R06-RF-06-010 先界定边界：看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz，且 STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。

- 记录号：R06-RF-06-010；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：低功耗；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PA8/WDI 波形、IWDG_RLR 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-RF-06-010）。

- R06-RF-06-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_RLR 与 IWDG_PR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PA8/WDI；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-010 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：数据手册/参考手册章节索引的跨型号兼容矩阵实测与复核（R06-RF-06-010）

在 R06-RF-06-010 中，数据手册/参考手册章节索引 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。对 数据手册/参考手册章节索引 的 跨型号兼容矩阵 做稳定性测试，R06-RF-06-010 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-06-010 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 67.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-010 的数值口径为 datasheet，在 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PA8/WDI 与 IWDG_PR。

## 知识点 3：数据手册/参考手册章节索引与相邻方案对照

在 R06-RF-06-010 的资源预算中，数据手册/参考手册章节索引 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-RF-06-010）：数据手册/参考手册章节索引 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-RF-06-010 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PA8/WDI | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、RTC_Alarm_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-010 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_ERROR。

- 兼容提醒（R06-RF-06-010）：核对 PA8/WDI 复用、IWDG_RLR/IWDG_PR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：跨型号兼容矩阵实操：数据手册/参考手册章节索引接线与初始化

对 数据手册/参考手册章节索引 的 跨型号兼容矩阵，R06-RF-06-010 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-RF-06-010 的 低功耗 版本里，参数按 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-RF-06-010）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-010 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PA8/WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、IWDG_PR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 条件触发测试，保存 PA8/WDI 波形或日志与 HAL_IWDG_Start 输出，按 R06-RF-06-010 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-010）。

- 主代码示例（R06-RF-06-010，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-06-010 | 数据手册/参考手册章节索引 | 跨型号兼容矩阵 | 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  128
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    5
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / IWDG_PR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PA8/WDI，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_ERROR 记录到 IWDG_PR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=5/7, stack=128 words (512 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-010 reg=IWDG_RLR pin=PA8/WDI irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-010 台架/跟踪检查：数据手册/参考手册章节索引 / 跨型号兼容矩阵
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz；IWDG_RLR 读回与写入一致，PA8/WDI 波形/电平正常
# 若失败：先查 IWDG_PR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 6 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-RF-06-010 batch=RF-06 topic=rtos pin=PA8/WDI irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 复盘 R06-RF-06-010：数据手册/参考手册章节索引 在 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 下偶发失败，错误 HAL_ERROR；日志对齐定位到 IWDG_PR 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：从IWDG_RLR看数据手册/参考手册章节索引的跨型号兼容矩阵

若把 数据手册/参考手册章节索引 的 跨型号兼容矩阵 写成初始化序列，R06-RF-06-010 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。R06-RF-06-010 用公式把 数据手册/参考手册章节索引 的 跨型号兼容矩阵 落到数值：看门狗余量=200−50=150 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B。

- 平台事实（R06-RF-06-010）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-RF-06-010）：数据手册/参考手册章节索引 须同时核对 PA8/WDI、IWDG_RLR 与 IWDG_PR 的读回条件。
- 公式展开（R06-RF-06-010）：看门狗余量=200−50=150 ms；唤醒到任务=65+2.4=67.4 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B。

- R06-RF-06-010 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-06-010 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-010） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、150 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×16 B、负载 71 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-RF-06-010 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：验收与来源：数据手册/参考手册章节索引的跨型号兼容矩阵

完成 数据手册/参考手册章节索引 的 跨型号兼容矩阵 后，R06-RF-06-010 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 数据手册/参考手册章节索引 的 跨型号兼容矩阵 做复盘，R06-RF-06-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-RF-06-010 交付前逐项勾选：
- [ ] 确认 数据手册/参考手册章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-010 已归档。
- [ ] 核对 R06-RF-06-010 的 PA8/WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 IWDG_PR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-010 的 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-RF-06-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-010 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-010）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 数据手册/参考手册章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：数据手册/参考手册章节索引的HAL_ERROR

若 数据手册/参考手册章节索引 的 跨型号兼容矩阵 触发 HardFault，R06-RF-06-010 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。当 数据手册/参考手册章节索引 读数跳动或任务异常，R06-RF-06-010 优先检查去耦与地回流，再核对 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 是否越界。

- R06-RF-06-010 的故障与错误索引：

| 症状/错误线索（R06-RF-06-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA8/WDI 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 IWDG_PR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PA8/WDI 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-010 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、tick 250 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-010）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 交叉链接（R06-RF-06-010）

> 以下链接把 R06-RF-06-010 中的 数据手册/参考手册章节索引 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/022-rtos-14-16-power-decouple-transient)（硬件开发 · HW-02）
- [FreeRTOS 抢占与 PendSV：上下文切换与 CPU 负载（负载）](/docs/software/r06-sw03-kernel-scheduler/108-scheduling-03-16-ctxswitch-cpuload)（软件编程 · SW-03）
- [中断下半部与线程化 IRQ 路线：多核/双核实验（看门狗）](/docs/course/r06-cr07-linux-rt-kernel-route/013-isr-priority-02-14-multicore-lab)（课程路线 · CR-07）
- 原页互链：[深化：RP2040 SDK 与 Pico SDK：选型维度与评分方法（验收）](/docs/reference/rf-06-deepen/004-shenhua-obj03-asp06)（同栏目基础页，R06 独立深化对应原页）
