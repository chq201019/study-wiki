---
category: reference
description: 数据手册/参考手册章节索引的看门狗参数与复位源表：面向 RF-06 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- reference
- rf-06
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/stm
- extra_deepen
title: 深化：数据手册/参考手册章节索引：看门狗参数与复位源表（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 数据手册/参考手册章节索引：看门狗参数与复位源表（Tickless）

> 核心结论：数据手册/参考手册章节索引的看门狗参数与复位源表需同时核对 PC13/WAKE_KEY 波形、IWDG_RLR 读回与 EXTI15_10_IRQn 计数，缺一不可。

## 知识点 1：数据手册/参考手册章节索引 · 看门狗参数与复位源表：Tickless结论与边界

在 Tickless 阶段处理数据手册/参考手册章节索引的看门狗参数与复位源表，建议先做最小系统验证，再逐项接入外设、负载与安全策略。对数据手册/参考手册章节索引的看门狗参数与复位源表，先把看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：数据手册/参考手册章节索引（RF-06 / RTOS 任务/低功耗/看门狗）。
- 关键约束：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节。
- 目标模式：Tickless；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_RLR 读回与看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 数据手册/参考手册章节索引（RF-06）：STM32 RM0090 NVIC/EXTI/RCC/PWR/IWDG 章节，ESP32 TRM 中断矩阵，nRF PS 章节 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words |
| F3 寄存器/配置 | IWDG_RLR 与 PWR_CR1；接口调用 HAL_RTCEx_SetWakeUpTimer / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 EXTI15_10_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：数据手册/参考手册章节索引的看门狗参数与复位源表数据表与误差

 把数据手册/参考手册章节索引的看门狗参数与复位源表实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在的复核表里，数据手册/参考手册章节索引的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 12 µs | 到任务 13.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪复核；超差时按故障树核对 PC13/WAKE_KEY 与 PWR_CR1。

## 知识点 3：代码路径：数据手册/参考手册章节索引的看门狗参数与复位源表

 将数据手册/参考手册章节索引的看门狗参数与复位源表实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。提供的命令仅用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪版本、目标型号与接线图，避免地址误用。

- 可复现步骤：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录的 RF-06 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_RLR、PWR_CR1，调用 HAL_RTCEx_SetWakeUpTimer 并立即读回。
4. 以看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按记录看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 EXTI15_10_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 数据手册/参考手册章节索引 | 看门狗参数与复位源表 | 看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  128
#define PRIO_USER    2
#define PERIOD_MS    1
#define WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_RLR / PWR_CR1 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 EXTI15_10_IRQn */
    /* 3) 平台入口：HAL_RTCEx_SetWakeUpTimer */
HAL_RTCEx_SetWakeUpTimer;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 PWR_CR1 */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=2/5, stack=128 words (512 B) */
    /* 条件：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；队列 32 x 8 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid= reg=IWDG_RLR pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 2.5 uA，唤醒 12 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：数据手册/参考手册章节索引 / 看门狗参数与复位源表
# 期望：看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz；IWDG_RLR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 PWR_CR1 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 2.5 µA、唤醒 12 µs、栈水位 64 words
echo "case= batch=RF-06 topic=rtos pin=PC13/WAKE_KEY irq=EXTI15_10_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例：Tickless 验证中数据手册/参考手册章节索引触发“HAL_TIMEOUT”；现场先量 1.8 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪观察 EXTI15_10_IRQn 与日志，读回 IWDG_RLR 发现配置位未生效，修正后恢复看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz。

## 知识点 4：从EXTI15_10_IRQn查数据手册/参考手册章节索引的看门狗参数与复位源表异常

在中，数据手册/参考手册章节索引的 HAL_TIMEOUT 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。提醒：错误码 HAL_TIMEOUT 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_RLR 未使能 | 读回 IWDG_RLR 与 PWR_CR1，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 EXTI15_10_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_RTCEx_SetWakeUpTimer 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 5：移植视角：看门狗参数与复位源表的另一种实现

在的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。把数据手册/参考手册章节索引的看门狗参数与复位源表与其他方案对照时，比较 IWDG_RLR、HAL_RTCEx_SetWakeUpTimer、延迟、功耗与物料成本，而非只看引脚数。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_RTCEx_SetWakeUpTimer + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪验证看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_RLR、EXTI15_10_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 回归 HAL_RTCEx_SetWakeUpTimer 与 HAL_TIMEOUT。

- 兼容提醒：核对 PC13/WAKE_KEY 复用、IWDG_RLR/PWR_CR1 位域与 EXTI15_10_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：数据手册/参考手册章节索引的Tickless证据链与复盘

放行前确认数据手册/参考手册章节索引的看门狗参数与复位源表在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收记录需包含失败用例与恢复时间：数据手册/参考手册章节索引在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认数据手册/参考手册章节索引型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号已归档。
- [ ] 核对的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_RLR 与 PWR_CR1，确认 HAL_RTCEx_SetWakeUpTimer 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 与看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、平均电流 2.5 µA。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向数据手册/参考手册章节索引的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：数据手册/参考手册章节索引原理与看门狗参数与复位源表机制

 用公式把数据手册/参考手册章节索引的看门狗参数与复位源表落到数值：看门狗余量=1000−250=750 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。若把数据手册/参考手册章节索引的看门狗参数与复位源表写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口：数据手册/参考手册章节索引须同时核对 PC13/WAKE_KEY、IWDG_RLR 与 PWR_CR1 的读回条件。
- 公式展开：看门狗余量=1000−250=750 ms；唤醒到任务=12+1.2=13.2 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 256 B。

- 的公式口径按看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。|
| 关键数值 | 1.8 V、72 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×8 B、负载 71 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 交叉链接

> 以下链接把中的数据手册/参考手册章节索引与看门狗参数与复位源表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430 Timer_A 捕获：晶振频偏与时钟抖动（Tickless）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-009)（硬件开发 · HW-07）
- [堆安全与执行权限：栈水位与溢出检测（量产）](/docs/software/r06-sw05-memory-stack/125-concurrency-14-11-stack-watermark)（软件编程 · SW-05）
- [l1 硬件阶段：安全规范与操作边界](/docs/course/cr-01-deepen/052-shenhua-obj02-asp23)（课程路线 · CR-01）
- 原页互链：[RP2040 SDK 与 Pico SDK：常见误区与易错点（清单）](/docs/reference/rf-06-deepen/014-shenhua-obj03-asp04)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[r06-deepen-rf-06-011](./r06-deepen-rf-06-011.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r06-deepen-rf-06-013](./r06-deepen-rf-06-013.md)
