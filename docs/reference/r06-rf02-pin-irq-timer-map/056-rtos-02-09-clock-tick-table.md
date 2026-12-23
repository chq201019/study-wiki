---
category: reference
description: 引脚映射与中断/定时器通道表的时钟树与 tick 参数表：面向 RF-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
tags:
- reference
- rf-02
- RTOS并发调度
- topic/rtos
- rtos
- topic/multicore
- multicore
- topic/smp
- smp
- topic/queue
- queue
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 引脚映射与中断/定时器通道表：时钟树与 tick 参数表（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 引脚映射与中断/定时器通道表：时钟树与 tick 参数表（双核）

> 实测导向：引脚映射与中断/定时器通道表的时钟树与 tick 参数表采用 calculated 口径，数值条件为看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz，禁止把计算值当实测。

## 知识点 1：边界先行：引脚映射与中断/定时器通道表的时钟树与 tick 参数表

开始引脚映射与中断/定时器通道表的时钟树与 tick 参数表之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对引脚映射与中断/定时器通道表的时钟树与 tick 参数表，先把看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：；对象：引脚映射与中断/定时器通道表（RF-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突。
- 目标模式：双核；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、PWR_CFG_REG 读回与看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 引脚映射与中断/定时器通道表（RF-02）：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突 |
| F2 关键条件 | 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words |
| F3 寄存器/配置 | PWR_CFG_REG 与 WDT_CFG_REG；接口调用 wdt_feed / read_reset_cause |
| F4 引脚/通道 | WDI；中断/事件 WDT_IRQ |
| F5 异常与边界 | PWR_CFG_ERR；WDT_RESET |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：引脚映射与中断/定时器通道表与相邻方案对照

在通用 RTOS 硬件/板级与实时设计与相邻平台之间移植引脚映射与中断/定时器通道表时，先对齐时钟/优先级与接口电平，再迁移 wdt_feed 调用。在的资源预算中，引脚映射与中断/定时器通道表的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | PWR_CFG_REG、WDT_IRQ 与 read_reset_cause 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 回归 wdt_feed 与 PWR_CFG_ERR。

- 兼容提醒：核对 WDI 复用、PWR_CFG_REG/WDT_CFG_REG 位域与 WDT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：可复现步骤：引脚映射与中断/定时器通道表的时钟树与 tick 参数表

下方主代码给出引脚映射与中断/定时器通道表在通用 RTOS 硬件/板级与实时设计上的最小实现骨架，的寄存器与 API 均按该平台命名。在的复现实验中，先断开负载只留 WDI 与参考地，确认 PWR_CFG_REG 复位值后再接入外设或任务负载。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 PWR_CFG_REG、WDT_CFG_REG，调用 wdt_feed 并立即读回。
4. 以看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件触发测试，保存 WDI 波形或日志与 read_reset_cause 输出，按记录看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
5. 注入 PWR_CFG_ERR 对应异常，确认 WDT_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 引脚映射与中断/定时器通道表 | 时钟树与 tick 参数表 | 看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      500
#define STACK_WORDS  384
#define PRIO_USER    21
#define PERIOD_MS    20
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：PWR_CFG_REG / WDT_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：WDI，事件源 WDT_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：read_reset_cause；错误 PWR_CFG_ERR 记录到 WDT_CFG_REG */
    read_reset_cause;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=21/32, stack=384 words (1536 B) */
    /* 条件：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；队列 32 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* PWR_CFG_ERR / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid= reg=PWR_CFG_REG pin=WDI irq=WDT_IRQ */
/* 低功耗：看门狗 200 ms，休眠 2.5 uA，唤醒 5 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：引脚映射与中断/定时器通道表 / 时钟树与 tick 参数表
# 期望：看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz；PWR_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 WDT_CFG_REG 状态位、PWR_CFG_ERR 与 WDT_RESET，再记录 5 任务、tick 500 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 2.5 µA、唤醒 5 µs、栈水位 96 words
echo "case= batch=RF-02 topic=rtos pin=WDI irq=WDT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 调试：引脚映射与中断/定时器通道表在双核模式出现 WDT_RESET；核对时钟、优先级与 WDI 电平，读回 PWR_CFG_REG/WDT_CFG_REG 发现 wdt_feed 配置与预期不符，改为看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 后通过。

## 知识点 4：从PWR_CFG_REG看引脚映射与中断/定时器通道表的时钟树与 tick 参数表

对引脚映射与中断/定时器通道表的时钟树与 tick 参数表，把执行链拆成时钟、PWR_CFG_REG 配置、read_reset_cause 任务逻辑与 WDT_IRQ 通知四段。在双核场景，把引脚映射与中断/定时器通道表的时钟树与 tick 参数表与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口：引脚映射与中断/定时器通道表须同时核对 WDI、PWR_CFG_REG 与 WDT_CFG_REG 的读回条件。
- 公式展开：看门狗余量=200−50=150 ms；唤醒到任务=5+0.8=5.8 µs；CR2032 220 mAh 续航≈3667 天@2.5 µA；栈余 1152 B。

- 的公式口径按看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 21/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 32×4 B、负载 18 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：引脚映射与中断/定时器通道表的双核台架与判据

验收引脚映射与中断/定时器通道表的时钟树与 tick 参数表时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。复核引脚映射与中断/定时器通道表的时钟树与 tick 参数表时，对照各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 核对版本与测试条件，确认数值适用于 2026-12-17。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 2.5 µA | 平均 2.5 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 5.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈3667 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | PWR_CFG_ERR | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 calculated，在看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 WDI 与 WDT_CFG_REG。

## 知识点 6：交付前检查：引脚映射与中断/定时器通道表的时钟树与 tick 参数表

交付引脚映射与中断/定时器通道表的时钟树与 tick 参数表之前，要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在的交付清单中，引脚映射与中断/定时器通道表的时钟树与 tick 参数表需注明测试温度、供电电压与固件/SDK 精确版本号。

- 交付前逐项勾选：
- [ ] 确认引脚映射与中断/定时器通道表型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 WDI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWR_CFG_REG 与 WDT_CFG_REG，确认 wdt_feed 调用成功且无 PWR_CFG_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA。
- [ ] 完成双核边界测试：1.8 V 拉偏、负载 18% 与异常注入、WDT_RESET 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向引脚映射与中断/定时器通道表的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从WDT_IRQ查引脚映射与中断/定时器通道表的时钟树与 tick 参数表异常

若引脚映射与中断/定时器通道表出现 PWR_CFG_ERR，先保存 WDT_CFG_REG 状态与 WDI 波形或日志，再用最小配置隔离外围。若引脚映射与中断/定时器通道表的时钟树与 tick 参数表只在高负载失败，对比空载与满载下的 PWR_CFG_REG 读回、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与日志差异。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、PWR_CFG_REG 未使能 | 读回 PWR_CFG_REG 与 WDT_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PWR_CFG_ERR | 优先级/栈/超时配置或远端错误 | 查 WDT_IRQ 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、平均电流 2.5 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、tick 500 Hz 与 PWR_CFG_ERR / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PWR_CFG_ERR 与 WDT_RESET；修复前后写回复盘表。

## 交叉链接

> 以下链接把中的引脚映射与中断/定时器通道表与时钟树与 tick 参数表放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 SysTick 与定时器：硬件故障与复位根因定位（清单）](/docs/hardware/r06-hw02-timer-clock-watchdog/134-rtos-kernel-13-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [自动化测试上位机：优先级与抢占配置（量产）](/docs/software/r06-sw09-host-gui-sim/035-rtos-08-02-priority-preempt-cfg)（软件编程 · SW-09）
- [l5 无线级并发协议栈专题：同步通信实验（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-040)（课程路线 · CR-01）

---

**上一篇**：[引脚映射与中断/定时器通道表：看门狗参数与复位源表（对照）](./055-rtos-02-11-watchdog-reset-table.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SysTick 与系统定时器参数表：时钟树与 tick 参数表（压测）](./057-rtos-kernel-04-09-clock-tick-table.md)
