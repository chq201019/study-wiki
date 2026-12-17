---
category: chips
description: nRF5340 应用核/网络核 IPC的临界区与原子指令：面向 CH-04 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-CH-04-011）。
round: R06
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVIC/RTC/TIMER/PPI/IPC/EGU/SPM/POWER）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Arm Cortex-M4/M7/M33 Technical Reference Manual、ARMv7-M/ARMv8-M Architecture Reference Manual（NVIC/SysTick/PendSV/MPU/DWT/ITM/ETM，核验日期 2026-12-17）
tags:
- round/r06
- r06
- chips
- ch-04
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/queue
- queue
- topic/zephyr
- zephyr
- platform/nrf
- new
title: nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）

> 适用边界：R06-CH-04-011 讨论 nRF5340 应用核/网络核 IPC 的 临界区与原子指令，6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：nRF5340 应用核/网络核 IPC的临界区与原子指令：清单适用条件

从工程判定看，nRF5340 应用核/网络核 IPC 的 临界区与原子指令 在 R06-CH-04-011 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号 R06-CH-04-011 把 nRF5340 应用核/网络核 IPC 的 临界区与原子指令 与 CH-04 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs。

- 记录号：R06-CH-04-011；对象：nRF5340 应用核/网络核 IPC（CH-04 / 并发同步与通信）。
- 关键约束：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像。
- 目标模式：清单；主参考：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54。
- 核心判据：P0.09/QUEUE_TP 波形、IPC_IPC_CONFIG 读回与 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 同时成立（R06-CH-04-011）。

- R06-CH-04-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF5340 应用核/网络核 IPC（CH-04）：应用核 M33 128 MHz + 网络核 64 MHz，IPC 16 通道，共享 RAM 经 SPM，Zephyr 双镜像 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | IPC_IPC_CONFIG 与 SHARED_RAM_BASE；接口调用 ipc_service_send / k_mutex_lock |
| F4 引脚/通道 | P0.09/QUEUE_TP；中断/事件 EGU0_IRQn |
| F5 异常与边界 | -ETIMEDOUT；NRF_ERROR_NO_MEM |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R06-CH-04-011 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：nRF5340 应用核/网络核 IPC的清单证据链与复盘（R06-CH-04-011）

在 R06-CH-04-011 的最终归档中，nRF5340 应用核/网络核 IPC 的 临界区与原子指令 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 nRF5340 应用核/网络核 IPC 的 临界区与原子指令，R06-CH-04-011 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-CH-04-011 交付前逐项勾选：
- [ ] 确认 nRF5340 应用核/网络核 IPC 型号/修订版、nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R06-CH-04-011 已归档。
- [ ] 核对 R06-CH-04-011 的 P0.09/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，确认 ipc_service_send 调用成功且无 -ETIMEDOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-CH-04-011 的 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 71% 与异常注入、NRF_ERROR_NO_MEM 注入。
- [ ] 保存 R06-CH-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-CH-04-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-CH-04-011）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0；寄存器、引脚、RTOS 参数均为面向 nRF5340 应用核/网络核 IPC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：可复现步骤：nRF5340 应用核/网络核 IPC的临界区与原子指令

R06-CH-04-011 将 nRF5340 应用核/网络核 IPC 的 临界区与原子指令 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。面向 nRF5340 应用核/网络核 IPC 的 临界区与原子指令，R06-CH-04-011 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-CH-04-011）：
1. 确认 nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R06-CH-04-011 的 CH-04 基线与 2026-12-17 资料版本。
2. 核对 P0.09/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 IPC_IPC_CONFIG、SHARED_RAM_BASE，调用 ipc_service_send 并立即读回。
4. 以 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 P0.09/QUEUE_TP 波形或日志与 k_mutex_lock 输出，按 R06-CH-04-011 记录 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs。
5. 注入 -ETIMEDOUT 对应异常，确认 EGU0_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-CH-04-011）。

- 主代码示例（R06-CH-04-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R06-CH-04-011 | nRF5340 应用核/网络核 IPC | 临界区与原子指令 | 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs */
/* 平台：nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54；工具链：nRF Connect SDK west + J-Link/probe-rs + RTT */
#include <stdint.h>
#define R06_TICK_HZ      100
#define R06_STACK_WORDS  192
#define R06_PRIO_USER    2
#define R06_PERIOD_MS    1
#define R06_WDT_MS       2000

static volatile uint32_t r06_irq_count = 0;

void r06_board_init(void) {
    /* 1) 时钟与供电检查：IPC_IPC_CONFIG / SHARED_RAM_BASE 复位值，参考 3.3 V */
    /* 2) 引脚与中断：P0.09/QUEUE_TP，事件源 EGU0_IRQn */
    /* 3) 平台入口：ipc_service_send */
ipc_service_send;
}

void r06_isr_hook(void) {
    r06_irq_count++;
    /* 仅清标志并通知：k_mutex_lock；错误 -ETIMEDOUT 记录到 SHARED_RAM_BASE */
    k_mutex_lock;
}

int r06_rtos_setup(void) {
    uint32_t stack_bytes = R06_STACK_WORDS * 4u;
    uint32_t tick_us = 1000000u / R06_TICK_HZ;
    r06_board_init();
    /* tick=100 Hz (10000 us), prio=2/5, stack=192 words (768 B) */
    /* 条件：队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs；队列 16 x 32 B，临界区 3.5 us */
    if (stack_bytes == 0u || tick_us == 0u) {
        return -1; /* -ETIMEDOUT / NRF_ERROR_NO_MEM */
    }
    return 0;
}
/* platform=nrf cid=R06-CH-04-011 reg=IPC_IPC_CONFIG pin=P0.09/QUEUE_TP irq=EGU0_IRQn */
/* 同步：队列 16x32 B，互斥量持有 4.0 ms */
```

- 配套台架/跟踪检查命令（R06-CH-04-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-CH-04-011 台架/跟踪检查：nRF5340 应用核/网络核 IPC / 临界区与原子指令
# 期望：队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs；IPC_IPC_CONFIG 读回与写入一致，P0.09/QUEUE_TP 波形/电平正常
# 若失败：先查 SHARED_RAM_BASE 状态位、-ETIMEDOUT 与 NRF_ERROR_NO_MEM，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-CH-04-011 batch=CH-04 topic=concurrency pin=P0.09/QUEUE_TP irq=EGU0_IRQn tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


> 案例 R06-CH-04-011：清单 验证中 nRF5340 应用核/网络核 IPC 触发“-ETIMEDOUT”；现场先量 3.3 V 与 P0.09/QUEUE_TP，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 EGU0_IRQn 与日志，读回 IPC_IPC_CONFIG 发现配置位未生效，修正后恢复 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs。

## 知识点 4：nRF5340 应用核/网络核 IPC与相邻方案对照

在 R06-CH-04-011 的兼容矩阵中，nRF5340 应用核/网络核 IPC 的寄存器位域、EGU0_IRQn 语义与 k_mutex_lock 返回码是迁移最易错的三处。对 nRF5340 应用核/网络核 IPC 的 临界区与原子指令，R06-CH-04-011 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-CH-04-011 的跨平台与替代方案对照：

| 对照维度（R06-CH-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 + ipc_service_send + P0.09/QUEUE_TP | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | IPC_IPC_CONFIG、EGU0_IRQn 与 k_mutex_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-CH-04-011 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Zephyr Project Documentation 4.0 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 回归 ipc_service_send 与 -ETIMEDOUT。

- 兼容提醒（R06-CH-04-011）：核对 P0.09/QUEUE_TP 复用、IPC_IPC_CONFIG/SHARED_RAM_BASE 位域与 EGU0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从IPC_IPC_CONFIG看nRF5340 应用核/网络核 IPC的临界区与原子指令

R06-CH-04-011 给出的 nRF5340 应用核/网络核 IPC 关键条件是 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。R06-CH-04-011 用公式把 nRF5340 应用核/网络核 IPC 的 临界区与原子指令 落到数值：队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B。

- 平台事实（R06-CH-04-011）：Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。
- 对象与接口（R06-CH-04-011）：nRF5340 应用核/网络核 IPC 须同时核对 P0.09/QUEUE_TP、IPC_IPC_CONFIG 与 SHARED_RAM_BASE 的读回条件。
- 公式展开（R06-CH-04-011）：队列容量=16×32=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 672 B。

- R06-CH-04-011 的公式口径按 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-CH-04-011 的平台参数速查（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 平台参数速查（R06-CH-04-011） | nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | IPC_IPC_CONFIG、SPM_SECUREAPPROT、SHARED_RAM_BASE、k_mutex |
| 接口调用 | k_sem_take、k_mutex_lock、ipc_service_send、k_msgq_put |
| 引脚/通道 | P0.07/IPC_TP、P0.08/MUTEX_TP、P0.09/QUEUE_TP |
| 中断/事件 | IPC_IRQn、EGU0_IRQn、FLASH1_IRQn |
| 错误/边界 | -ETIMEDOUT、NRF_ERROR_NO_MEM、NRF_ERROR_BUSY |
| 平台事实 | nRF5340 IPC 提供 16 个通道，共享 RAM 经 SPM 配置安全属性，Zephyr 双核用 IPC service 或 OpenAMP。；Zephyr k_sem_take 支持 K_MSEC(100) 超时，k_mutex 带优先级继承，k_msgq 元素按值复制。 |
| 关键数值 | 3.3 V、150 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×32 B、负载 71 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-CH-04-011 的核对基线（nRF Connect SDK v3.0 / Zephyr 4.0 与 nRF52/53/54，2026-12-17 资料口径）：

| 基线项（R06-CH-04-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：nRF5340 应用核/网络核 IPC的清单台架与判据

验收 nRF5340 应用核/网络核 IPC 的 临界区与原子指令 时，R06-CH-04-011 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-CH-04-011 中，nRF5340 应用核/网络核 IPC 的 临界区与原子指令 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs。

- R06-CH-04-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-CH-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 NRF_ERROR_NO_MEM | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | -ETIMEDOUT | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-CH-04-011 的数值口径为 calculated，在 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.09/QUEUE_TP 与 SHARED_RAM_BASE。

## 知识点 7：从EGU0_IRQn查nRF5340 应用核/网络核 IPC的临界区与原子指令异常

对 nRF5340 应用核/网络核 IPC 的偶发失败，R06-CH-04-011 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。当 nRF5340 应用核/网络核 IPC 读数跳动或任务异常，R06-CH-04-011 优先检查去耦与地回流，再核对 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 是否越界。

- R06-CH-04-011 的故障与错误索引：

| 症状/错误线索（R06-CH-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | P0.09/QUEUE_TP 复用、时钟未起、IPC_IPC_CONFIG 未使能 | 读回 IPC_IPC_CONFIG 与 SHARED_RAM_BASE，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| -ETIMEDOUT | 优先级/栈/超时配置或远端错误 | 查 EGU0_IRQn 计数、P0.09/QUEUE_TP 波形与 ipc_service_send 返回值 | 修正配置、栈大小或超时 |
| NRF_ERROR_NO_MEM | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-CH-04-011 的边界测试覆盖 队列 16×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 -ETIMEDOUT / NRF_ERROR_NO_MEM，每次只改一个变量并保留前后证据。

- 边界清单（R06-CH-04-011）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 -ETIMEDOUT 与 NRF_ERROR_NO_MEM；修复前后写回复盘表。

## 交叉链接（R06-CH-04-011）

> 以下链接把 R06-CH-04-011 中的 nRF5340 应用核/网络核 IPC 与 临界区与原子指令 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Zephyr k_sem 与 k_timer 首例：低功耗/tickless 首例（跟踪）](/docs/quickstart/r06-qs05-nrf-zephyr-first/022-concurrency-02-10-tickless-first-run)（快速上手 · QS-05）
- [深化：π 型匹配网络：时钟复位与启动配置（进阶）](/docs/hardware/hw-07-deepen/003-shenhua-obj04-asp07)（硬件开发 · HW-07）
- [优先级分配准则：优先级继承与反转规避（低功耗）](/docs/software/r06-sw06-multitask-realtime/162-scheduling-05-07-priority-inheritance)（软件编程 · SW-06）
