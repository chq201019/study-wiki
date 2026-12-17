---
category: quickstart
description: CubeIDE 调试与跟踪验证首例的验收自测与复盘：面向 QS-03 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-QS-03-056）。
round: R06
sources:
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Arm CMSIS-RTOS2 API 文档（osThreadNew/osSemaphoreAcquire/osMessageQueueNew/osTimerNew，v2.3，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- quickstart
- qs-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/stack
- stack
- topic/trace
- trace
- topic/freertos
- freertos
- topic/cortex-m
- cortex-m
- platform/stm
- new
title: CubeIDE 调试与跟踪验证首例：验收自测与复盘（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# CubeIDE 调试与跟踪验证首例：验收自测与复盘（排错）

> 结论先行：R06-QS-03-056 面向 **CubeIDE 调试与跟踪验证首例** 的 **验收自测与复盘**，在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 上用 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-QS-03-056：CubeIDE 调试与跟踪验证首例与验收自测与复盘的边界

R06-QS-03-056 把 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 拆成时钟、PC13/WAKE_KEY 电平、IWDG_PR 状态与 RTC_Alarm_IRQn 计数四层，任一层不吻合即判失败。开始 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 之前，R06-QS-03-056 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-QS-03-056；对象：CubeIDE 调试与跟踪验证首例（QS-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位。
- 目标模式：排错；主参考：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS。
- 核心判据：PC13/WAKE_KEY 波形、IWDG_PR 读回与 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 同时成立（R06-QS-03-056）。

- R06-QS-03-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CubeIDE 调试与跟踪验证首例（QS-03）：SWO 2 MHz，ITM 打印，Ozone 查看 FreeRTOS 任务列表与栈水位 |
| F2 关键条件 | 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | IWDG_PR 与 IWDG_RLR；接口调用 HAL_PWR_EnterSTOPMode / HAL_IWDG_Refresh |
| F4 引脚/通道 | PC13/WAKE_KEY；中断/事件 RTC_Alarm_IRQn |
| F5 异常与边界 | HAL_TIMEOUT；HAL_ERROR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 384 B |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪；记录号 R06-QS-03-056 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CubeIDE 调试与跟踪验证首例的验收自测与复盘数据表与误差

复核 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 时，R06-QS-03-056 对照 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。测 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 时，R06-QS-03-056 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-QS-03-056 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-QS-03-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | HAL_TIMEOUT | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-QS-03-056 的数值口径为 calculated，在 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件下用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 复核；超差时按故障树核对 PC13/WAKE_KEY 与 IWDG_RLR。

## 知识点 3：排错路径：验收自测与复盘与IWDG_RLR

若 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 只在高负载失败，R06-QS-03-056 对比空载与满载下的 IWDG_PR 读回、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与日志差异。若 CubeIDE 调试与跟踪验证首例 出现 HAL_TIMEOUT，R06-QS-03-056 先保存 IWDG_RLR 状态与 PC13/WAKE_KEY 波形或日志，再用最小配置隔离外围。

- R06-QS-03-056 的故障与错误索引：

| 症状/错误线索（R06-QS-03-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PC13/WAKE_KEY 复用、时钟未起、IWDG_PR 未使能 | 读回 IWDG_PR 与 IWDG_RLR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_TIMEOUT | 优先级/栈/超时配置或远端错误 | 查 RTC_Alarm_IRQn 计数、PC13/WAKE_KEY 波形与 HAL_PWR_EnterSTOPMode 返回值 | 修正配置、栈大小或超时 |
| HAL_ERROR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-QS-03-056 的边界测试覆盖 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 HAL_TIMEOUT / HAL_ERROR，每次只改一个变量并保留前后证据。

- 边界清单（R06-QS-03-056）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HAL_TIMEOUT 与 HAL_ERROR；修复前后写回复盘表。

## 知识点 4：CubeIDE 调试与跟踪验证首例与相邻方案对照

在 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 与相邻平台之间移植 CubeIDE 调试与跟踪验证首例 时，R06-QS-03-056 先对齐时钟/优先级与接口电平，再迁移 HAL_PWR_EnterSTOPMode 调用。跨平台移植检查（R06-QS-03-056）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-QS-03-056 的跨平台与替代方案对照：

| 对照维度（R06-QS-03-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS + HAL_PWR_EnterSTOPMode + PC13/WAKE_KEY | STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 验证 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IWDG_PR、RTC_Alarm_IRQn 与 HAL_IWDG_Refresh 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-QS-03-056 所引 STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 回归 HAL_PWR_EnterSTOPMode 与 HAL_TIMEOUT。

- 兼容提醒（R06-QS-03-056）：核对 PC13/WAKE_KEY 复用、IWDG_PR/IWDG_RLR 位域与 RTC_Alarm_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：CubeIDE 调试与跟踪验证首例的验收自测与复盘

量产前复核 CubeIDE 调试与跟踪验证首例，R06-QS-03-056 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 CubeIDE 调试与跟踪验证首例 时，R06-QS-03-056 至少检查 PC13/WAKE_KEY 波形、IWDG_PR 读回、RTC_Alarm_IRQn 计数、任务状态与日志五类证据。

- R06-QS-03-056 交付前逐项勾选：
- [ ] 确认 CubeIDE 调试与跟踪验证首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链版本（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）与记录号 R06-QS-03-056 已归档。
- [ ] 核对 R06-QS-03-056 的 PC13/WAKE_KEY 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_PR 与 IWDG_RLR，确认 HAL_PWR_EnterSTOPMode 调用成功且无 HAL_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-QS-03-056 的 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 与 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 48% 与异常注入、HAL_ERROR 注入。
- [ ] 保存 R06-QS-03-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-QS-03-056 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-QS-03-056）：STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 CubeIDE 调试与跟踪验证首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：CubeIDE 调试与跟踪验证首例的验收自测与复盘

R06-QS-03-056 将 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。在 R06-QS-03-056 中，HAL_PWR_EnterSTOPMode 调用后必须检查返回值；失败按 HAL_TIMEOUT 分支记录 IWDG_RLR 与 PC13/WAKE_KEY 状态。

- 可复现步骤（R06-QS-03-056）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 FreeRTOS 工具链（STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪）版本与目标型号，记录 R06-QS-03-056 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PC13/WAKE_KEY 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IWDG_PR、IWDG_RLR，调用 HAL_PWR_EnterSTOPMode 并立即读回。
4. 以 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 条件触发测试，保存 PC13/WAKE_KEY 波形或日志与 HAL_IWDG_Refresh 输出，按 R06-QS-03-056 记录 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、平均电流 25.0 µA。
5. 注入 HAL_TIMEOUT 对应异常，确认 RTC_Alarm_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-QS-03-056）。

- 主代码示例（R06-QS-03-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-QS-03-056 | CubeIDE 调试与跟踪验证首例 | 验收自测与复盘 | 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz */
/* 平台：STM32Cube HAL/LL 与 STM32 系列 FreeRTOS；工具链：STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    28
#define R06_PERIOD_MS    1
#define R06_WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IWDG_PR / IWDG_RLR 复位值，参考 3.3 V */
    /* 2) 引脚与中断：PC13/WAKE_KEY，事件源 RTC_Alarm_IRQn */
    /* 3) 平台入口：HAL_PWR_EnterSTOPMode */
HAL_PWR_EnterSTOPMode;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：HAL_IWDG_Refresh；错误 HAL_TIMEOUT 记录到 IWDG_RLR */
    HAL_IWDG_Refresh;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=28/31, stack=192 words (768 B) */
    /* 条件：看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；队列 8 x 4 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* HAL_TIMEOUT / HAL_ERROR */
    }
    return 0;
}
/* platform=stm cid=R06-QS-03-056 reg=IWDG_PR pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn */
/* 低功耗：看门狗 200 ms，休眠 25.0 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（R06-QS-03-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-QS-03-056 台架/跟踪检查：CubeIDE 调试与跟踪验证首例 / 验收自测与复盘
# 期望：看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz；IWDG_PR 读回与写入一致，PC13/WAKE_KEY 波形/电平正常
# 若失败：先查 IWDG_RLR 状态位、HAL_TIMEOUT 与 HAL_ERROR，再记录 5 任务、tick 250 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 25.0 µA、唤醒 5 µs、栈水位 96 words
echo "case=R06-QS-03-056 batch=QS-03 topic=rtos pin=PC13/WAKE_KEY irq=RTC_Alarm_IRQn tool=STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪"
```


> 案例 R06-QS-03-056：排错 验证中 CubeIDE 调试与跟踪验证首例 触发“HAL_TIMEOUT”；现场先量 3.3 V 与 PC13/WAKE_KEY，再用 STM32CubeIDE + ST-LINK + 示波器/逻辑分析仪 观察 RTC_Alarm_IRQn 与日志，读回 IWDG_PR 发现配置位未生效，修正后恢复 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz。

## 知识点 7：公式与事实：CubeIDE 调试与跟踪验证首例的验收自测与复盘

从 IWDG_PR 位域看，R06-QS-03-056 将 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 归因于优先级编码、时钟源选择与 IWDG_RLR 使能位三项。从机制看，STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s；这解释了 R06-QS-03-056 中 CubeIDE 调试与跟踪验证首例 的 验收自测与复盘 为何要同时核对 IWDG_PR 与 IWDG_RLR。

- 平台事实（R06-QS-03-056）：STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。
- 对象与接口（R06-QS-03-056）：CubeIDE 调试与跟踪验证首例 须同时核对 PC13/WAKE_KEY、IWDG_PR 与 IWDG_RLR 的读回条件。
- 公式展开（R06-QS-03-056）：看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 384 B。

- R06-QS-03-056 的公式口径按 看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-QS-03-056 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 平台参数速查（R06-QS-03-056） | STM32Cube HAL/LL 与 STM32 系列 FreeRTOS · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | IWDG_KR、IWDG_PR、IWDG_RLR、PWR_CR1 |
| 接口调用 | HAL_IWDG_Start、HAL_IWDG_Refresh、HAL_PWR_EnterSTOPMode、HAL_RTCEx_SetWakeUpTimer |
| 引脚/通道 | PA8/WDI、PC13/WAKE_KEY、PB4/WDT_TP |
| 中断/事件 | IWDG_IRQn、RTC_Alarm_IRQn、EXTI15_10_IRQn |
| 错误/边界 | HAL_TIMEOUT、HAL_ERROR、HAL_BUSY |
| 平台事实 | STM32L4 Stop 2 典型 1.1 µA，LPTIM1 由 LSE 32.768 kHz 驱动，唤醒时间约 30 µs。；STM32 IWDG 由 40 kHz LSI 驱动 12 位递减计数器，预分频 64、重载 4095 时超时约 6.5 s。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 28/31、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×4 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-QS-03-056 的核对基线（STM32Cube HAL/LL 与 STM32 系列 FreeRTOS，2026-12-17 资料口径）：

| 基线项（R06-QS-03-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 28/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 交叉链接（R06-QS-03-056）

> 以下链接把 R06-QS-03-056 中的 CubeIDE 调试与跟踪验证首例 与 验收自测与复盘 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（验收）](/docs/chips/r06-ch07-linux-soc-realtime/022-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
- [地回流与 ADC 采样：硬件故障与复位根因定位（跟踪）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/007-rtos-07-20-fault-reset-rootcause)（硬件开发 · HW-09）
- [裸机前后台迁移到 RTOS：竞态检测与临界区（量产）](/docs/software/r06-sw01-rtos-programming/103-rtos-kernel-15-15-race-critical-section)（软件编程 · SW-01）
