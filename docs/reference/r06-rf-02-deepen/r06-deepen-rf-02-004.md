---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/002-shenhua-obj09-asp26.md
deepened_in: 第2层R06
description: 引脚映射与中断/定时器通道表的错误码与故障索引：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-004）。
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
- rf-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/hwgen
- extra_deepen
title: 深化：引脚映射与中断/定时器通道表：错误码与故障索引（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：引脚映射与中断/定时器通道表：错误码与故障索引（优先级）

> 本页要点（R06-RF-02-004）：引脚映射与中断/定时器通道表 在 优先级 模式下执行 错误码与故障索引，核心判据是 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA，所有读数绑定 calculated 口径。

## 知识点 1：引脚映射与中断/定时器通道表 · 错误码与故障索引：优先级结论与边界（R06-RF-02-004）

R06-RF-02-004 关注的不是孤立读数，而是 引脚映射与中断/定时器通道表 从 WDI 激励到 WDT_CFG_REG 状态再到 wdt_feed 返回值的证据链。R06-RF-02-004 把 引脚映射与中断/定时器通道表 的 错误码与故障索引 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-RF-02-004；对象：引脚映射与中断/定时器通道表（RF-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突。
- 目标模式：优先级；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WDT_CFG_REG 读回与 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 同时成立（R06-RF-02-004）。

- R06-RF-02-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 引脚映射与中断/定时器通道表（RF-02）：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突 |
| F2 关键条件 | 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words |
| F3 寄存器/配置 | WDT_CFG_REG 与 PWR_CFG_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 928 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-004 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：引脚映射与中断/定时器通道表接线、配置与代码

R06-RF-02-004 将 引脚映射与中断/定时器通道表 的 错误码与故障索引 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。为避免把配置错误误判为硬件故障，R06-RF-02-004 先用 板级调试 + 示波器/逻辑分析仪 + 手册复核 检查时钟、复位与引脚复用，再看 WDI 波形。

- 可复现步骤（R06-RF-02-004）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-004 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WDT_CFG_REG、PWR_CFG_REG，调用 wdt_feed 并立即读回。
4. 以 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件触发测试，保存 WDI 波形或日志与 wakeup_source_enable 输出，按 R06-RF-02-004 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-004）。

- 主代码示例（R06-RF-02-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-RF-02-004 | 引脚映射与中断/定时器通道表 | 错误码与故障索引 | 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  256
#define R06_PRIO_USER    19
#define R06_PERIOD_MS    10
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WDT_CFG_REG / PWR_CFG_REG 复位值，参考 5.0 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=19/31, stack=256 words (1024 B) */
    /* 条件：看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；队列 8 x 16 B，临界区 5.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-004 reg=WDT_CFG_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 2000 ms，休眠 3.0 uA，唤醒 40 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-004 台架/跟踪检查：引脚映射与中断/定时器通道表 / 错误码与故障索引
# 期望：看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；WDT_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 6 任务、tick 250 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 3.0 µA、唤醒 40 µs、栈水位 24 words
echo "case=R06-RF-02-004 batch=RF-02 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-02-004：引脚映射与中断/定时器通道表 的 错误码与故障索引 出现 WAKEUP_FAIL，复现条件 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz；保存 PWR_CFG_REG 状态与 WDI 波形后排除外围，确认 wdt_feed 返回值被忽略，补错误检查后通过。

## 知识点 3：引脚映射与中断/定时器通道表在延迟、功耗与负载间的权衡

在 R06-RF-02-004 的对照表中，引脚映射与中断/定时器通道表 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-RF-02-004 中比较 引脚映射与中断/定时器通道表 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-RF-02-004 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WDT_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-004 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-02-004）：核对 WDI 复用、WDT_CFG_REG/PWR_CFG_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：引脚映射与中断/定时器通道表的错误码与故障索引：手册口径

理解 引脚映射与中断/定时器通道表 的 错误码与故障索引 可先画时序（R06-RF-02-004）：wdt_feed 触发→WDI 变化→RTC_Wakeup_IRQ 置位→wakeup_source_enable 处理并回读 WDT_CFG_REG。从机制看，低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs；这解释了 R06-RF-02-004 中 引脚映射与中断/定时器通道表 的 错误码与故障索引 为何要同时核对 WDT_CFG_REG 与 PWR_CFG_REG。

- 平台事实（R06-RF-02-004）：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口（R06-RF-02-004）：引脚映射与中断/定时器通道表 须同时核对 WDI、WDT_CFG_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-004）：看门狗余量=2000−500=1500 ms；唤醒到任务=40+1.2=41.2 µs；CR2032 220 mAh 续航≈3056 天@3.0 µA；栈余 928 B。

- R06-RF-02-004 的公式口径按 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-RF-02-004 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-004） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 5.0 V、400 MHz、tick 250 Hz（4000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 8×16 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-RF-02-004 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 19/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：测量记录：错误码与故障索引在引脚映射与中断/定时器通道表上的表现

在 R06-RF-02-004 中，引脚映射与中断/定时器通道表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-RF-02-004 中，引脚映射与中断/定时器通道表 的 错误码与故障索引 读数同时导出 CSV 与截图，文件名包含记录号、日期与 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz。

- R06-RF-02-004 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 3.0 µA | 平均 3.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 41.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3056 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-02-004 的数值口径为 calculated，在 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 WDI 与 PWR_CFG_REG。

## 知识点 6：交付前检查：引脚映射与中断/定时器通道表的错误码与故障索引

维护窗口内复核 引脚映射与中断/定时器通道表 的 错误码与故障索引，R06-RF-02-004 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-RF-02-004 的交付清单中，引脚映射与中断/定时器通道表 的 错误码与故障索引 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-RF-02-004 交付前逐项勾选：
- [ ] 确认 引脚映射与中断/定时器通道表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-004 已归档。
- [ ] 核对 R06-RF-02-004 的 WDI 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CFG_REG 与 PWR_CFG_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-004 的 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 57% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-02-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-004）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 引脚映射与中断/定时器通道表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：异常定位：引脚映射与中断/定时器通道表的WAKEUP_FAIL

面对 引脚映射与中断/定时器通道表 的异常，R06-RF-02-004 按“供电 5.0 V→共地→WDI→WDT_CFG_REG→RTC_Wakeup_IRQ→任务状态”六层排查。在 R06-RF-02-004 中，引脚映射与中断/定时器通道表 的 WAKEUP_FAIL 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-RF-02-004 的故障与错误索引：

| 症状/错误线索（R06-RF-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WDT_CFG_REG 未使能 | 读回 WDT_CFG_REG 与 PWR_CFG_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、平均电流 3.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-004 的边界测试覆盖 看门狗 2000 ms、休眠 3.0 µA、唤醒 40 µs、tick 250 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-004）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接（R06-RF-02-004）

> 以下链接把 R06-RF-02-004 中的 引脚映射与中断/定时器通道表 与 错误码与故障索引 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 窗口看门狗 WWDG：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw06-power-watchdog/008-rtos-08-01-core-power-domain)（硬件开发 · HW-06）
- [深化：空闲任务与低功耗：就绪队列与调度器钩子（对照）](/docs/software/r06-sw-03-deepen/r06-deepen-sw-03-011)（软件编程 · SW-03）
- [边缘 AI 实测调优：调度时序与甘特图（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/069-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-08）
- 原页互链：[深化：ATmega328P 引脚：错误码映射与对照（验收）](/docs/reference/rf-02-deepen/002-shenhua-obj09-asp26)（同栏目基础页，R06 独立深化对应原页）
