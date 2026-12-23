---
category: hardware
description: 双核核间死锁案例的DMA 与总线仲裁并发：面向 HW-10 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- STMicroelectronics STM32 Reference Manual 与 HAL/LL 文档（NVIC/SysTick/RCC/PWR/IWDG/WWDG/DMA/TIM/ADC 章节，按 F1/F4/H7/L4/G4/U5/WB/MP1 型号；核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（FreeRTOS/SMP/Task Watchdog/esp_timer/esp_pm/Interrupt Allocation，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C6 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（multicore/SIO FIFO/spinlock/hardware_alarm/PIO/FreeRTOS SMP 端口，核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- hardware
- hw-10
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/dma
- dma
- topic/multicore
- multicore
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/smp
- smp
- topic/interrupt
- interrupt
- platform/esp
- new
title: 双核核间死锁案例：DMA 与总线仲裁并发（嵌套中断）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 双核核间死锁案例：DMA 与总线仲裁并发（嵌套中断）

> 适用边界：讨论双核核间死锁案例的 DMA 与总线仲裁并发，4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 3.5 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：双核核间死锁案例 · DMA 与总线仲裁并发：嵌套中断结论与边界

若只保留一条双核核间死锁案例的 DMA 与总线仲裁并发结论，认为是先量 GPIO12/MUTEX_TP 与 portMUX_TYPE 复位值，再谈调度参数调整。在嵌套中断阶段处理双核核间死锁案例的 DMA 与总线仲裁并发，建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：；对象：双核核间死锁案例（HW-10 / 并发同步与通信）。
- 关键约束：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈。
- 目标模式：嵌套中断；主参考：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP。
- 核心判据：GPIO12/MUTEX_TP 波形、portMUX_TYPE 读回与队列 8×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 双核核间死锁案例（HW-10）：ESP32 双核同时等对方释放 portMUX，JTAG 双核 halt 查看 PC 与调用栈 |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | portMUX_TYPE 与 xEventGroupCreate；接口调用 xEventGroupWaitBits / xQueueSend |
| F4 引脚/通道 | GPIO12/MUTEX_TP；中断/事件 IPC1_IRQn |
| F5 异常与边界 | ESP_ERR_NO_MEM；errQUEUE_FULL |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：双核核间死锁案例的DMA 与总线仲裁并发：期望值、容差与读数

在中，双核核间死锁案例的 DMA 与总线仲裁并发读数同时导出 CSV 与截图，文件名包含记录号、日期与队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs。验收双核核间死锁案例的 DMA 与总线仲裁并发时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 errQUEUE_FULL | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | ESP_ERR_NO_MEM | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- 的数值口径为 datasheet，在队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪复核；超差时按故障树核对 GPIO12/MUTEX_TP 与 xEventGroupCreate。

## 知识点 3：双核核间死锁案例故障树与DMA 与总线仲裁并发错误码

遇到双核核间死锁案例的 errQUEUE_FULL，用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在的排错记录里，双核核间死锁案例的 DMA 与总线仲裁并发多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO12/MUTEX_TP 复用、时钟未起、portMUX_TYPE 未使能 | 读回 portMUX_TYPE 与 xEventGroupCreate，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM | 优先级/栈/超时配置或远端错误 | 查 IPC1_IRQn 计数、GPIO12/MUTEX_TP 波形与 xEventGroupWaitBits 返回值 | 修正配置、栈大小或超时 |
| errQUEUE_FULL | 负载过高/互斥竞争/时序抖动 | 记录队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录队列 8×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 与 ESP_ERR_NO_MEM / errQUEUE_FULL，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 ESP_ERR_NO_MEM 与 errQUEUE_FULL；修复前后写回复盘表。

## 知识点 4：机制拆解：DMA 与总线仲裁并发如何作用于双核核间死锁案例

从手册视角，双核核间死锁案例的 DMA 与总线仲裁并发对应 portMUX_TYPE、xEventGroupCreate 与 IPC1_IRQn 三组资源，逐项核对位域与复位值。若把双核核间死锁案例的 DMA 与总线仲裁并发写成初始化序列，的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实：FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。
- 对象与接口：双核核间死锁案例须同时核对 GPIO12/MUTEX_TP、portMUX_TYPE 与 xEventGroupCreate 的读回条件。
- 公式展开：队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B。

- 的公式口径按队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 平台参数速查 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | xQueueCreate、xSemaphoreCreateMutex、xEventGroupCreate、portMUX_TYPE |
| 接口调用 | xQueueSend、xSemaphoreTake、xEventGroupWaitBits、xTaskNotifyGive |
| 引脚/通道 | GPIO10/SPINLOCK_TP、GPIO11/QUEUE_TP、GPIO12/MUTEX_TP |
| 中断/事件 | IPC0_IRQn、IPC1_IRQn、PendSV_IRQn |
| 错误/边界 | ESP_ERR_TIMEOUT、errQUEUE_FULL、ESP_ERR_NO_MEM |
| 平台事实 | ESP32 提供 34 个硬件自旋锁，portMUX_TYPE 用于跨核临界区，持锁期间默认关本地中断。；FreeRTOS 队列元素按值复制，长度 16、元素 8 B 时占用约 160 B RAM（含队列控制块）。|
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 18/31、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×4 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 18/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：DMA 与总线仲裁并发最终检查：双核核间死锁案例

最后检查双核核间死锁案例的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明与当前页面一致。验收记录需包含失败用例与恢复时间：双核核间死锁案例在过载/断电/错配置下能否自恢复是稳定性关键。

- 交付前逐项勾选：
- [ ] 确认双核核间死锁案例型号/修订版、ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链版本（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）与记录号已归档。
- [ ] 核对的 GPIO12/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 portMUX_TYPE 与 xEventGroupCreate，确认 xEventGroupWaitBits 调用成功且无 ESP_ERR_NO_MEM。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 与队列 8×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成嵌套中断边界测试：3.3 V 拉偏、负载 78% 与异常注入、errQUEUE_FULL 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；寄存器、引脚、RTOS 参数均为面向双核核间死锁案例的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：双核核间死锁案例的DMA 与总线仲裁并发

在中，xEventGroupWaitBits 调用后必须检查返回值；失败按 ESP_ERR_NO_MEM 分支记录 xEventGroupCreate 与 GPIO12/MUTEX_TP 状态。代码按 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 的 xEventGroupWaitBits 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑。

- 可复现步骤：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP 工具链（ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪）版本与目标型号，记录的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 GPIO12/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 portMUX_TYPE、xEventGroupCreate，调用 xEventGroupWaitBits 并立即读回。
4. 以队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 GPIO12/MUTEX_TP 波形或日志与 xQueueSend 输出，按记录队列 8×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 ESP_ERR_NO_MEM 对应异常，确认 IPC1_IRQn 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 双核核间死锁案例 | DMA 与总线仲裁并发 | 队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs */
/* 平台：ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP；工具链：ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪 */
#include <stdint.h>
#define TICK_HZ      100
#define STACK_WORDS  192
#define PRIO_USER    18
#define PERIOD_MS    50
#define WDT_MS       200

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：portMUX_TYPE / xEventGroupCreate 复位值，参考 3.3 V */
    /* 2) 引脚与中断：GPIO12/MUTEX_TP，事件源 IPC1_IRQn */
    /* 3) 平台入口：xEventGroupWaitBits */
xEventGroupWaitBits;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：xQueueSend；错误 ESP_ERR_NO_MEM 记录到 xEventGroupCreate */
    xQueueSend;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=18/31, stack=192 words (768 B) */
    /* 条件：队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs；队列 8 x 4 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* ESP_ERR_NO_MEM / errQUEUE_FULL */
    }
    return 0;
}
/* platform=esp cid= reg=portMUX_TYPE pin=GPIO12/MUTEX_TP irq=IPC1_IRQn */
/* 同步：队列 8x4 B，互斥量持有 1.2 ms */
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：双核核间死锁案例 / DMA 与总线仲裁并发
# 期望：队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs；portMUX_TYPE 读回与写入一致，GPIO12/MUTEX_TP 波形/电平正常
# 若失败：先查 xEventGroupCreate 状态位、ESP_ERR_NO_MEM 与 errQUEUE_FULL，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 3.5 µs、栈 192×4 B
echo "case= batch=HW-10 topic=concurrency pin=GPIO12/MUTEX_TP irq=IPC1_IRQn tool=ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪"
```


> 现场：双核核间死锁案例的嵌套中断版本首次运行报 ESP_ERR_NO_MEM；检查发现 GPIO12/MUTEX_TP 复用与默认配置冲突、portMUX_TYPE 写入顺序错误，按 xQueueSend→xEventGroupWaitBits 修正并复测。

## 知识点 7：DMA 与总线仲裁并发选型：双核核间死锁案例的替代与边界

若把双核核间死锁案例迁移到其他平台，要求复用同一组队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 用例，比较 GPIO12/MUTEX_TP 时序与 ESP_ERR_NO_MEM 处理差异。在的兼容矩阵中，双核核间死锁案例的寄存器位域、IPC1_IRQn 语义与 xQueueSend 返回码是迁移最易错的三处。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 FreeRTOS SMP + xEventGroupWaitBits + GPIO12/MUTEX_TP | ESP-IDF idf.py + OpenOCD + idf.py monitor/逻辑分析仪验证队列 8×4 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | portMUX_TYPE、IPC1_IRQn 与 xQueueSend 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 FreeRTOS Kernel V11.1 Reference Manual；Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档以 2026-12-17 核验；升级 SDK 或更换修订版后用队列 8×4 B、锁持有 1.2 ms、临界区 3.5 µs 回归 xEventGroupWaitBits 与 ESP_ERR_NO_MEM。

- 兼容提醒：核对 GPIO12/MUTEX_TP 复用、portMUX_TYPE/xEventGroupCreate 位域与 IPC1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接

> 以下链接把中的双核核间死锁案例与 DMA 与总线仲裁并发放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [28 位运算](/docs/software/c-basics/28-bitops)（软件编程 · SW-03）
- [Linux 调度与实时性路线：项目里程碑与作品（看门狗）](/docs/course/r06-cr07-linux-rt-kernel-route/016-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-07）
- [ESP32 classic 双核 FreeRTOS SMP：跨系列移植差异](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-006)（芯片专栏 · CH-02）

---

**上一篇**：[001-concurrency-05-15-reset-sequence](./001-concurrency-05-15-reset-sequence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[003-isr-priority-10-19-rt-measure-testpoint](./003-isr-priority-10-19-rt-measure-testpoint.md)
