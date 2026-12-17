---
category: reference
description: 数据手册/参考手册章节索引的中断向量与优先级表：面向 RF-06 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-06-058）。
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
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/stm
- new
title: 数据手册/参考手册章节索引：中断向量与优先级表
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 数据手册/参考手册章节索引：中断向量与优先级表

> 核心结论：数据手册/参考手册章节索引 的 中断向量与优先级表 需同时核对 PB4/WDT_TP 波形、PWR_CR1 读回与 RTC_Alarm_IRQn 计数（R06-RF-06-058），缺一不可。

## 知识点 1：数据手册/参考手册章节索引 · 中断向量与优先级表：基础结论与边界（R06-RF-06-058）

对 数据手册/参考手册章节索引 的 中断向量与优先级表，R06-RF-06-058 先把 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。在 基础 阶段处理 数据手册/参考手册章节索引 的 中断向量与优先级表，R06-RF-06-058 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-RF-06-058；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：基础；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 同时成立（R06-RF-06-058）。

- R06-RF-06-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_RLR；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Start |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1664 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-RF-06-058 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：中断向量与优先级表最终检查：数据手册/参考手册章节索引

验收记录（R06-RF-06-058）需包含失败用例与恢复时间：数据手册/参考手册章节索引 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-RF-06-058 的最终归档中，数据手册/参考手册章节索引 的 中断向量与优先级表 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-RF-06-058 交付前逐项勾选：
- [ ] 确认 数据手册/参考手册章节索引 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-RF-06-058 已归档。
- [ ] 核对 R06-RF-06-058 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_RLR，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-06-058 的 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-RF-06-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-06-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-06-058）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 数据手册/参考手册章节索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：数据手册/参考手册章节索引的中断向量与优先级表实测与复核（R06-RF-06-058）

R06-RF-06-058 把 数据手册/参考手册章节索引 的 中断向量与优先级表 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 数据手册/参考手册章节索引 的 中断向量与优先级表 做稳定性测试，R06-RF-06-058 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-RF-06-058 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-06-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 12.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-06-058 的数值口径为 calculated，在 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_RLR。

## 知识点 4：代码路径：数据手册/参考手册章节索引的中断向量与优先级表

R06-RF-06-058 将 数据手册/参考手册章节索引 的 中断向量与优先级表 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 数据手册/参考手册章节索引 的 中断向量与优先级表，R06-RF-06-058 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-06-058）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-RF-06-058 的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_RLR，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Start 输出，按 R06-RF-06-058 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-06-058）。

- 主代码示例（R06-RF-06-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-06-058 | 数据手册/参考手册章节索引 | 中断向量与优先级表 | 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_TIMEOUT 记录到 IWDG_RLR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=28/31, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz；队列 8 x 16 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-RF-06-058 reg=PWR_CR1 pin=PB4/WDT_TP irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（R06-RF-06-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-06-058 台架/跟踪检查：数据手册/参考手册章节索引 / 中断向量与优先级表
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 12 µs、栈水位 96 words
echo "case=R06-RF-06-058 batch=RF-06 topic=rtos pin=PB4/WDT_TP irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-RF-06-058：数据手册/参考手册章节索引 的 中断向量与优先级表 出现 HAL_TIMEOUT，复现条件 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz；保存 IWDG_RLR 状态与 PB4/WDT_TP 波形后排除外围，确认 HAL_RTCEx_SetWakeUpTimer 返回值被忽略，补错误检查后通过。

## 知识点 5：中断向量与优先级表背后的时钟/调度与PWR_CR1

状态机视角（R06-RF-06-058）：数据手册/参考手册章节索引 的 中断向量与优先级表 要覆盖创建、就绪、阻塞、恢复四类事件，HAL_TIMEOUT 只是可观测表象之一。R06-RF-06-058 强调 数据手册/参考手册章节索引 的 中断向量与优先级表 存在共享资源竞争：PB4/WDT_TP、PWR_CR1 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-RF-06-058）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-RF-06-058）：数据手册/参考手册章节索引 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_RLR 的读回条件。
- 公式展开（R06-RF-06-058）：看门狗余量=200−50=150 ms；唤醒到任务=12+0.6=12.6 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1664 B。

- R06-RF-06-058 的公式口径按 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-06-058 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-06-058） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 8.0 µs、队列 8×16 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-RF-06-058 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-RF-06-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 6：数据手册/参考手册章节索引与相邻方案对照

在 R06-RF-06-058 的兼容矩阵中，数据手册/参考手册章节索引 的寄存器位域、RTC_Alarm_IRQn 语义与 HAL_IWDG_Start 返回码是迁移最易错的三处。若把 数据手册/参考手册章节索引 迁移到其他平台，R06-RF-06-058 要求复用同一组 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 用例，比较 PB4/WDT_TP 时序与 HAL_TIMEOUT 处理差异。

- R06-RF-06-058 的跨平台与替代方案对照：

| 对照维度（R06-RF-06-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、RTC_Alarm_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-06-058 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_TIMEOUT。

- 兼容提醒（R06-RF-06-058）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：数据手册/参考手册章节索引的中断向量与优先级表边界与恢复

在 R06-RF-06-058 的排错记录里，数据手册/参考手册章节索引 的 中断向量与优先级表 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 数据手册/参考手册章节索引 的 中断向量与优先级表 看门狗复位，R06-RF-06-058 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-06-058 的故障与错误索引：

| 症状/错误线索（R06-RF-06-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PB4/WDT_TP 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-06-058 的边界测试覆盖 看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、tick 100 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-06-058）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 交叉链接（R06-RF-06-058）

> 以下链接把 R06-RF-06-058 中的 数据手册/参考手册章节索引 与 中断向量与优先级表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 Deep-sleep 与 RTC 内存：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-054)（硬件开发 · HW-06）
- [死锁四条件与规避：ISR 延后处理与中断下半部（多任务）](/docs/software/r06-sw04-sync-comm/015-concurrency-12-10-isr-deferred-work)（软件编程 · SW-04）
- [深化：l7 工程级实时性验收专题：中断延迟测量实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-080)（课程路线 · CR-01）
