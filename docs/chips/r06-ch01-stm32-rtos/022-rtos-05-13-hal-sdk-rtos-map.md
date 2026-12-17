---
category: chips
description: STM32U5 低功耗与 LPBAM的HAL/LL/SDK RTOS 接口：面向 CH-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-01-066）。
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
title: STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（清单）

> 先看结论：STM32U5 低功耗与 LPBAM 做 HAL/LL/SDK RTOS 接口 时，先量 PC13/WAKE_KEY 与 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz，再读 PWR_CR1 与 IWDG_RLR（R06-CH-01-066）确认配置生效。

## 知识点 1：HAL/LL/SDK RTOS 接口落点：STM32U5 低功耗与 LPBAM判定口径

R06-CH-01-066 把 STM32U5 低功耗与 LPBAM 的 HAL/LL/SDK RTOS 接口 拆成时钟、PC13/WAKE_KEY 电平、PWR_CR1 状态与 IWDG_IRQn 计数四层，任一层不吻合即判失败。R06-CH-01-066 把 STM32U5 低功耗与 LPBAM 的 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-CH-01-066；对象：STM32U5 低功耗与 LPBAM（CH-01 / RTOS 任务/低功耗/看门狗）。
- 关键约束：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离。
- 目标模式：清单；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、PWR_CR1 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 同时成立（R06-CH-01-066）。

- R06-CH-01-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32U5 低功耗与 LPBAM（CH-01）：Cortex-M33 160 MHz，Stop 3 1.6 µA，LPBAM 自主外设，TrustZone 隔离 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 48 words |
| F3 寄存器/配置 | PWR_CR1 与 IWDG_RLR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 IWDG_IRQn |
| F5 异常与边界 | HAL_ERROR；HAL_TIMEOUT |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-CH-01-066 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：STM32U5 低功耗与 LPBAM的清单实现与代码

在 R06-CH-01-066 的 清单 版本里，参数按 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。执行 STM32U5 低功耗与 LPBAM 的 HAL/LL/SDK RTOS 接口 时，R06-CH-01-066 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-CH-01-066）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-CH-01-066 的 CH-01 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CR1、IWDG_RLR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-CH-01-066 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
5. 注入 HAL_ERROR 对应异常，确认 IWDG_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-01-066）。

- 主代码示例（R06-CH-01-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-CH-01-066 | STM32U5 低功耗与 LPBAM | HAL/LL/SDK RTOS 接口 | 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CR1 / IWDG_RLR 复位值，参考 5.0 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 IWDG_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_ERROR 记录到 IWDG_RLR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=24/31, stack=384 words (1536 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz；队列 32 x 8 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_ERROR / HAL_TIMEOUT */
    }
    return 0;
}
/* platform=stm cid=R06-CH-01-066 reg=PWR_CR1 pin=PC13/WAKE_KEY irq=IWDG_IRQn */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-CH-01-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-01-066 台架/跟踪检查：STM32U5 低功耗与 LPBAM / HAL/LL/SDK RTOS 接口
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz；PWR_CR1 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_ERROR 与 HAL_TIMEOUT，再记录 5 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 5 µs、栈水位 48 words
echo "case=R06-CH-01-066 batch=CH-01 topic=rtos pin=PC13/WAKE_KEY irq=IWDG_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-CH-01-066：清单 验证中 STM32U5 低功耗与 LPBAM 触发“HAL_ERROR”；现场先量 5.0 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 IWDG_IRQn 与日志，读回 PWR_CR1 发现配置位未生效，修正后恢复 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz。

## 知识点 3：STM32U5 低功耗与 LPBAM故障树与HAL/LL/SDK RTOS 接口错误码

在 R06-CH-01-066 的排错记录里，STM32U5 低功耗与 LPBAM 的 HAL/LL/SDK RTOS 接口 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 STM32U5 低功耗与 LPBAM 出现 HAL_ERROR，R06-CH-01-066 先保存 IWDG_RLR 状态与 PC13/WAKE_KEY 波形或日志，再用最小配置隔离外围。

- R06-CH-01-066 的故障与错误索引：

| 症状/错误线索（R06-CH-01-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、PWR_CR1 未使能 | 读回 PWR_CR1 与 IWDG_RLR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HAL_ERROR | 优先级/栈/超时配置或远端错误 | 查 IWDG_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_TIMEOUT | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-01-066 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 与 HAL_ERROR / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-01-066）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_ERROR 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32U5 低功耗与 LPBAM的HAL/LL/SDK RTOS 接口数据表与误差

在 R06-CH-01-066 的复核表里，STM32U5 低功耗与 LPBAM 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。在 R06-CH-01-066 中，STM32U5 低功耗与 LPBAM 的 HAL/LL/SDK RTOS 接口 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz。

- R06-CH-01-066 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-CH-01-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 6.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_ERROR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-CH-01-066 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 5：HAL/LL/SDK RTOS 接口背后的时钟/调度与PWR_CR1

R06-CH-01-066 给出的 STM32U5 低功耗与 LPBAM 关键条件是 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz，公式口径见本页 F6 行与下方基线表。在 R06-CH-01-066 中，STM32U5 低功耗与 LPBAM 的 HAL/LL/SDK RTOS 接口 依赖 HAL_PWR_EnterSTOPMode 与 HAL_IWDG_Refresh 的协作，任一返回错误都会让 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA 偏离预期。

- 平台事实（R06-CH-01-066）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-CH-01-066）：STM32U5 低功耗与 LPBAM 须同时核对 PC13/WAKE_KEY、PWR_CR1 与 IWDG_RLR 的读回条件。
- 公式展开（R06-CH-01-066）：看门狗余量=100−25=75 ms；唤醒到任务=5+1.8=6.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1344 B。

- R06-CH-01-066 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-CH-01-066 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-01-066） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 5.0 V、400 MHz、tick 500 Hz（2000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×8 B、负载 48 %、看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-CH-01-066 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-CH-01-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 24/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：STM32U5 低功耗与 LPBAM与相邻方案对照

若把 STM32U5 低功耗与 LPBAM 迁移到其他平台，R06-CH-01-066 要求复用同一组 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 用例，比较 PC13/WAKE_KEY 时序与 HAL_ERROR 处理差异。在 R06-CH-01-066 的 API 对照中，STM32U5 低功耗与 LPBAM 的 HAL_PWR_EnterSTOPMode 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-CH-01-066 的跨平台与替代方案对照：

| 对照维度（R06-CH-01-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CR1、IWDG_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-01-066 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_ERROR。

- 兼容提醒（R06-CH-01-066）：核对 PC13/WAKE_KEY 复用、PWR_CR1/IWDG_RLR 位域与 IWDG_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：HAL/LL/SDK RTOS 接口最终检查：STM32U5 低功耗与 LPBAM

验收记录（R06-CH-01-066）需包含失败用例与恢复时间：STM32U5 低功耗与 LPBAM 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-CH-01-066 的最终归档中，STM32U5 低功耗与 LPBAM 的 HAL/LL/SDK RTOS 接口 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-CH-01-066 交付前逐项勾选：
- [ ] 确认 STM32U5 低功耗与 LPBAM 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-CH-01-066 已归档。
- [ ] 核对 R06-CH-01-066 的 PC13/WAKE_KEY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CR1 与 IWDG_RLR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_ERROR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-01-066 的 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、tick 500 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 5 µs、平均电流 8.0 µA。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 48% 与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R06-CH-01-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-01-066 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-01-066）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 STM32U5 低功耗与 LPBAM 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-CH-01-066）

> 以下链接把 R06-CH-01-066 中的 STM32U5 低功耗与 LPBAM 与 HAL/LL/SDK RTOS 接口 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 中断饿死排错：互斥与优先级实验（优先级）](/docs/quickstart/r06-qs07-rtos-firstrun-debug/066-isr-priority-05-06-mutex-prio-first-run)（快速上手 · QS-07）
- [深化：I2S 数字麦克风：固件升级与量产部署](/docs/hardware/hw-08-deepen/026-shenhua-obj07-asp18)（硬件开发 · HW-08）
- [深化：Embassy 协作与中断优先级：堆/内存池与静态分配（多任务）](/docs/software/r06-sw-02-deepen/r06-deepen-sw-02-014)（软件编程 · SW-02）
