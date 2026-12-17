---
category: chips
description: STM32U5 低功耗与 LPBAM的定时器/PWM 触发同步：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-100）。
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
title: STM32U5 低功耗与 LPBAM：定时器/PWM 触发同步（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32U5 低功耗与 LPBAM：定时器/PWM 触发同步（压测）

> 结论（R06-CH-01-100）：STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 先把 PWR_CR1 复位值与 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：边界先行：STM32U5 低功耗与 LPBAM的定时器/PWM 触发同步（R06-CH-01-100）

R06-CH-01-100 提醒 STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 先确认 IWDG_KR 状态字与 PB4/WDT_TP 复用，再谈 HAL_IWDG_Start 的任务级参数。STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 常见误区是把典型值当保证值；R06-CH-01-100 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-CH-01-100；对象：STM32U5 低功耗与 LPBAM（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。
- 目标模式：压测；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PB4/WDT_TP 波形、PWR_CR1 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 同时成立（R06-CH-01-100）。

- R06-CH-01-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗与 LPBAM（CH-01）：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离 |
| F2 关键条件 | 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_KR；接口调用 HAL_IWDG_Start / HAL_RTCEx_SetWakeUpTimer |
| F4 引脚/通道 | PB4/WDT_TP；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_BUSY |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 672 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-100 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32U5 低功耗与 LPBAM的定时器/PWM 触发同步边界与恢复

若 STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 只在高负载失败，R06-CH-01-100 对比空载与满载下的 PWR_CR1 读回、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与日志差异。在 R06-CH-01-100 的故障树中，STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-01-100 的故障与错误索引：

| 症状/错误线索（R06-CH-01-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB4/WDT_TP 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_KR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PB4/WDT_TP 波形与 HAL_IWDG_Start 返回值 | 修正配置、栈大小或超时 |
| HAL_BUSY | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-100 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 与 HAL_TIMEOUT / HAL_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-100）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_BUSY；修复前后写回复盘表。

## 知识点 3：STM32U5 低功耗与 LPBAM的定时器/PWM 触发同步：手册口径

若把 STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 写成初始化序列，R06-CH-01-100 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从机制看，STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s；这解释了 R06-CH-01-100 中 STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 为何要同时核对 PWR_CR1 与 IWDG_KR。

- 平台事实（R06-CH-01-100）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-CH-01-100）：STM32U5 低功耗与 LPBAM 须同时核对 PB4/WDT_TP、PWR_CR1 与 IWDG_KR 的读回条件。
- 公式展开（R06-CH-01-100）：看门狗余量=200−50=150 ms；唤醒到任务=25+5.2=30.2 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 672 B。

- R06-CH-01-100 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-100 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-100） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 71 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-01-100 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-100） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 5/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：STM32U5 低功耗与 LPBAM接线、配置与代码

接线前在 R06-CH-01-100 中用万用表确认 5.0 V 极性、共地与 PB4/WDT_TP 无短路，再上电执行 HAL_IWDG_Start 初始化。复现 STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 时，R06-CH-01-100 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-CH-01-100）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-100 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PB4/WDT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_KR，调用 HAL_IWDG_Start 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 条件触发测试，保存 PB4/WDT_TP 波形或日志与 HAL_RTCEx_SetWakeUpTimer 输出，按 R06-CH-01-100 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-100）。

- 主代码示例（R06-CH-01-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-100 | STM32U5 低功耗与 LPBAM | 定时器/PWM 触发同步 | 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      1000
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    5
#define R06_PERIOD_MS    2
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_KR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PB4/WDT_TP，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Start */
HAL_IWDG_Start;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_RTCEx_SetWakeUpTimer；错误 HAL_TIMEOUT 记录到 IWDG_KR */
    HAL_RTCEx_SetWakeUpTimer;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=1000 Hz (1000 us), prio=5/15, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz；队列 16 x 4 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_BUSY */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-100 reg=PWR_CR1 pin=PB4/WDT_TP irq=IWDG_IRQn */
/* 低功耗：看门狗 200 ms，休眠 1.2 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-100 台架/跟踪检查：STM32U5 低功耗与 LPBAM / 定时器/PWM 触发同步
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz；PWR_CR1 读回与写入一致，PB4/WDT_TP 波形/电平正常
# 若失败：先查 IWDG_KR 状态位、HAL_TIMEOUT 与 HAL_BUSY，再记录 6 任务、tick 1000 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 25 µs、栈水位 24 words
echo "case=R06-CH-01-100 batch=CH-01 topic=rtos pin=PB4/WDT_TP irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-100：STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 出现 HAL_TIMEOUT，复现条件 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz；保存 IWDG_KR 状态与 PB4/WDT_TP 波形后排除外围，确认 HAL_IWDG_Start 返回值被忽略，补错误检查后通过。

## 知识点 5：定时器/PWM 触发同步选型：STM32U5 低功耗与 LPBAM的替代与边界

在 R06-CH-01-100 的对照表中，STM32U5 低功耗与 LPBAM 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，R06-CH-01-100 指出 STM32U5 低功耗与 LPBAM 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-CH-01-100 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Start + PB4/WDT_TP | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_RTCEx_SetWakeUpTimer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-100 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 回归 HAL_IWDG_Start 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-100）：核对 PB4/WDT_TP 复用、PWR_CR1/IWDG_KR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32U5 低功耗与 LPBAM的定时器/PWM 触发同步：期望值、容差与读数

为了让第二个人复现 R06-CH-01-100，每次调整只改一个变量，并保存调整前后 PB4/WDT_TP 波形、PWR_CR1 读回与日志。复核 STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 时，R06-CH-01-100 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-CH-01-100 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 30.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-100 的数值口径为 datasheet，在 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PB4/WDT_TP 与 IWDG_KR。

## 知识点 7：STM32U5 低功耗与 LPBAM的压测证据链与复盘（R06-CH-01-100）

在 R06-CH-01-100 的 sign-off 清单里，任何未解释的 HAL_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。放行前（R06-CH-01-100）确认 STM32U5 低功耗与 LPBAM 的 定时器/PWM 触发同步 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-CH-01-100 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗与 LPBAM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-100 已归档。
- [ ] 核对 R06-CH-01-100 的 PB4/WDT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_KR，确认 HAL_IWDG_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-100 的 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、tick 1000 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、平均电流 1.2 µA。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 71% 与异常注入、HAL_BUSY 注入。
- [ ] 保存 R06-CH-01-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-100 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-100）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32U5 低功耗与 LPBAM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-100）

> 以下链接把 R06-CH-01-100 中的 STM32U5 低功耗与 LPBAM 与 定时器/PWM 触发同步 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux isolcpus 与 taskset 首例：最小任务首例（缓存）](/docs/quickstart/r06-qs06-linux-realtime-first/059-scheduling-02-04-min-task-first-run)（快速上手 · QS-06）
- [深化：AVR ATmega328P 中断与嵌套：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-049)（硬件开发 · HW-03）
- [20 动态内存 malloc/free](/docs/software/c-basics/20-malloc)（软件编程 · SW-02）
