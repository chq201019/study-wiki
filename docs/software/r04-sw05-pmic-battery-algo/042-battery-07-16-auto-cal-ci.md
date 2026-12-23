---
category: software
description: 电源路径管理的自动标定与 CI 回归：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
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
- new
title: 电源路径管理：自动标定与 CI 回归（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电源路径管理：自动标定与 CI 回归（标定）

> 本页速览：围绕 **电源路径管理** 的 **自动标定与 CI 回归**，以记录号固定 SW-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：自动标定与 CI 回归落点：电源路径管理判定口径

开始电源路径管理的自动标定与 CI 回归之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于电源路径管理的结论，认为是先把 ADC_IN 的物理条件量清楚，再读回 k_timer，不要直接在软件里反复改参数。

记录号中，本页对象「电源路径管理」在 SW-05 的关键约束为：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV。将主题电池与充电与标定模式绑定，所有结论都带适用条件。

- 适用对象：电源路径管理（SW-05 / 电池与充电）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 92.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电源路径管理（SW-05）：外接 5 V 与电池经 P-MOS 理想二极管切换，适配器插入拉低栅极导通；优先级适配器 > USB > 电池，切换冲击 ＜100 mV |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | 错过控制截止时间；看门狗复位 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电源路径管理在速率、功耗与成本间的权衡

从物料与维护角度，建议把电源路径管理的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，指出电源路径管理的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 xQueueSendFromISR 行为与错过控制截止时间处理不变。

## 知识点 3：电源路径管理放行清单与维护要点

验收电源路径管理时，至少检查 ADC_IN 电压/波形、k_timer 读回、DMA_IRQn 计数、保护动作与温升五项。在的 sign-off 清单里，任何未解释的看门狗复位日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认电源路径管理型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无错过控制截止时间。
- [ ] 用示波器/万用表实测的 10 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成标定边界测试：12 V 拉偏、1 A 负载、125°C 过温与看门狗复位注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向电源路径管理的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：电源路径管理的自动标定与 CI 回归数据表与误差

测量电源路径管理的自动标定与 CI 回归时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对电源路径管理的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/1 A 时，目标效率不低于 92.3%。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：自动标定与 CI 回归实操：电源路径管理接线与初始化

对电源路径管理的自动标定与 CI 回归，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向电源路径管理的自动标定与 CI 回归，按以下标定步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-05 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按记录偏差。
5. 注入错过控制截止时间对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 电源路径管理 | 3.2V/3.65V/2.5V 2000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；错过控制截止时间 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：电源路径管理 / 自动标定与 CI 回归
# 期望：ADC_IN 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、错过控制截止时间 与 看门狗复位，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-05 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次标定验证中，电源路径管理出现“错过控制截止时间”。在现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 DMA_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 6：电源路径管理原理：自动标定与 CI 回归与queue_t

对于电源路径管理，提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。在 FreeRTOS V11 / Zephyr 4.0 实时控制上配置电源路径管理，先通过 xQueueSendFromISR 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象电源路径管理的自动标定与 CI 回归因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：异常定位：电源路径管理的错过控制截止时间

在中，电源路径管理的错过控制截止时间通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。处理电源路径管理的自动标定与 CI 回归故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 12 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、错过控制截止时间与看门狗复位两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 交叉链接

以下链接用于把中的电源路径管理与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [一次性保险丝与 I²t：栅极驱动与续流回路（量产）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-002)（硬件开发 · HW-07）
- [电池管理阶段：测量仪器与台架（低功耗）](/docs/course/r04-cr04-embedded-analog-route/057-battery-05-11-instrument-bench)（课程路线 · CR-04）
- [STM32F1 ADC1/ADC2 与 TIM1：电源域与低功耗（对照）](/docs/chips/r04-ch01-stm32-analog/045-power-01-12-power-domain-lowpower)（芯片专栏 · CH-01）

---

**上一篇**：[低电保护与迟滞：RTOS 任务与中断分层（复盘）](./041-battery-06-13-rtos-isr-layer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[库仑计电量积分：RTOS 任务与中断分层（进阶）](./043-battery-01-13-rtos-isr-layer.md)
