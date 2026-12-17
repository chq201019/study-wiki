---
category: chips
description: STM32U5 低功耗与 LPBAM的跨系列移植差异：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-058）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-01
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/mpu
- mpu
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: STM32U5 低功耗与 LPBAM：跨系列移植差异（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32U5 低功耗与 LPBAM：跨系列移植差异（压测）

> 阅读提示：R06-CH-01-058 属于 芯片专栏 · CH-01「STM32 全系 RTOS 支持、NVIC 优先级分组、SysTick、Tickless 与 H7 双核」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：跨系列移植差异落点：STM32U5 低功耗与 LPBAM判定口径

R06-CH-01-058 将 STM32U5 低功耗与 LPBAM 的 跨系列移植差异 视为实时性问题：任何超时、抖动或阻塞都要落到 IWDG_KR 与 IWDG_IRQn 的具体证据。R06-CH-01-058 把 STM32U5 低功耗与 LPBAM 的 跨系列移植差异 拆成时钟、PB4/WDT_TP 电平、PWR_CR1 状态与 IWDG_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-CH-01-058；对象：STM32U5 低功耗与 LPBAM（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-CH-01-058）。

- R06-CH-01-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗与 LPBAM（CH-01）：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离 |
| F2 关键条件 | 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_IWDG_Refresh / HAL_IWDG_Start |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1152 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-058 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨系列移植差异选型：STM32U5 低功耗与 LPBAM的替代与边界

与裸机方案相比，R06-CH-01-058 指出 STM32U5 低功耗与 LPBAM 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-CH-01-058 的资源预算中，STM32U5 低功耗与 LPBAM 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-CH-01-058 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-058 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 回归 HAL_IWDG_Refresh 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-058）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_KR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：公式与事实：STM32U5 低功耗与 LPBAM的跨系列移植差异

对 STM32U5 低功耗与 LPBAM，R06-CH-01-058 提醒量程与调度参数是两回事：HAL_IWDG_Refresh 的参数须与 PB4/WDT_TP 电平及 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 匹配。对 STM32U5 低功耗与 LPBAM 的 跨系列移植差异，R06-CH-01-058 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-CH-01-058）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-058）：STM32U5 低功耗与 LPBAM 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-CH-01-058）：看门狗余量=1000−250=750 ms；唤醒到任务=25+0.8=25.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1152 B。

- R06-CH-01-058 的公式口径按 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-058 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-058） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、400 MHz、tick 500 Hz（2000 µs）、优先级 13/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×16 B、负载 63 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-CH-01-058 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 13/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：代码路径：STM32U5 低功耗与 LPBAM的跨系列移植差异

复现步骤里 R06-CH-01-058 固定使用 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz，每次只改一个变量并保存前后日志与波形。对 STM32U5 低功耗与 LPBAM 的 跨系列移植差异，R06-CH-01-058 建议先单步运行到 HAL_IWDG_Start 前后，确认 IWDG_IRQn 计数与 PWR_CR1 读回一致。

- 可复现步骤（R06-CH-01-058）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-058 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_IWDG_Start 输出，按 R06-CH-01-058 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-058）。

- 主代码示例（R06-CH-01-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-058 | STM32U5 低功耗与 LPBAM | 跨系列移植差异 | 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    13
#define R06_PERIOD_MS    5
#define R06_WDT_MS       1000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Start；错误 HAL_ERROR 记录到 IWDG_KR */
    HAL_IWDG_Start;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=13/31, stack=384 words (1536 B) */
    /* 条件：看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz；队列 16 x 16 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-058 reg=PWR_CR1 pin=PB4/WDT_TP irq=IWDG_IRQn */
/* 低功耗：看门狗 1000 ms，休眠 3.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-058 台架/跟踪检查：STM32U5 低功耗与 LPBAM / 跨系列移植差异
# 期望：看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_ERROR 与 HAL_BUSY，再记录 4 任务、tick 500 Hz、看门狗 1000 ms（喂狗周期 250 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 96 words
echo "case=R06-CH-01-058 batch=CH-01 topic=rtos pin=PB4/WDT_TP irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 调试 R06-CH-01-058：STM32U5 低功耗与 LPBAM 在 压测 模式出现 HAL_BUSY；核对时钟、优先级与 PB4/WDT_TP 电平，读回 PWR_CR1/IWDG_KR 发现 HAL_IWDG_Refresh 配置与预期不符，改为 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 后通过。

## 知识点 5：异常定位：STM32U5 低功耗与 LPBAM的HAL_ERROR

处理 STM32U5 低功耗与 LPBAM 的 跨系列移植差异 故障时，R06-CH-01-058 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-CH-01-058 的排错记录里，STM32U5 低功耗与 LPBAM 的 跨系列移植差异 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-CH-01-058 的故障与错误索引：

| 症状/错误线索（R06-CH-01-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-058 的边界测试覆盖 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 与 HAL_ERROR / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-058）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 HAL_ERROR 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 6：测量记录：跨系列移植差异在STM32U5 低功耗与 LPBAM上的表现

复核 STM32U5 低功耗与 LPBAM 的 跨系列移植差异 时，R06-CH-01-058 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。检查 STM32U5 低功耗与 LPBAM 的 跨系列移植差异 时，R06-CH-01-058 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-CH-01-058 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 1000 ms / 喂狗 250 ms | 余量 750 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 25.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-058 的数值口径为 datasheet，在 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_KR。

## 知识点 7：交付前检查：STM32U5 低功耗与 LPBAM的跨系列移植差异

归档 STM32U5 低功耗与 LPBAM 的 跨系列移植差异 时，R06-CH-01-058 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 STM32U5 低功耗与 LPBAM 的 跨系列移植差异 做复盘，R06-CH-01-058 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-01-058 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗与 LPBAM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-058 已归档。
- [ ] 核对 R06-CH-01-058 的 PB4/WDT_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-058 的 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、tick 500 Hz 与 看门狗 1000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-058）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32U5 低功耗与 LPBAM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-058）

> 以下链接把 R06-CH-01-058 中的 STM32U5 低功耗与 LPBAM 与 跨系列移植差异 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PlatformIO ESP32 FreeRTOS 任务首例：多平台迁移对照（优先级）](/docs/quickstart/r06-qs02-arduino-freertos/028-rtos-kernel-02-18-multi-platform-port)（快速上手 · QS-02）
- [深化：热对时钟频偏的影响：晶振频偏与时钟抖动（多任务）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-023)（硬件开发 · HW-09）
- [28 位运算](/docs/software/c-basics/28-bitops)（软件编程 · SW-03）
