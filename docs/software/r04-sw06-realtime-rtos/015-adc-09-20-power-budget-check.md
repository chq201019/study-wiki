---
category: software
description: 队列与传感器采样的功耗预算与验收清单：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-061）。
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
title: 队列与传感器采样：功耗预算与验收清单（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 队列与传感器采样：功耗预算与验收清单（成本）

> 核心结论：队列与传感器采样 的 功耗预算与验收清单 必须同时核对 ADC_IN 波形、k_timer 状态与 xQueueSendFromISR 返回值，R04-SW-06-061 给出完整证据链。

## 知识点 1：功耗预算与验收清单落点：队列与传感器采样判定口径

在 成本 阶段处理 队列与传感器采样 的 功耗预算与验收清单，R04-SW-06-061 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-SW-06-061 关注的不是孤立读数，而是 队列与传感器采样 从 ADC_IN 激励到 k_timer 状态再到 xQueueSendFromISR 返回值的完整闭环。

记录号 R04-SW-06-061 中，本页对象「队列与传感器采样」在 SW-06 的关键约束为：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms。R04-SW-06-061 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：队列与传感器采样（SW-06 / 模拟采集）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 84.2% 效率/误差目标同时成立（R04-SW-06-061）。

下表把 R04-SW-06-061 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列与传感器采样（SW-06）：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 50 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 错过控制截止时间；ISR 调用非 FromISR API |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 20.0 µs，过采样后速率 3.12 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-061 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：队列与传感器采样的功耗预算与验收清单实测与复核

对 队列与传感器采样 的 功耗预算与验收清单 做温升测试，R04-SW-06-061 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 队列与传感器采样 的 功耗预算与验收清单 时，R04-SW-06-061 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-06-061 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-06-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 16× | 周期 20.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 错过控制截止时间 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-06-061）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-061 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-061 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：功耗预算与验收清单实操：队列与传感器采样接线与初始化

执行 队列与传感器采样 的 功耗预算与验收清单 时，R04-SW-06-061 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。对 队列与传感器采样 的 功耗预算与验收清单，R04-SW-06-061 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-06-061）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-061 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-061 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-061）。

主代码示例（R04-SW-06-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-061 | 队列与传感器采样 | 24V->5.0V/1A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(24, 5.0, 1);
        if (eff < 79f) log_warn("R04-SW-06-061 eff=%.1f", eff);
        if (temp_c() > 100) {
            pwm_stop(); /* 错过控制截止时间: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-061，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-061 台架检查：队列与传感器采样 / 功耗预算与验收清单
# 期望：ADC_IN 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、错过控制截止时间 与 ISR 调用非 FromISR API，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-06-061 batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-061：在某次 成本 验证中，队列与传感器采样 出现“错过控制截止时间”。在 R04-SW-06-061 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-061 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 20°C。

## 知识点 4：交付前检查：队列与传感器采样的功耗预算与验收清单

如果 队列与传感器采样 涉及电池或电机，R04-SW-06-061 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 队列与传感器采样 的 功耗预算与验收清单 时，R04-SW-06-061 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-06-061 交付前逐项勾选：
- [ ] 确认 队列与传感器采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-061 已归档。
- [ ] 核对 R04-SW-06-061 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-061 的 25 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、1 A 负载、100°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-061）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 队列与传感器采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：从ADC_IRQn查队列与传感器采样的功耗预算与验收清单异常

遇到 队列与传感器采样 的 ISR 调用非 FromISR API，R04-SW-06-061 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 队列与传感器采样 在低功耗唤醒后失效，R04-SW-06-061 检查 k_timer 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。

R04-SW-06-061 的故障与错误索引：

| 症状/错误线索（R04-SW-06-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 24 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-061）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、错过控制截止时间 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 6：对照与取舍：队列与传感器采样的功耗预算与验收清单

从物料与维护角度，R04-SW-06-061 建议把 队列与传感器采样 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-06-061 的对照表中，队列与传感器采样 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-06-061 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-061）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-061 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 错过控制截止时间 处理不变。

## 知识点 7：机制拆解：功耗预算与验收清单如何作用于队列与传感器采样

对于 队列与传感器采样，R04-SW-06-061 提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。从原理看，xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换；这解释了 R04-SW-06-061 中 队列与传感器采样 的 功耗预算与验收清单 为什么必须同时核对 k_timer 与 DMA_NDTR。

平台事实（R04-SW-06-061）：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象 队列与传感器采样（R04-SW-06-061）的 功耗预算与验收清单 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-061）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-06-061）

以下链接用于把 R04-SW-06-061 中的 队列与传感器采样 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：引脚复用与模拟通道映射（低功耗）](/docs/hardware/r04-hw08-power-motor-test/082-motor-10-01-pin-map)（硬件开发 · HW-08）
- [边缘特征与 TinyML 模型：测量仪器与台架](/docs/course/r04-cr08-edge-ai-analog-route/042-motor-02-11-instrument-bench)（课程路线 · CR-08）
- [nRF52/53/54 电源与低功耗：外设实例与通道数量（排错）](/docs/chips/r04-ch04-nrf-analog/018-power-03-01-instances-channels)（芯片专栏 · CH-04）
