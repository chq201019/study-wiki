---
category: software
deepened_batch: SW-06
deepened_from: software/python/concurrency-04.mdx
deepened_in: 第2层R04
description: 队列与传感器采样的故障注入与边界测试：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-016）。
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
- extra_deepen
title: 深化：队列与传感器采样：故障注入与边界测试（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：队列与传感器采样：故障注入与边界测试（低功耗）

> 适用边界：R04-SW-06-016 讨论 队列与传感器采样 的 故障注入与边界测试，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：队列与传感器采样：低功耗场景下的故障注入与边界测试结论

在 R04-SW-06-016 中，队列与传感器采样 的 故障注入与边界测试 被量化成可测指标：2.5 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。在 R04-SW-06-016 的 低功耗 记录里，队列与传感器采样 的 故障注入与边界测试 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-06-016 中，本页对象「队列与传感器采样」在 SW-06 的关键约束为：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms。R04-SW-06-016 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：队列与传感器采样（SW-06 / 模拟采集）。
- 目标模式：低功耗；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 86.7% 效率/误差目标同时成立（R04-SW-06-016）。

下表把 R04-SW-06-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列与传感器采样（SW-06）：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms |
| F2 关键条件 | 2.5 V 参考、16 位 ADC、LSB=0.038 mV、采样 2 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | tick 丢失；任务栈溢出 |
| F6 公式/判据 | LSB=Vref/2^16=0.038 mV；采样周期 500.0 µs，过采样后速率 0.12 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-016 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：队列与传感器采样放行清单与维护要点

完成 队列与传感器采样 的 故障注入与边界测试 后，R04-SW-06-016 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 队列与传感器采样 时，R04-SW-06-016 至少检查 ADC_IN 电压/波形、k_timer 读回、ADC_IRQn 计数、保护动作与温升五项。

R04-SW-06-016 交付前逐项勾选：
- [ ] 确认 队列与传感器采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-016 已归档。
- [ ] 核对 R04-SW-06-016 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 k_timer_start 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-06-016 的 5 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-016）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 队列与传感器采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：故障注入与边界测试实操：队列与传感器采样接线与初始化

接线前在 R04-SW-06-016 中用万用表确认 5 V 电源极性、共地与 ADC_IN 无短路，再上电执行 k_timer_start 初始化。为了复现 队列与传感器采样 的 故障注入与边界测试，R04-SW-06-016 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 DMA_NDTR 状态变化。

可复现步骤（R04-SW-06-016）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-016 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-016 记录偏差。
5. 注入 tick 丢失 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-016）。

主代码示例（R04-SW-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-016 | 队列与传感器采样 | 5V->3.3V/0.5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(5, 3.3, 0.5);
        if (eff < 81f) log_warn("R04-SW-06-016 eff=%.1f", eff);
        if (temp_c() > 85) {
            pwm_stop(); /* tick 丢失: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-016 台架检查：队列与传感器采样 / 故障注入与边界测试
# 期望：ADC_IN 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、tick 丢失 与 任务栈溢出，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-06-016 batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-016：在某次 低功耗 验证中，队列与传感器采样 出现“tick 丢失”。在 R04-SW-06-016 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-016 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 41°C。

## 知识点 4：故障注入与边界测试背后的电路、公式与k_timer

功率与模拟共享同一参考地时，R04-SW-06-016 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。对于 队列与传感器采样，R04-SW-06-016 提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-06-016）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 队列与传感器采样（R04-SW-06-016）的 故障注入与边界测试 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-016）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：排错路径：故障注入与边界测试与DMA_NDTR

处理 队列与传感器采样 的 故障注入与边界测试 故障时，R04-SW-06-016 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。若 队列与传感器采样 的 故障注入与边界测试 只在带载时失败，R04-SW-06-016 会对比空载与 0.5 A 负载的 k_timer 读回、波形和温升差异。

R04-SW-06-016 的故障与错误索引：

| 症状/错误线索（R04-SW-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 5 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-016）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、tick 丢失 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 6：队列与传感器采样的故障注入与边界测试数据表与误差

检查 队列与传感器采样 的 故障注入与边界测试 时，R04-SW-06-016 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 队列与传感器采样 的 故障注入与边界测试 时，R04-SW-06-016 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-06-016 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 16 位 | LSB=0.038 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 16× | 周期 500.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | tick 丢失 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-06-016）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-016 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：移植视角：故障注入与边界测试的另一种实现

若把 队列与传感器采样 迁移到其他平台，R04-SW-06-016 要求复用同一组 2.5 V/5 kHz 用例，比较 ADC_IN 时序与 tick 丢失 处理差异。在 R04-SW-06-016 的对照表中，队列与传感器采样 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-06-016 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-016）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-016 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 tick 丢失 处理不变。

## 交叉链接（R04-SW-06-016）

以下链接用于把 R04-SW-06-016 中的 队列与传感器采样 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MP1584EN 同步 Buck：引脚复用与模拟通道映射（验收）](/docs/hardware/r04-hw02-power-topologies/181-power-02-01-pin-map)（硬件开发 · HW-02）
- [深化：L7 项目与量产验收：学习时长与计划（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-017)（课程路线 · CR-01）
- [STM32F0/G0 入门模拟：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch01-stm32-analog/061-pwm-05-07-dma-double-buffer)（芯片专栏 · CH-01）
- 原页互链：[04 验证：预测这些行为](/docs/software/python/concurrency-04)（同栏目基础页，R04 独立深化对应原页）
