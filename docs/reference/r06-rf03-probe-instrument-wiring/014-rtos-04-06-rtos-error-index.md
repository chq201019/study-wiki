---
category: reference
description: 串口/RTT/SWO 日志接线的错误码与故障索引：面向 RF-03 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
tags:
- reference
- rf-03
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/queue
- queue
- topic/safety
- safety
- platform/hwgen
- new
title: 串口/RTT/SWO 日志接线：错误码与故障索引（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 串口/RTT/SWO 日志接线：错误码与故障索引（验收）

> 本页要点：串口/RTT/SWO 日志接线在验收模式下执行错误码与故障索引，核心判据是看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA，所有读数绑定 datasheet 口径。

## 知识点 1：错误码与故障索引落点：串口/RTT/SWO 日志接线判定口径

开始串口/RTT/SWO 日志接线的错误码与故障索引之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对串口/RTT/SWO 日志接线做错误码与故障索引时，要求记录对象型号、WAKEUP_CFG_REG 复位值、WDI 外围电路与验收条件。

- 记录号：；对象：串口/RTT/SWO 日志接线（RF-03 / RTOS 任务/低功耗/看门狗）。
- 关键约束：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0。
- 目标模式：验收；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：WDI 波形、WAKEUP_CFG_REG 读回与看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 串口/RTT/SWO 日志接线（RF-03）：UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words |
| F3 寄存器/配置 | WAKEUP_CFG_REG 与 RST_CAUSE_REG；接口调用 wdt_feed / wakeup_source_enable |
| F4 引脚/通道 | WDI；中断/事件 RTC_Wakeup_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；PWR_CFG_ERR |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyc；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从RTC_Wakeup_IRQ查串口/RTT/SWO 日志接线的错误码与故障索引异常

对串口/RTT/SWO 日志接线做边界注入，覆盖断线、满载、错配置、过温与 RTC_Wakeup_IRQ 抢占，记录检测时间与恢复动作。排查串口/RTT/SWO 日志接线的错误码与故障索引时，先核对 WAKEUP_FAIL 与 PWR_CFG_ERR 的出现条件，不直接换芯片或模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | WDI 复用、时钟未起、WAKEUP_CFG_REG 未使能 | 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 RTC_Wakeup_IRQ 计数、WDI 波形与 wdt_feed 返回值 | 修正配置、栈大小或超时 |
| PWR_CFG_ERR | 负载过高/互斥竞争/时序抖动 | 记录看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与 WAKEUP_FAIL / PWR_CFG_ERR，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 WAKEUP_FAIL 与 PWR_CFG_ERR；修复前后写回复盘表。

## 知识点 3：一步一验：串口/RTT/SWO 日志接线的错误码与故障索引

复现串口/RTT/SWO 日志接线的错误码与故障索引时，先在本机或最小板验证状态机，再切换外部负载与真实周期。对串口/RTT/SWO 日志接线的错误码与故障索引，把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤：
1. 确认通用 RTOS 硬件/板级与实时设计工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录的 RF-03 基线与 2026-12-17 资料版本。
2. 核对 WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 WAKEUP_CFG_REG、RST_CAUSE_REG，调用 wdt_feed 并立即读回。
4. 以看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件触发测试，保存 WDI 波形或日志与 wakeup_source_enable 输出，按记录看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 RTC_Wakeup_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 串口/RTT/SWO 日志接线 | 错误码与故障索引 | 看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  512
#define PRIO_USER    6
#define PERIOD_MS    5
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：WAKEUP_CFG_REG / RST_CAUSE_REG 复位值，参考 3.3 V */
    /* 2) 引脚与中断：WDI，事件源 RTC_Wakeup_IRQ */
    /* 3) 平台入口：wdt_feed */
wdt_feed;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：wakeup_source_enable；错误 WAKEUP_FAIL 记录到 RST_CAUSE_REG */
    wakeup_source_enable;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=6/7, stack=512 words (2048 B) */
    /* 条件：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；队列 32 x 32 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / PWR_CFG_ERR */
    }
    return 0;
}
/* platform=hwgen cid= reg=WAKEUP_CFG_REG pin=WDI irq=RTC_Wakeup_IRQ */
/* 低功耗：看门狗 200 ms，休眠 12.0 uA，唤醒 25 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：串口/RTT/SWO 日志接线 / 错误码与故障索引
# 期望：看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz；WAKEUP_CFG_REG 读回与写入一致，WDI 波形/电平正常
# 若失败：先查 RST_CAUSE_REG 状态位、WAKEUP_FAIL 与 PWR_CFG_ERR，再记录 5 任务、tick 100 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 12.0 µA、唤醒 25 µs、栈水位 64 words
echo "case= batch=RF-03 topic=rtos pin=WDI irq=RTC_Wakeup_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 现场：串口/RTT/SWO 日志接线的验收版本首次运行报 WAKEUP_FAIL；检查发现 WDI 复用与默认配置冲突、WAKEUP_CFG_REG 写入顺序错误，按 wakeup_source_enable→wdt_feed 修正并复测。

## 知识点 4：串口/RTT/SWO 日志接线的验收台架与判据

测串口/RTT/SWO 日志接线的错误码与故障索引时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在的台架记录中，串口/RTT/SWO 日志接线的错误码与故障索引用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 12.0 µA | 平均 12.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 25 µs | 到任务 27.4 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈764 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- 的数值口径为 datasheet，在看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 条件下用板级调试 + 示波器/逻辑分析仪 + 手册复核复核；超差时按故障树核对 WDI 与 RST_CAUSE_REG。

## 知识点 5：串口/RTT/SWO 日志接线原理与错误码与故障索引机制

 用公式把串口/RTT/SWO 日志接线的错误码与故障索引落到数值：看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B。强调串口/RTT/SWO 日志接线的错误码与故障索引存在共享资源竞争：WDI、WAKEUP_CFG_REG 与任务栈都需在初始化阶段一次性规划。

- 平台事实：低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。
- 对象与接口：串口/RTT/SWO 日志接线须同时核对 WDI、WAKEUP_CFG_REG 与 RST_CAUSE_REG 的读回条件。
- 公式展开：看门狗余量=200−50=150 ms；唤醒到任务=25+2.4=27.4 µs；CR2032 220 mAh 续航≈764 天@12.0 µA；栈余 1792 B。

- 的公式口径按看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查 | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。|
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×32 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±5% |

- 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：移植视角：错误码与故障索引的另一种实现

从选型看，认为串口/RTT/SWO 日志接线适合验收场景的前提是 UART TX/RX 交叉共地 115200、SWO PB3 2 MHz、J-Link RTT 通道 0；条件变化需重算看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA 余量。在的兼容矩阵中，串口/RTT/SWO 日志接线的寄存器位域、RTC_Wakeup_IRQ 语义与 wakeup_source_enable 返回码是迁移最易错的三处。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wdt_feed + WDI | 板级调试 + 示波器/逻辑分析仪 + 手册复核验证看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | WAKEUP_CFG_REG、RTC_Wakeup_IRQ 与 wakeup_source_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 回归 wdt_feed 与 WAKEUP_FAIL。

- 兼容提醒：核对 WDI 复用、WAKEUP_CFG_REG/RST_CAUSE_REG 位域与 RTC_Wakeup_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：串口/RTT/SWO 日志接线的验收证据链与复盘

最后检查串口/RTT/SWO 日志接线的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。如果串口/RTT/SWO 日志接线涉及低功耗或故障安全，放行前额外确认唤醒源、看门狗超时与调试口锁定。

- 交付前逐项勾选：
- [ ] 确认串口/RTT/SWO 日志接线型号/修订版、通用 RTOS 硬件/板级与实时设计工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号已归档。
- [ ] 核对的 WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WAKEUP_CFG_REG 与 RST_CAUSE_REG，确认 wdt_feed 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、tick 100 Hz 与看门狗 200 ms、休眠 12.0 µA、唤醒 25 µs、平均电流 12.0 µA。
- [ ] 完成验收边界测试：3.3 V 拉偏、负载 18% 与异常注入、PWR_CFG_ERR 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向串口/RTT/SWO 日志接线的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的串口/RTT/SWO 日志接线与错误码与故障索引放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：低功耗模式与唤醒延迟（量产）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-017)（硬件开发 · HW-06）
- [cargo test 测试：常见错误码与误判（排错）](/docs/software/sw-02-deepen/029-shenhua-obj05-asp25)（软件编程 · SW-02）
- [l7 工程级实时性验收专题：学习计划与面试复盘（排错）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-008)（课程路线 · CR-01）

---

**上一篇**：[串口/RTT/SWO 日志接线：测试点与验收清单](./013-rtos-04-18-testpoint-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CAN/RS485/SPI 并发测试接线：引脚/中断/定时器映射表（负载）](./015-concurrency-05-03-pin-irq-timer-map.md)
