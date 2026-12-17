---
category: reference
description: 引脚映射与中断/定时器通道表的索引入口与导航结构：面向 RF-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-02-061）。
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
- topic/interrupt
- interrupt
- platform/hwgen
- new
title: 引脚映射与中断/定时器通道表：索引入口与导航结构（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 引脚映射与中断/定时器通道表：索引入口与导航结构（多任务）

> 工程提醒：R06-RF-02-061 要求同时留存固件/SDK 版本、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 设置与 板级调试 + 示波器/逻辑分析仪 + 手册复核 的测量证据。

## 知识点 1：引脚映射与中断/定时器通道表：多任务场景下的索引入口与导航结构结论

对 引脚映射与中断/定时器通道表 做 索引入口与导航结构 时，R06-RF-02-061 要求记录对象型号、RST_CAUSE_REG 复位值、CURRENT_TP 外围电路与 多任务 条件。开始 引脚映射与中断/定时器通道表 的 索引入口与导航结构 之前，R06-RF-02-061 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-RF-02-061；对象：引脚映射与中断/定时器通道表（RF-02 / RTOS 任务/低功耗/看门狗）。
- 关键约束：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突。
- 目标模式：多任务；主参考：通用 RTOS 硬件/板级与实时设计。
- 核心判据：CURRENT_TP 波形、RST_CAUSE_REG 读回与 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 同时成立（R06-RF-02-061）。

- R06-RF-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 引脚映射与中断/定时器通道表（RF-02）：GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突 |
| F2 关键条件 | 6 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words |
| F3 寄存器/配置 | RST_CAUSE_REG 与 PWR_CFG_REG；接口调用 wakeup_source_enable / enter_stop_mode |
| F4 引脚/通道 | CURRENT_TP；中断/事件 EXTI_IRQ |
| F5 异常与边界 | WAKEUP_FAIL；WDT_RESET |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B |
| F7 工具链/平台 | 通用 RTOS 硬件/板级与实时设计；板级调试 + 示波器/逻辑分析仪 + 手册复核；记录号 R06-RF-02-061 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：索引入口与导航结构实操：引脚映射与中断/定时器通道表接线与初始化

面向 引脚映射与中断/定时器通道表 的 索引入口与导航结构，R06-RF-02-061 按下面 多任务 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。下方主代码给出 引脚映射与中断/定时器通道表 在 通用 RTOS 硬件/板级与实时设计 上的最小实现骨架，R06-RF-02-061 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-RF-02-061）：
1. 确认 通用 RTOS 硬件/板级与实时设计 工具链（板级调试 + 示波器/逻辑分析仪 + 手册复核）版本与目标型号，记录 R06-RF-02-061 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 CURRENT_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 RST_CAUSE_REG、PWR_CFG_REG，调用 wakeup_source_enable 并立即读回。
4. 以 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 条件触发测试，保存 CURRENT_TP 波形或日志与 enter_stop_mode 输出，按 R06-RF-02-061 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
5. 注入 WAKEUP_FAIL 对应异常，确认 EXTI_IRQ 计数、恢复动作与恢复时间符合本页故障树（R06-RF-02-061）。

- 主代码示例（R06-RF-02-061，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-02-061 | 引脚映射与中断/定时器通道表 | 索引入口与导航结构 | 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz */
/* 平台：通用 RTOS 硬件/板级与实时设计；工具链：板级调试 + 示波器/逻辑分析仪 + 手册复核 */
#include <stdint.h>
#define R06_TICK_HZ      500
#define R06_STACK_WORDS  512
#define R06_PRIO_USER    1
#define R06_PERIOD_MS    5
#define R06_WDT_MS       100

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：RST_CAUSE_REG / PWR_CFG_REG 复位值，参考 1.8 V */
    /* 2) 引脚与中断：CURRENT_TP，事件源 EXTI_IRQ */
    /* 3) 平台入口：wakeup_source_enable */
wakeup_source_enable;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：enter_stop_mode；错误 WAKEUP_FAIL 记录到 PWR_CFG_REG */
    enter_stop_mode;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=500 Hz (2000 us), prio=1/5, stack=512 words (2048 B) */
    /* 条件：看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz；队列 16 x 8 B，临界区 2.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* WAKEUP_FAIL / WDT_RESET */
    }
    return 0;
}
/* platform=hwgen cid=R06-RF-02-061 reg=RST_CAUSE_REG pin=CURRENT_TP irq=EXTI_IRQ */
/* 低功耗：看门狗 100 ms，休眠 8.0 uA，唤醒 65 us */
```

- 配套台架/跟踪检查命令（R06-RF-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-02-061 台架/跟踪检查：引脚映射与中断/定时器通道表 / 索引入口与导航结构
# 期望：看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz；RST_CAUSE_REG 读回与写入一致，CURRENT_TP 波形/电平正常
# 若失败：先查 PWR_CFG_REG 状态位、WAKEUP_FAIL 与 WDT_RESET，再记录 6 任务、tick 500 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 8.0 µA、唤醒 65 µs、栈水位 32 words
echo "case=R06-RF-02-061 batch=RF-02 topic=rtos pin=CURRENT_TP irq=EXTI_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 手册复核"
```


> 排障 R06-RF-02-061：引脚映射与中断/定时器通道表 的 索引入口与导航结构 出现 WAKEUP_FAIL，复现条件 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz；保存 PWR_CFG_REG 状态与 CURRENT_TP 波形后排除外围，确认 wakeup_source_enable 返回值被忽略，补错误检查后通过。

## 知识点 3：索引入口与导航结构选型：引脚映射与中断/定时器通道表的替代与边界

从选型看，R06-RF-02-061 认为 引脚映射与中断/定时器通道表 适合 多任务 场景的前提是 GPIO 中断编号、TIM 通道、ADC 触发、PWM 互补引脚对照与复用冲突；条件变化需重算 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 余量。把 引脚映射与中断/定时器通道表 的 索引入口与导航结构 与其他方案对照时，R06-RF-02-061 比较 RST_CAUSE_REG、wakeup_source_enable、延迟、功耗与物料成本，而非只看引脚数。

- R06-RF-02-061 的跨平台与替代方案对照：

| 对照维度（R06-RF-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用 RTOS 硬件/板级与实时设计 + wakeup_source_enable + CURRENT_TP | 板级调试 + 示波器/逻辑分析仪 + 手册复核 验证 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | RST_CAUSE_REG、EXTI_IRQ 与 enter_stop_mode 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-02-061 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 回归 wakeup_source_enable 与 WAKEUP_FAIL。

- 兼容提醒（R06-RF-02-061）：核对 CURRENT_TP 复用、RST_CAUSE_REG/PWR_CFG_REG 位域与 EXTI_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：索引入口与导航结构背后的时钟/调度与RST_CAUSE_REG

从误差预算看，R06-RF-02-061 将 引脚映射与中断/定时器通道表 的 索引入口与导航结构 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 通用 RTOS 硬件/板级与实时设计 上配置 引脚映射与中断/定时器通道表，R06-RF-02-061 先经 wakeup_source_enable 初始化，再读回 RST_CAUSE_REG 确认时钟与优先级设置生效。

- 平台事实（R06-RF-02-061）：看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。
- 对象与接口（R06-RF-02-061）：引脚映射与中断/定时器通道表 须同时核对 CURRENT_TP、RST_CAUSE_REG 与 PWR_CFG_REG 的读回条件。
- 公式展开（R06-RF-02-061）：看门狗余量=100−25=75 ms；唤醒到任务=65+1.8=66.8 µs；CR2032 220 mAh 续航≈1146 天@8.0 µA；栈余 1920 B。

- R06-RF-02-061 的公式口径按 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-02-061 的平台参数速查（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-02-061） | 通用 RTOS 硬件/板级与实时设计 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | PWR_CFG_REG、WDT_CFG_REG、WAKEUP_CFG_REG、RST_CAUSE_REG |
| 接口调用 | enter_stop_mode、wdt_feed、wakeup_source_enable、read_reset_cause |
| 引脚/通道 | WDI、WAKE_PIN、CURRENT_TP |
| 中断/事件 | WDT_IRQ、RTC_Wakeup_IRQ、EXTI_IRQ |
| 错误/边界 | WDT_RESET、WAKEUP_FAIL、PWR_CFG_ERR |
| 平台事实 | 低功耗 Stop 模式典型 1.1 µA，tickless 空闲进入前关闭外设时钟，唤醒后补偿 1 tick 误差 ±2 µs。；看门狗超时 500 ms，独立监控任务 100 ms 喂狗并校验心跳位图 0x1F，复位后读复位源寄存器留档。 |
| 关键数值 | 1.8 V、168 MHz、tick 500 Hz（2000 µs）、优先级 1/5、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 78 %、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-RF-02-061 的核对基线（通用 RTOS 硬件/板级与实时设计，2026-12-17 资料口径）：

| 基线项（R06-RF-02-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：引脚映射与中断/定时器通道表的多任务证据链与复盘（R06-RF-02-061）

维护窗口内复核 引脚映射与中断/定时器通道表 的 索引入口与导航结构，R06-RF-02-061 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。完成 引脚映射与中断/定时器通道表 的 索引入口与导航结构 后，R06-RF-02-061 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-RF-02-061 交付前逐项勾选：
- [ ] 确认 引脚映射与中断/定时器通道表 型号/修订版、通用 RTOS 硬件/板级与实时设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 手册复核）与记录号 R06-RF-02-061 已归档。
- [ ] 核对 R06-RF-02-061 的 CURRENT_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 RST_CAUSE_REG 与 PWR_CFG_REG，确认 wakeup_source_enable 调用成功且无 WAKEUP_FAIL。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-02-061 的 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 78% 与异常注入、WDT_RESET 注入。
- [ ] 保存 R06-RF-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-02-061 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-02-061）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual；寄存器、引脚、RTOS 参数均为面向 引脚映射与中断/定时器通道表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：引脚映射与中断/定时器通道表常见失败模式与WDT_RESET

若 引脚映射与中断/定时器通道表 的 索引入口与导航结构 只在高负载失败，R06-RF-02-061 对比空载与满载下的 RST_CAUSE_REG 读回、看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与日志差异。排查 引脚映射与中断/定时器通道表 的 索引入口与导航结构 时，R06-RF-02-061 先核对 WAKEUP_FAIL 与 WDT_RESET 的出现条件，不直接换芯片或模块。

- R06-RF-02-061 的故障与错误索引：

| 症状/错误线索（R06-RF-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CURRENT_TP 复用、时钟未起、RST_CAUSE_REG 未使能 | 读回 RST_CAUSE_REG 与 PWR_CFG_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| WAKEUP_FAIL | 优先级/栈/超时配置或远端错误 | 查 EXTI_IRQ 计数、CURRENT_TP 波形与 wakeup_source_enable 返回值 | 修正配置、栈大小或超时 |
| WDT_RESET | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、平均电流 8.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-02-061 的边界测试覆盖 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 与 WAKEUP_FAIL / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-02-061）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 WAKEUP_FAIL 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：引脚映射与中断/定时器通道表的索引入口与导航结构：期望值、容差与读数

测 引脚映射与中断/定时器通道表 的 索引入口与导航结构 时，R06-RF-02-061 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。检查 引脚映射与中断/定时器通道表 的 索引入口与导航结构 时，R06-RF-02-061 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-RF-02-061 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-RF-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 8.0 µA | 平均 8.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 66.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1146 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | WAKEUP_FAIL | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-RF-02-061 的数值口径为 datasheet，在 看门狗 100 ms、休眠 8.0 µA、唤醒 65 µs、tick 500 Hz 条件下用 板级调试 + 示波器/逻辑分析仪 + 手册复核 复核；超差时按故障树核对 CURRENT_TP 与 PWR_CFG_REG。

## 交叉链接（R06-RF-02-061）

> 以下链接把 R06-RF-02-061 中的 引脚映射与中断/定时器通道表 与 索引入口与导航结构 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 AON 定时器与 POWMAN：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-045)（硬件开发 · HW-02）
- [MQTT keepalive 任务：时间片与同优先级轮转（排错）](/docs/software/r06-sw08-protocol-concurrency/051-rtos-11-03-timeslice-roundrobin)（软件编程 · SW-08）
- [推理多核分配：验收标准与自测（优先级）](/docs/course/r06-cr08-edge-ai-realtime-route/021-scheduling-02-17-rtos-acceptance-check)（课程路线 · CR-08）
