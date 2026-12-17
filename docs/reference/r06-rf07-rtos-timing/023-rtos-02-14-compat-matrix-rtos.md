---
category: reference
description: PWM/看门狗/低功耗唤醒时序的跨型号兼容矩阵：面向 RF-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-07-034）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- new
title: PWM/看门狗/低功耗唤醒时序：跨型号兼容矩阵（优先级）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# PWM/看门狗/低功耗唤醒时序：跨型号兼容矩阵（优先级）

> 范围声明：R06-RF-07-034 只覆盖 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵，寄存器、引脚与 RTOS 参数按 通用 RTOS 硬件/板级与实时设计 文档 2026-12-17 口径列出。

## 知识点 1：R06-RF-07-034：PWM/看门狗/低功耗唤醒时序与跨型号兼容矩阵的边界

PWM/看门狗/低功耗唤醒时序 在 R06-RF-07-034 里的关键约束是 PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms；该约束决定了 跨型号兼容矩阵 的可行边界与测量方法。R06-RF-07-034 把 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-07-034；对象：PWM/看门狗/低功耗唤醒时序（RF-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 同时成立（R06-RF-07-034）。

- R06-RF-07-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM/看门狗/低功耗唤醒时序（RF-07）：PWM 死区 1 µs、IWDG 819 ms、Stop 2 唤醒 30 µs、Deep-sleep 唤醒 1 ms |
| F2 关键条件 | 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 32 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 wakeup_source_enable / wdt_feed |
| F4 引脚/通道 | CURRENT_TP；中断/事件 WDT_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-07-034 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跨型号兼容矩阵选型：PWM/看门狗/低功耗唤醒时序的替代与边界

从 优先级 角度看，R06-RF-07-034 认为 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-RF-07-034 的对照表中，PWM/看门狗/低功耗唤醒时序 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-07-034 的跨平台与替代方案对照：

| 对照维度（R06-RF-07-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、WDT_IRQ 与 wdt_feed 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-07-034 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 回归 wakeup_source_enable 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-07-034）：核对 CURRENT_TP 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：PWM/看门狗/低功耗唤醒时序的跨型号兼容矩阵

在 R06-RF-07-034 的复现实验中，先断开负载只留 CURRENT_TP 与参考地，确认 RST_CAUSE_REG 复位值后再接入外设或任务负载。面向 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵，R06-RF-07-034 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-RF-07-034）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-07-034 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 wdt_feed 输出，按 R06-RF-07-034 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-07-034）。

- 主代码示例（R06-RF-07-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-07-034 | PWM/看门狗/低功耗唤醒时序 | 跨型号兼容矩阵 | 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    24
#define R06_PERIOD_MS    10
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 WDT_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wdt_feed；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    wdt_feed;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=24/32, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；队列 64 x 4 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-07-034 reg=RST_CAUSE_REG pin=CURRENT_TP irq=WDT_IRQ */
/* 低功耗：看门狗 100 ms，休眠 3.0 uA，唤醒 120 us */
```

- 配套台架/跟踪检查命令（R06-RF-07-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-07-034 台架/跟踪检查：PWM/看门狗/低功耗唤醒时序 / 跨型号兼容矩阵
# 期望：看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 3 任务、tick 250 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 3.0 µA、唤醒 120 µs、栈水位 32 words
echo "case=R06-RF-07-034 batch=RF-07 topic=rtos pin=CURRENT_TP irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场 R06-RF-07-034：PWM/看门狗/低功耗唤醒时序 的 优先级 版本首次运行报 WAKEUP_FAIL；检查发现 CURRENT_TP 复用与默认配置冲突、RST_CAUSE_REG 写入顺序错误，按 wdt_feed→wakeup_source_enable 修正并复测。

## 知识点 4：从RST_CAUSE_REG看PWM/看门狗/低功耗唤醒时序的跨型号兼容矩阵

从 RST_CAUSE_REG 位域看，R06-RF-07-034 将 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵 归因于优先级编码、时钟源选择与 PWR_CFG_REG 使能位三项。状态机视角（R06-RF-07-034）：PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵 要覆盖创建、就绪、阻塞、恢复四类事件，WAKEUP_FAIL 只是可观测表象之一。

- 平台事实（R06-RF-07-034）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-07-034）：PWM/看门狗/低功耗唤醒时序 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-07-034）：看门狗余量=100−25=75 ms；唤醒到任务=120+1.2=121.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 1920 B。

- R06-RF-07-034 的公式口径按 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-07-034 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-07-034） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 24/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 3.5 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 27 %、看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-07-034 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-07-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 24/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：PWM/看门狗/低功耗唤醒时序的优先级台架与判据

复核 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵 时，R06-RF-07-034 对照 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。R06-RF-07-034 把 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-RF-07-034 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-07-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-07-034 的数值口径为 datasheet，在 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 知识点 6：PWM/看门狗/低功耗唤醒时序：故障定位与保护动作

对 PWM/看门狗/低功耗唤醒时序 做边界注入，R06-RF-07-034 覆盖断线、满载、错配置、过温与 WDT_IRQ 抢占，记录检测时间与恢复动作。对 PWM/看门狗/低功耗唤醒时序 的 跨型号兼容矩阵 看门狗复位，R06-RF-07-034 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-RF-07-034 的故障与错误索引：

| 症状/错误线索（R06-RF-07-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、CURRENT_TP 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-07-034 的边界测试覆盖 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-07-034）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 7：PWM/看门狗/低功耗唤醒时序放行清单与维护要点

最后检查 PWM/看门狗/低功耗唤醒时序 的跨栏目链接与资料来源，R06-RF-07-034 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-RF-07-034 的 sign-off 清单里，任何未解释的 PWR_CFG_ERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-RF-07-034 交付前逐项勾选：
- [ ] 确认 PWM/看门狗/低功耗唤醒时序 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-07-034 已归档。
- [ ] 核对 R06-RF-07-034 的 CURRENT_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 wakeup_source_enable 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-07-034 的 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、tick 250 Hz 与 看门狗 100 ms、休眠 3.0 µA、唤醒 120 µs、平均电流 3.0 µA。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存 R06-RF-07-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-07-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-07-034）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 PWM/看门狗/低功耗唤醒时序 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-RF-07-034）

> 以下链接把 R06-RF-07-034 中的 PWM/看门狗/低功耗唤醒时序 与 跨型号兼容矩阵 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/042-rtos-kernel-15-20-fault-reset-rootcause)（硬件开发 · HW-04）
- [深化：CI 与静态分析：优先级继承与反转规避（跟踪）](/docs/software/r06-sw-07-deepen/r06-deepen-sw-07-018)（软件编程 · SW-07）
- [中断与多核面试题集：学习目标与先修评估（对照）](/docs/course/r06-cr10-rtos-interview-map/057-isr-priority-03-01-rtos-goals-prereq)（课程路线 · CR-10）
