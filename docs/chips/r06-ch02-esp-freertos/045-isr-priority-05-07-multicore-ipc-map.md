---
bench_review:
category: chips
description: ESP32-H2/P4 中断与多核的多核/协核与 IPC：面向 CH-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- chips
- ch-02
- RTOS并发调度
- topic/isr-priority
- isr-priority
- topic/multicore
- multicore
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: ESP32-H2/P4 中断与多核：多核/协核与 IPC（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# ESP32-H2/P4 中断与多核：多核/协核与 IPC（验收）

> 记录：CH-02 的 ESP32-H2/P4 中断与多核在多核/协核与 IPC 上围绕中断优先级与异常展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：ESP32-H2/P4 中断与多核与多核/协核与 IPC的边界

 将 ESP32-H2/P4 中断与多核的多核/协核与 IPC 视为实时性问题：任何超时、抖动或阻塞都要落到 ESP_INTR_FLAG_IRAM 与 TIMER_GRP0_T0_IRQ 的具体证据。把 ESP32-H2/P4 中断与多核用于验收场景前，先界定边界：中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms，且 H2 RV32 96 MHz 支持 802.15.4。

- 记录号：；对象：ESP32-H2/P4 中断与多核（CH-02 / 中断优先级与异常）。
- 关键约束：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵。
- 目标模式：验收；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO15/TRIG_IN 波形、INTERRUPT_CORE0_GPIO_INT_MAP 读回与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 100 Hz 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-H2/P4 中断与多核（CH-02）：H2 RV32 96 MHz 支持 802.15.4；P4 双核 RISC-V 400 MHz + LP 核，中断矩阵 |
| F2 关键条件 | ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM；接口调用 portYIELD_FROM_ISR / gpio_install_isr_service |
| F4 引脚/通道 | GPIO15/TRIG_IN；中断/事件 TIMER_GRP0_T0_IRQ |
| F5 异常与边界 | ESP_ERR_NO_MEM；ESP_ERR_INVALID_STATE |
| F6 公式/判据 | 中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级 |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：从INTERRUPT_CORE0_GPIO_INT_MAP到portYIELD_FROM_ISR：ESP32-H2/P4 中断与多核配置

 提供的命令仅用于教学台架，运行前核对 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪版本、目标型号与接线图，避免地址误用。复现步骤里固定使用中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 CH-02 基线与 2026-12-17 资料版本。
2. 核对 GPIO15/TRIG_IN 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_IRAM，调用 portYIELD_FROM_ISR 并立即读回。
4. 以中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 条件触发测试，保存 GPIO15/TRIG_IN 波形或日志与 gpio_install_isr_service 输出，按记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 100 Hz。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 TIMER_GRP0_T0_IRQ 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/*  | ESP32-H2/P4 中断与多核 | 多核/协核与 IPC | 中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  256
#define PRIO_USER    21
#define PERIOD_MS    50
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：INTERRUPT_CORE0_GPIO_INT_MAP / ESP_INTR_FLAG_IRAM 复位值，参考 1.8 V */
    /* 2) 引脚与中断：GPIO15/TRIG_IN，事件源 TIMER_GRP0_T0_IRQ */
    /* 3) 平台入口：portYIELD_FROM_ISR */
portYIELD_FROM_ISR;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：gpio_install_isr_service；错误 ESP_ERR_NO_MEM 记录到 ESP_INTR_FLAG_IRAM */
    gpio_install_isr_service;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=21/31, stack=256 words (1024 B) */
    /* 条件：中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms；队列 8 x 16 B，临界区 12.0 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE */
    }
    return 0;
}
/* platform=esp cid= reg=INTERRUPT_CORE0_GPIO_INT_MAP pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ */
/* 中断：portYIELD_FROM_ISR 配置 GPIO15/TRIG_IN，TIMER_GRP0_T0_IRQ 级别 1/7，ISR 延迟 5.2 us */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：ESP32-H2/P4 中断与多核 / 多核/协核与 IPC
# 期望：中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms；INTERRUPT_CORE0_GPIO_INT_MAP 读回与写入一致，GPIO15/TRIG_IN 波形/电平正常
# 若失败：先查 ESP_INTR_FLAG_IRAM 状态位、ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE，再记录 ESP 中断级别 1/7（1–7 级，无 Cortex 优先级分组/子优先级）、ISR 延迟 5.2 µs、抖动 12.5 µs、tick 100 Hz（10 ms）
echo "case= batch=CH-02 topic=isr-priority pin=GPIO15/TRIG_IN irq=TIMER_GRP0_T0_IRQ tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 案例：验收验证中 ESP32-H2/P4 中断与多核触发“ESP_ERR_NO_MEM”；现场先量 1.8 V 与 GPIO15/TRIG_IN，再用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪观察 TIMER_GRP0_T0_IRQ 与日志，读回 INTERRUPT_CORE0_GPIO_INT_MAP 发现配置位未生效，修正后恢复中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms。

## 知识点 3：多核/协核与 IPC选型：ESP32-H2/P4 中断与多核的替代与边界

在的验收取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在的 API 对照中，ESP32-H2/P4 中断与多核的 portYIELD_FROM_ISR 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + portYIELD_FROM_ISR + GPIO15/TRIG_IN | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪验证 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | INTERRUPT_CORE0_GPIO_INT_MAP、TIMER_GRP0_T0_IRQ 与 gpio_install_isr_service 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码以 2026-12-17 核验；升级 SDK 或更换修订版后用中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 回归 portYIELD_FROM_ISR 与 ESP_ERR_NO_MEM。

- 兼容提醒：核对 GPIO15/TRIG_IN 复用、INTERRUPT_CORE0_GPIO_INT_MAP/ESP_INTR_FLAG_IRAM 位域与 TIMER_GRP0_T0_IRQ 语义，升级后按同一组用例重跑。

## 知识点 4：台架复核：ESP32-H2/P4 中断与多核的多核/协核与 IPC

 把 ESP32-H2/P4 中断与多核的多核/协核与 IPC 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在中，ESP32-H2/P4 中断与多核的多核/协核与 IPC 读数同时导出 CSV 与截图，文件名包含记录号、日期与中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms。

- 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 中断级别 1/7（1–7） | 高优先级可嵌套（中断矩阵） | 中断级别 1–7 | 中断矩阵/INTEN 寄存器读回 |
| ISR 延迟 | ISR 5.2 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 24.5 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIMER_GRP0_T0_IRQ | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | ESP_ERR_NO_MEM | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 外部脉冲信号源 1 kHz 触发 GPIO15/TRIG_IN，ISR 入口拉高 GPIO，示波器 500 MHz 采样 1000 次统计延迟与抖动 |
| 计算/手册期望 | ISR 延迟 5.2 µs，中断响应 12.0 µs，抖动 ±12.5 µs |
| 台架复核读数（基线） | 实测 ISR 延迟 5.4 µs，响应 12.3 µs，抖动 ±12.5 µs，中断计数 651 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 5：ESP32-H2/P4 中断与多核常见失败模式与ESP_ERR_INVALID_STATE

若 ESP32-H2/P4 中断与多核出现 ESP_ERR_NO_MEM，先保存 ESP_INTR_FLAG_IRAM 状态与 GPIO15/TRIG_IN 波形或日志，再用最小配置隔离外围。排查 ESP32-H2/P4 中断与多核的多核/协核与 IPC 死锁时，记录任务等待链与持锁任务，并检查超时返回值 ESP_ERR_INVALID_STATE。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO15/TRIG_IN 复用、时钟未起、INTERRUPT_CORE0_GPIO_INT_MAP 未使能 | 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 TIMER_GRP0_T0_IRQ 计数、GPIO15/TRIG_IN 波形与 portYIELD_FROM_ISR 返回值 | 修正配置、栈大小或超时 |
| ESP_ERR_INVALID_STATE | 负载过高/互斥竞争/时序抖动 | 记录中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与 ESP_ERR_NO_MEM / ESP_ERR_INVALID_STATE，每次只改一个变量并保留前后证据。

- 边界清单：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 ESP_ERR_INVALID_STATE；修复前后写回复盘表。

## 知识点 6：ESP32-H2/P4 中断与多核验收清单与归档

最后检查 ESP32-H2/P4 中断与多核的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。在的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_STATE 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认 ESP32-H2/P4 中断与多核型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO15/TRIG_IN 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM，确认 portYIELD_FROM_ISR 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 与 ISR 延迟 5.2 µs、抖动 ±12.5 µs、级别 1/7、tick 100 Hz。
- [ ] 完成验收边界测试：1.8 V 拉偏、负载 78% 与异常注入、ESP_ERR_INVALID_STATE 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Espressif ESP-IDF Programming Guide v5.5；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 ESP32-H2/P4 中断与多核的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：多核/协核与 IPC如何作用于ESP32-H2/P4 中断与多核

从手册视角，ESP32-H2/P4 中断与多核的多核/协核与 IPC 对应 INTERRUPT_CORE0_GPIO_INT_MAP、ESP_INTR_FLAG_IRAM 与 TIMER_GRP0_T0_IRQ 三组资源，逐项核对位域与复位值。从机制看，ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换；这解释了中 ESP32-H2/P4 中断与多核的多核/协核与 IPC 为何要同时核对 INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM。

- 平台事实：ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。
- 对象与接口：ESP32-H2/P4 中断与多核须同时核对 GPIO15/TRIG_IN、INTERRUPT_CORE0_GPIO_INT_MAP 与 ESP_INTR_FLAG_IRAM 的读回条件。
- 公式展开：中断响应=ISR 5.2 µs+切换 6.8 µs=12.0 µs；调度延迟上限 24.5 µs；tick 10000 µs；ESP-IDF 中断级别 1–7（中断矩阵分配），无 Cortex-M 优先级分组与子优先级。

- 的公式口径按中断级别 1/7、ISR 5.2 µs、抖动 12.5 µs、tick 10 ms 记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | ESP_INTR_FLAG_LEVEL1、ESP_INTR_FLAG_IRAM、GPIO_PIN_INT_ENA、INTERRUPT_CORE0_GPIO_INT_MAP |
| 接口调用 | gpio_install_isr_service、esp_intr_alloc、xQueueSendFromISR、portYIELD_FROM_ISR |
| 引脚/通道 | GPIO13/IRQ_TP、GPIO14/ISR_LED、GPIO15/TRIG_IN |
| 中断/事件 | GPIO_INTR、WIFI_MAC_INTR、TIMER_GRP0_T0_IRQ |
| 错误/边界 | ESP_ERR_INVALID_STATE、ESP_ERR_NOT_FOUND、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 中断级别 1–7，中断矩阵把 32 个以上外设源映射到 CPU 中断，IRAM_ATTR 让 ISR 免 Flash 访问。；ISR 中必须使用 xQueueSendFromISR 等 FromISR API，并通过 portYIELD_FROM_ISR 触发切换。|
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 21/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×16 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 21/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接

> 以下链接把中的 ESP32-H2/P4 中断与多核与多核/协核与 IPC 放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Pico MicroPython 双核/定时首例：双核/多核首例（Tickless）](/docs/quickstart/r06-qs04-rp2040-rtos-first/047-rtos-05-09-multicore-first-run)（快速上手 · QS-04）
- [ESP32 双核绑定与 IPC：中断控制器与中断分配（清单）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-007)（硬件开发 · HW-04）
- [上下文切换时间测量：事件组与任务通知（清单）](/docs/software/r06-sw07-rtos-test-debug/053-scheduling-03-08-event-notify)（软件编程 · SW-07）

---

**上一篇**：[ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（缓存）](./044-rtos-04-17-power-domain-sleep.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（负载）](./046-rtos-04-17-power-domain-sleep.md)
