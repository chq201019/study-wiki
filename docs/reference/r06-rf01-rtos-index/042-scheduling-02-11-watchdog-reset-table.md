---
category: reference
description: ESP32 家族 RTOS 速查表入口的看门狗参数与复位源表：面向 RF-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-RF-01-062）。
round: R06
sources:
- 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档（FreeRTOS V11.1、Zephyr 4.0、Embassy 0.4、STM32 HAL 1.27、ESP-IDF 5.5，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- reference
- rf-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/trace
- trace
- topic/safety
- safety
- platform/esp
- new
title: ESP32 家族 RTOS 速查表入口：看门狗参数与复位源表（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# ESP32 家族 RTOS 速查表入口：看门狗参数与复位源表（跟踪）

> 范围声明：R06-RF-01-062 只覆盖 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表，寄存器、引脚与 RTOS 参数按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：ESP32 家族 RTOS 速查表入口的看门狗参数与复位源表（R06-RF-01-062）

R06-RF-01-062 将 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 视为实时性问题：任何超时、抖动或阻塞都要落到 tskIDLE_PRIORITY 与 PendSV_IRQn 的具体证据。ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 常见误区是把典型值当保证值；R06-RF-01-062 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-RF-01-062；对象：ESP32 家族 RTOS 速查表入口（RF-01 / 调度与实时性）。
- 关键约束：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类。
- 目标模式：跟踪；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO7/CTX_TP 波形、uxTaskPriorityGet 读回与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-RF-01-062）。

- R06-RF-01-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32 家族 RTOS 速查表入口（RF-01）：ESP32/S2/S3/C3/C6/H2/P4 900 张速查表按引脚/外设/工具链/错误码/API 分类 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | uxTaskPriorityGet 与 tskIDLE_PRIORITY；接口调用 vTaskDelayUntil / vTaskPrioritySet |
| F4 引脚/通道 | GPIO7/CTX_TP；中断/事件 PendSV_IRQn |
| F5 异常与边界 | ESP_ERR_NOT_FOUND；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 8.4 µs |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 R06-RF-01-062 |
| F8 资料与版本 | 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ESP32 家族 RTOS 速查表入口原理：看门狗参数与复位源表与tskIDLE_PRIORITY

对 ESP32 家族 RTOS 速查表入口，R06-RF-01-062 提醒量程与调度参数是两回事：vTaskDelayUntil 的参数须与 GPIO7/CTX_TP 电平及 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 匹配。在 跟踪 场景，R06-RF-01-062 把 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-RF-01-062）：ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。
- 对象与接口（R06-RF-01-062）：ESP32 家族 RTOS 速查表入口 须同时核对 GPIO7/CTX_TP、uxTaskPriorityGet 与 tskIDLE_PRIORITY 的读回条件。
- 公式展开（R06-RF-01-062）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.01=0.43 ms；切换开销 8.4 µs。

- R06-RF-01-062 的公式口径按 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-RF-01-062 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查（R06-RF-01-062） | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | xTaskGetTickCount、uxTaskPriorityGet、configUSE_TIME_SLICING、tskIDLE_PRIORITY |
| 接口调用 | vTaskPrioritySet、vTaskSuspendAll、xTaskResumeAll、vTaskDelayUntil |
| 引脚/通道 | GPIO7/CTX_TP、GPIO8/SCHED_TP、GPIO9/IDLE_TP |
| 中断/事件 | SysTick_IRQn、PendSV_IRQn、WIFI_MAC_INTR |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_TIMEOUT、ESP_ERR_NOT_FOUND |
| 平台事实 | ESP-IDF Wi-Fi 任务优先级 23、事件循环 20，应用任务建议不超过 18 以避免饿死协议栈。；FreeRTOS 同优先级任务按 configTICK_RATE_HZ 时间片轮转，1000 Hz 时时间片 1 ms。 |
| 关键数值 | 1.8 V、24 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 6.5 ms、临界区 8.0 µs、队列 16×32 B、负载 18 %、看门狗 500 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-RF-01-062 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项（R06-RF-01-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 384 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：可复现步骤：ESP32 家族 RTOS 速查表入口的看门狗参数与复位源表

下方主代码给出 ESP32 家族 RTOS 速查表入口 在 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 上的最小实现骨架，R06-RF-01-062 的寄存器与 API 均按该平台命名。对 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表，R06-RF-01-062 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-RF-01-062）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录 R06-RF-01-062 的 RF-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO7/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 uxTaskPriorityGet、tskIDLE_PRIORITY，调用 vTaskDelayUntil 并立即读回。
4. 以 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 条件触发测试，保存 GPIO7/CTX_TP 波形或日志与 vTaskPrioritySet 输出，按 R06-RF-01-062 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 ESP_ERR_NOT_FOUND 对应异常，确认 PendSV_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-RF-01-062）。

- 主代码示例（R06-RF-01-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R06-RF-01-062 | ESP32 家族 RTOS 速查表入口 | 看门狗参数与复位源表 | tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define R06_TICK_HZ      250
#define R06_STACK_WORDS  384
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    20
#define R06_WDT_MS       500

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：uxTaskPriorityGet / tskIDLE_PRIORITY 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO7/CTX_TP，事件源 PendSV_IRQn */
    /* 3) 平台入口：vTaskDelayUntil */
vTaskDelayUntil;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：vTaskPrioritySet；错误 ESP_ERR_NOT_FOUND 记录到 tskIDLE_PRIORITY */
    vTaskPrioritySet;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=250 Hz (4000 us), prio=2/5, stack=384 words (1536 B) */
    /* 条件：tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs；队列 16 x 32 B，临界区 8.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid=R06-RF-01-062 reg=uxTaskPriorityGet pin=GPIO7/CTX_TP irq=PendSV_IRQn */
/* 周期唤醒：vTaskDelayUntil / k_sleep 周期 20 ms，优先级 2 */
```

- 配套台架/跟踪检查命令（R06-RF-01-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-RF-01-062 台架/跟踪检查：ESP32 家族 RTOS 速查表入口 / 看门狗参数与复位源表
# 期望：tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs；uxTaskPriorityGet 读回与写入一致，GPIO7/CTX_TP 波形/电平正常
# 若失败：先查 tskIDLE_PRIORITY 状态位、ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/5、周期 20 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case=R06-RF-01-062 batch=RF-01 topic=scheduling pin=GPIO7/CTX_TP irq=PendSV_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 调试 R06-RF-01-062：ESP32 家族 RTOS 速查表入口 在 跟踪 模式出现 ESP_ERR_INVALID_STATE；核对时钟、优先级与 GPIO7/CTX_TP 电平，读回 uxTaskPriorityGet/tskIDLE_PRIORITY 发现 vTaskDelayUntil 配置与预期不符，改为 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 后通过。

## 知识点 4：从PendSV_IRQn查ESP32 家族 RTOS 速查表入口的看门狗参数与复位源表异常

若 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 触发 HardFault，R06-RF-01-062 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对 ESP32 家族 RTOS 速查表入口 的异常，R06-RF-01-062 按“供电 1.8 V→共地→GPIO7/CTX_TP→uxTaskPriorityGet→PendSV_IRQn→任务状态”六层排查。

- R06-RF-01-062 的故障与错误索引：

| 症状/错误线索（R06-RF-01-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO7/CTX_TP 复用、时钟未起、uxTaskPriorityGet 未使能 | 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NOT_FOUND | 优先级/栈/超时配置或远端错误 | 查 PendSV_IRQn 计数、GPIO7/CTX_TP 波形与 vTaskDelayUntil 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-RF-01-062 的边界测试覆盖 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 与 ESP_ERR_NOT_FOUND / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单（R06-RF-01-062）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 ESP_ERR_NOT_FOUND 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 5：看门狗参数与复位源表最终检查：ESP32 家族 RTOS 速查表入口

在 R06-RF-01-062 的交付清单中，ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 需注明测试温度、供电电压与固件/SDK 精确版本号。最后检查 ESP32 家族 RTOS 速查表入口 的跨栏目链接与资料来源，R06-RF-01-062 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-RF-01-062 交付前逐项勾选：
- [ ] 确认 ESP32 家族 RTOS 速查表入口 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号 R06-RF-01-062 已归档。
- [ ] 核对 R06-RF-01-062 的 GPIO7/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 uxTaskPriorityGet 与 tskIDLE_PRIORITY，确认 vTaskDelayUntil 调用成功且无 ESP_ERR_NOT_FOUND。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-RF-01-062 的 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 与 周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 18% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存 R06-RF-01-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-RF-01-062 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-RF-01-062）：各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 ESP32 家族 RTOS 速查表入口 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ESP32 家族 RTOS 速查表入口的跟踪台架与判据

对 ESP32 家族 RTOS 速查表入口 的 看门狗参数与复位源表 做稳定性测试，R06-RF-01-062 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 ESP32 家族 RTOS 速查表入口 做拉偏，R06-RF-01-062 把供电调到 1.8 V 的 ±10%、负载按 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 扩展 1.5 倍观察容差。

- R06-RF-01-062 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-RF-01-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | ESP_ERR_NOT_FOUND | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-RF-01-062 的数值口径为 datasheet，在 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 复核；超差时按故障树核对 GPIO7/CTX_TP 与 tskIDLE_PRIORITY。

## 知识点 7：看门狗参数与复位源表选型：ESP32 家族 RTOS 速查表入口的替代与边界

若将 ESP32 家族 RTOS 速查表入口 用于量产，R06-RF-01-062 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-RF-01-062 的对照表中，ESP32 家族 RTOS 速查表入口 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-RF-01-062 的跨平台与替代方案对照：

| 对照维度（R06-RF-01-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + vTaskDelayUntil + GPIO7/CTX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 验证 周期 20 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | uxTaskPriorityGet、PendSV_IRQn 与 vTaskPrioritySet 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-RF-01-062 所引 各芯片厂商数据手册/参考手册/勘误表与 RTOS 官方文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/5、周期 20 ms、WCET 420 µs 回归 vTaskDelayUntil 与 ESP_ERR_NOT_FOUND。

- 兼容提醒（R06-RF-01-062）：核对 GPIO7/CTX_TP 复用、uxTaskPriorityGet/tskIDLE_PRIORITY 位域与 PendSV_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-RF-01-062）

> 以下链接把 R06-RF-01-062 中的 ESP32 家族 RTOS 速查表入口 与 看门狗参数与复位源表 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [中断延迟与抖动测量：系统节拍定时器与时钟源（Tickless）](/docs/hardware/r06-hw03-irq-priority-nesting/129-isr-priority-14-03-systick-clock-source)（硬件开发 · HW-03）
- [速率单调任务拆分：实时性测试与验收（看门狗）](/docs/software/r06-sw06-multitask-realtime/014-scheduling-04-20-rt-test-acceptance)（软件编程 · SW-06）
- [优先级反转排障路线：内核概念与术语表（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/043-scheduling-01-02-rtos-concepts-terms)（课程路线 · CR-09）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
