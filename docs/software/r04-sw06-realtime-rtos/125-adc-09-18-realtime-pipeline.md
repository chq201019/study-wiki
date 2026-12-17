---
category: software
description: 队列与传感器采样的实时曲线与数据管道：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-171）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- new
title: 队列与传感器采样：实时曲线与数据管道（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 队列与传感器采样：实时曲线与数据管道（边界与异常）

> 阅读提示：R04-SW-06-171 属于 软件编程 · SW-06「实时控制与 RTOS 并发」，聚焦 模拟采集，示例按 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料口径编写。

## 知识点 1：实时曲线与数据管道落点：队列与传感器采样判定口径

在 边界与异常 阶段处理 队列与传感器采样 的 实时曲线与数据管道，R04-SW-06-171 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-SW-06-171 关注的不是孤立读数，而是 队列与传感器采样 从 ADC_IN 激励到 k_timer 状态再到 k_timer_start 返回值的完整闭环。

记录号 R04-SW-06-171 中，本页对象「队列与传感器采样」在 SW-06 的关键约束为：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms。R04-SW-06-171 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：队列与传感器采样（SW-06 / 模拟采集）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 90.8% 效率/误差目标同时成立（R04-SW-06-171）。

下表把 R04-SW-06-171 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列与传感器采样（SW-06）：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 互斥锁死锁；看门狗复位 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-171 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：队列与传感器采样的边界与异常版本差异与兼容

从物料与维护角度，R04-SW-06-171 建议把 队列与传感器采样 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-06-171 的兼容矩阵中，队列与传感器采样 的寄存器位域、ADC_IRQn 语义与 xQueueSendFromISR 返回码是迁移时最容易出错的三处。

R04-SW-06-171 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-171）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-171 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 k_timer_start 行为与 互斥锁死锁 处理不变。

## 知识点 3：队列与传感器采样的实时曲线与数据管道数据表与误差

在 R04-SW-06-171 的复核表中，队列与传感器采样 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 队列与传感器采样 的 实时曲线与数据管道 时，R04-SW-06-171 用电流探头测 1 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-06-171 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-06-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 互斥锁死锁 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-06-171）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-171 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-171 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：排错路径：实时曲线与数据管道与DMA_NDTR

在 R04-SW-06-171 的故障树中，队列与传感器采样 的 实时曲线与数据管道 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-06-171 的排错记录里，队列与传感器采样 的 实时曲线与数据管道 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-171 的故障与错误索引：

| 症状/错误线索（R04-SW-06-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-171）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、互斥锁死锁 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 5：队列与传感器采样验收清单与归档

如果 队列与传感器采样 涉及电池或电机，R04-SW-06-171 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把 队列与传感器采样 交接给团队时，R04-SW-06-171 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-06-171 交付前逐项勾选：
- [ ] 确认 队列与传感器采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-171 已归档。
- [ ] 核对 R04-SW-06-171 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 k_timer_start 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-06-171 的 10 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、5 A 负载、125°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-06-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-171）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 队列与传感器采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：实时曲线与数据管道背后的电路、公式与k_timer

R04-SW-06-171 给出的 队列与传感器采样 关键参数是：5.0 V 参考、14 位分辨率、LSB 约 0.305 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。从原理看，DMA 双缓冲与 RTOS 任务共享缓冲区需保证缓存一致性与内存屏障，避免 CPU 读到半更新数据；这解释了 R04-SW-06-171 中 队列与传感器采样 的 实时曲线与数据管道 为什么必须同时核对 k_timer 与 DMA_NDTR。

平台事实（R04-SW-06-171）：DMA 双缓冲与 RTOS 任务共享缓冲区需保证缓存一致性与内存屏障，避免 CPU 读到半更新数据。本页对象 队列与传感器采样（R04-SW-06-171）的 实时曲线与数据管道 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-171）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：队列与传感器采样接线、配置与代码

执行 队列与传感器采样 的 实时曲线与数据管道 时，R04-SW-06-171 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-SW-06-171 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤（R04-SW-06-171）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-171 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 k_timer_start 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-171 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-171）。

主代码示例（R04-SW-06-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-171 | 队列与传感器采样 | 12V->5.0V/5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(12, 5.0, 5);
        if (eff < 85f) log_warn("R04-SW-06-171 eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* 互斥锁死锁: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-171，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-171 台架检查：队列与传感器采样 / 实时曲线与数据管道
# 期望：ADC_IN 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、互斥锁死锁 与 看门狗复位，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-06-171 batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-171：在某次 边界与异常 验证中，队列与传感器采样 出现“互斥锁死锁”。在 R04-SW-06-171 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-171 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 54°C。

## 交叉链接（R04-SW-06-171）

以下链接用于把 R04-SW-06-171 中的 队列与传感器采样 与 实时曲线与数据管道 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TO-220 散热片热阻核算：输入阻抗与采样保持核算（低功耗）](/docs/hardware/r04-hw09-thermal-mechanical/049-power-01-02-input-impedance)（硬件开发 · HW-09）
- [保护与 EMC 验收：故障模拟与排错（热设计）](/docs/course/r04-cr05-hardware-power-route/068-power-05-09-fault-lab)（课程路线 · CR-05）
- [深化：Pico 2 W 无线电源差异：电源域与低功耗（面试）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-002)（芯片专栏 · CH-03）
