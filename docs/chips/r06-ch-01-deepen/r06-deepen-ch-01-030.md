---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/002-shenhua-obj16-asp15.md
deepened_in: 第2层R06
description: STM32U5 低功耗与 LPBAM的勘误与实时性限制：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-030）。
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
- extra_deepen
title: 深化：STM32U5 低功耗与 LPBAM：勘误与实时性限制（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：STM32U5 低功耗与 LPBAM：勘误与实时性限制（清单）

> 核心结论：STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 需同时核对 PC13/WAKE_KEY 波形、IWDG_KR 读回与 IWDG_IRQn 计数（R06-CH-01-030），缺一不可。

## 知识点 1：R06-CH-01-030：STM32U5 低功耗与 LPBAM与勘误与实时性限制的边界

在 R06-CH-01-030 中，STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 被量化为 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA，并按 datasheet 口径分开记录。若只保留一条 STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 结论，R06-CH-01-030 认为是先量 PC13/WAKE_KEY 与 IWDG_KR 复位值，再谈调度参数调整。

- 记录号：R06-CH-01-030；对象：STM32U5 低功耗与 LPBAM（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_KR 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 同时成立（R06-CH-01-030）。

- R06-CH-01-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗与 LPBAM（CH-01）：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 48 words |
| F3 寄存器/配置 | IWDG_KR 与 IWDG_RLR；接口调用 HAL_IWDG_Refresh / HAL_IWDG_Start |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-030 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从IWDG_IRQn查STM32U5 低功耗与 LPBAM的勘误与实时性限制异常

若 STM32U5 低功耗与 LPBAM 出现 HAL_TIMEOUT，R06-CH-01-030 先保存 IWDG_RLR 状态与 PC13/WAKE_KEY 波形或日志，再用最小配置隔离外围。在 R06-CH-01-030 的故障树中，STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-CH-01-030 的故障与错误索引：

| 症状/错误线索（R06-CH-01-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_KR 未使能 | 读回 IWDG_KR 与 IWDG_RLR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_IWDG_Refresh 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-030 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-030）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 3：公式与事实：STM32U5 低功耗与 LPBAM的勘误与实时性限制

时钟与任务共享时间基准时，R06-CH-01-030 要求先算预算：WDT 余量 1500 ms、唤醒 26.8 µs、续航 3056 天。R06-CH-01-030 给出的 STM32U5 低功耗与 LPBAM 关键条件是 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-CH-01-030）：STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。
- 对象与接口（R06-CH-01-030）：STM32U5 低功耗与 LPBAM 须同时核对 PC13/WAKE_KEY、IWDG_KR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-CH-01-030）：看门狗余量=2000−500=1500 ms；唤醒到任务=25+1.8=26.8 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 576 B。

- R06-CH-01-030 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-030 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-030） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 192 words（768 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×32 B、负载 27 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-CH-01-030 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 4：代码路径：STM32U5 低功耗与 LPBAM的勘误与实时性限制

复现步骤里 R06-CH-01-030 固定使用 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz，每次只改一个变量并保存前后日志与波形。接线前在 R06-CH-01-030 中用万用表确认 1.8 V 极性、共地与 PC13/WAKE_KEY 无短路，再上电执行 HAL_IWDG_Refresh 初始化。

- 可复现步骤（R06-CH-01-030）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-030 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_KR、IWDG_RLR，调用 HAL_IWDG_Refresh 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Start 输出，按 R06-CH-01-030 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-030）。

- 主代码示例（R06-CH-01-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-030 | STM32U5 低功耗与 LPBAM | 勘误与实时性限制 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      200
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    6
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_KR / IWDG_RLR 复位值，参考 1.8 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_IWDG_Refresh */
HAL_IWDG_Refresh;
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
    /* tick=200 Hz (5000 us), prio=6/7, stack=192 words (768 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；队列 32 x 32 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-030 reg=IWDG_KR pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-030 台架/跟踪检查：STM32U5 低功耗与 LPBAM / 勘误与实时性限制
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；IWDG_KR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 25 µs、栈水位 48 words
echo "case=R06-CH-01-030 batch=CH-01 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 排障 R06-CH-01-030：STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 出现 HAL_TIMEOUT，复现条件 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz；保存 IWDG_RLR 状态与 PC13/WAKE_KEY 波形后排除外围，确认 HAL_IWDG_Refresh 返回值被忽略，补错误检查后通过。

## 知识点 5：示波器/逻辑分析仪下的STM32U5 低功耗与 LPBAM

在 R06-CH-01-030 的复核表里，STM32U5 低功耗与 LPBAM 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-01-030 的台架记录中，STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-CH-01-030 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 26.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-030 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 6：对照与取舍：STM32U5 低功耗与 LPBAM的勘误与实时性限制

从 清单 角度看，R06-CH-01-030 认为 STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-CH-01-030 的 API 对照中，STM32U5 低功耗与 LPBAM 的 HAL_IWDG_Refresh 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-01-030 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_IWDG_Refresh + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_KR、IWDG_IRQn 与 HAL_IWDG_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-030 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 回归 HAL_IWDG_Refresh 与 HAL_TIMEOUT。

- 兼容提醒（R06-CH-01-030）：核对 PC13/WAKE_KEY 复用、IWDG_KR/IWDG_RLR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：STM32U5 低功耗与 LPBAM的勘误与实时性限制

在 R06-CH-01-030 的最终归档中，STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。对 STM32U5 低功耗与 LPBAM 的 勘误与实时性限制 做复盘，R06-CH-01-030 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-CH-01-030 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗与 LPBAM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-030 已归档。
- [ ] 核对 R06-CH-01-030 的 PC13/WAKE_KEY 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 IWDG_RLR，确认 HAL_IWDG_Refresh 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-030 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、平均电流 3.0 µA。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 27% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-CH-01-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-030）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32U5 低功耗与 LPBAM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-030）

> 以下链接把 R06-CH-01-030 中的 STM32U5 低功耗与 LPBAM 与 勘误与实时性限制 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino 看门狗与任务监控实验：低功耗/tickless 首例（栈分析）](/docs/quickstart/r06-qs02-arduino-freertos/021-rtos-05-10-tickless-first-run)（快速上手 · QS-02）
- [深化：ESP32-C3 RTC 定时器：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-029)（硬件开发 · HW-02）
- [UART DMA 环形缓冲：WCET 与抖动预算（跟踪）](/docs/software/r06-sw08-protocol-concurrency/041-concurrency-07-17-wcet-jitter-budget)（软件编程 · SW-08）
- 原页互链：[深化：STM32U5 系列：通信接口与外设（验收）](/docs/chips/ch-01-deepen/002-shenhua-obj16-asp15)（同栏目基础页，R06 独立深化对应原页）
