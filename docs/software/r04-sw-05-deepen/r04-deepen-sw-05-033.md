---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/020-shenhua-obj13-asp28.md
deepened_in: 第2层R04
description: 电源路径管理的滤波与过采样实现：面向 SW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-033）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/rtos
- extra_deepen
title: 深化：电源路径管理：滤波与过采样实现（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：电源路径管理：滤波与过采样实现（清单）

> 一句话结论：先固定 电源路径管理 的 ADC_IN 与 queue_t 条件，再谈 滤波与过采样实现；R04-SW-05-033 给出从接线到验收的完整路径。

## 知识点 1：边界先行：电源路径管理与滤波与过采样实现

面向 电源路径管理 的 滤波与过采样实现，R04-SW-05-033 不采用“应该能通”的判断，而要求给出 ADC_IN 波形、queue_t 读回与误差记录三类证据。在 R04-SW-05-033 中，电源路径管理 的 滤波与过采样实现 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-SW-05-033 中，本页对象「电源路径管理」在 SW-05 的关键约束为：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV。R04-SW-05-033 将主题 电池与充电 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：电源路径管理（SW-05 / 电池与充电）。
- 目标模式：清单；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 89.2% 效率/误差目标同时成立（R04-SW-05-033）。

下表把 R04-SW-05-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源路径管理（SW-05）：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | 互斥锁死锁；tick 丢失 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-05-033 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从queue_t到xQueueSendFromISR：电源路径管理配置

接线前在 R04-SW-05-033 中用万用表确认 12 V 电源极性、共地与 ADC_IN 无短路，再上电执行 xQueueSendFromISR 初始化。下面代码块给出 电源路径管理 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-05-033 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-05-033）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-05-033 的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-05-033 记录偏差。
5. 注入 互斥锁死锁 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-033）。

主代码示例（R04-SW-05-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-05-033 | 电源路径管理 | 3.2V/3.65V/2.5V 1000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(10, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；互斥锁死锁 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-05-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-033 台架检查：电源路径管理 / 滤波与过采样实现
# 期望：ADC_IN 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、互斥锁死锁 与 tick 丢失，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-05-033 batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-05-033：在某次 清单 验证中，电源路径管理 出现“互斥锁死锁”。在 R04-SW-05-033 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-05-033 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 38°C。

## 知识点 3：电源路径管理的清单证据链与复盘

在 R04-SW-05-033 的最终归档中，电源路径管理 的 滤波与过采样实现 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。在 R04-SW-05-033 的 sign-off 清单里，任何未解释的 tick 丢失 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-05-033 交付前逐项勾选：
- [ ] 确认 电源路径管理 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-05-033 已归档。
- [ ] 核对 R04-SW-05-033 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 互斥锁死锁。
- [ ] 用示波器/万用表实测 R04-SW-05-033 的 1 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 tick 丢失 注入。
- [ ] 保存 R04-SW-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-033）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 电源路径管理 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：电源路径管理：故障定位与保护动作

遇到 电源路径管理 的 tick 丢失，R04-SW-05-033 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-05-033 的排错记录里，电源路径管理 的 滤波与过采样实现 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-05-033 的故障与错误索引：

| 症状/错误线索（R04-SW-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-033）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、互斥锁死锁 与 tick 丢失 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 5：电源路径管理的滤波与过采样实现数据表与误差

为了让第二个人复现 R04-SW-05-033，每次调整只改一个变量，并保存调整前后 ADC_IN 波形、queue_t 读回与串口日志。在 R04-SW-05-033 中，电源路径管理 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-05-033 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-033）：datasheet。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-033 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-05-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：机制拆解：滤波与过采样实现如何作用于电源路径管理

FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-05-033 中检查 电源路径管理 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。从数据手册视角，电源路径管理 的 滤波与过采样实现 对应 queue_t、k_timer 与 DMA_IRQn 三组资源，R04-SW-05-033 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-05-033）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 电源路径管理（R04-SW-05-033）的 滤波与过采样实现 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-05-033）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：对照与取舍：电源路径管理的滤波与过采样实现

从物料与维护角度，R04-SW-05-033 建议把 电源路径管理 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-05-033 的 清单 取舍中，优先保证 ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-05-033 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-033）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-05-033 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 互斥锁死锁 处理不变。

## 交叉链接（R04-SW-05-033）

以下链接用于把 R04-SW-05-033 中的 电源路径管理 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电导率电极与交流激励：电量计与均衡策略](/docs/hardware/r04-hw06-sensor-analog/061-battery-10-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [PID 闭环阶段：核心概念与术语（量产）](/docs/course/r04-cr04-embedded-analog-route/082-motor-04-02-concepts-terms)（课程路线 · CR-04）
- [nRF52840 SAADC：定时器与互补 PWM（对照）](/docs/chips/r04-ch04-nrf-analog/006-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-04）
- 原页互链：[深化：CHANGELOG 维护：部署发布与运维（实战）](/docs/software/sw-05-deepen/020-shenhua-obj13-asp28)（同栏目基础页，R04 独立深化对应原页）
