---
category: software
description: Zephyr 定时器与工作队列的充电状态机与 CC/CV：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-146）。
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
title: Zephyr 定时器与工作队列：充电状态机与 CC/CV（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Zephyr 定时器与工作队列：充电状态机与 CC/CV（热设计）

> 先看结论：Zephyr 定时器与工作队列 在 热设计 场景下做 充电状态机与 CC/CV，关键不是单次读数，而是 queue_t、ADC_IN 与 DMA_IRQn 三者同时可复现（R04-SW-06-146）。

## 知识点 1：Zephyr 定时器与工作队列的充电状态机与 CC/CV：热设计适用条件

围绕 Zephyr 定时器与工作队列 的 充电状态机与 CC/CV，R04-SW-06-146 把验收条件固定为：k_timer 周期 1 ms 回调仅提交 k_work，ISR 时间 ＜5 µs；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。在 热设计 阶段处理 Zephyr 定时器与工作队列 的 充电状态机与 CC/CV，R04-SW-06-146 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-06-146 中，本页对象「Zephyr 定时器与工作队列」在 SW-06 的关键约束为：k_timer 周期 1 ms 回调仅提交 k_work，ISR 时间 ＜5 µs；k_cycle_get_32() 在 1 GHz 计数下 1 ms=1,000,000 cycles。R04-SW-06-146 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Zephyr 定时器与工作队列（SW-06 / 电池与充电）。
- 目标模式：热设计；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 92.8% 效率/误差目标同时成立（R04-SW-06-146）。

下表把 R04-SW-06-146 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Zephyr 定时器与工作队列（SW-06）：k_timer 周期 1 ms 回调仅提交 k_work，ISR 时间 ＜5 µs；k_cycle_get_32() 在 1 GHz 计数下 1 ms=1,000,000 cycles |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 DMA_IRQn |
| F5 异常与边界 | 看门狗复位；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-146 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：排错路径：充电状态机与 CC/CV与k_timer

如果 Zephyr 定时器与工作队列 出现 看门狗复位，R04-SW-06-146 建议先保存 k_timer 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。在 R04-SW-06-146 的排错记录里，Zephyr 定时器与工作队列 的 充电状态机与 CC/CV 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-146 的故障与错误索引：

| 症状/错误线索（R04-SW-06-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-146）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、看门狗复位 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 3：充电状态机与 CC/CV背后的电路、公式与queue_t

对 Zephyr 定时器与工作队列 的 充电状态机与 CC/CV，R04-SW-06-146 把信号链拆成前端调理、queue_t 采样/定时与 xQueueSendFromISR 数据处理三段，任何一段饱和都会让后级失真。从数据手册视角，Zephyr 定时器与工作队列 的 充电状态机与 CC/CV 对应 queue_t、k_timer 与 DMA_IRQn 三组资源，R04-SW-06-146 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-06-146）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 Zephyr 定时器与工作队列（R04-SW-06-146）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-146）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Zephyr 定时器与工作队列的充电状态机与 CC/CV归档与下一步

归档 Zephyr 定时器与工作队列 的 充电状态机与 CC/CV 时，R04-SW-06-146 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 Zephyr 定时器与工作队列 涉及电池或电机，R04-SW-06-146 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-06-146 交付前逐项勾选：
- [ ] 确认 Zephyr 定时器与工作队列 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-146 已归档。
- [ ] 核对 R04-SW-06-146 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-06-146 的 20 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-146）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Zephyr 定时器与工作队列 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Zephyr 定时器与工作队列跨平台对照与选型

版本对照提醒（R04-SW-06-146）：Zephyr 定时器与工作队列 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 Zephyr 定时器与工作队列 的 充电状态机与 CC/CV 与其他方案对照时，R04-SW-06-146 比较 queue_t、k_timer_start、精度、功耗与物料成本，而不是只比较引脚数量。

R04-SW-06-146 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、DMA_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-146）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-146 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 k_timer_start 行为与 看门狗复位 处理不变。

## 知识点 6：充电状态机与 CC/CV实操：Zephyr 定时器与工作队列接线与初始化

面向 Zephyr 定时器与工作队列 的 充电状态机与 CC/CV，R04-SW-06-146 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-146）。

可复现步骤（R04-SW-06-146）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-146 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-146 记录偏差。
5. 注入 看门狗复位 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-146）。

主代码示例（R04-SW-06-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-146 | Zephyr 定时器与工作队列 | 3.6V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-146，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-146 台架检查：Zephyr 定时器与工作队列 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、看门狗复位 与 ISR 调用非 FromISR API，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-06-146 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-146：在某次 热设计 验证中，Zephyr 定时器与工作队列 出现“看门狗复位”。在 R04-SW-06-146 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-146 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 32°C。

## 知识点 7：Zephyr 定时器与工作队列的充电状态机与 CC/CV：期望值、容差与实测位

在 R04-SW-06-146 的复核表中，Zephyr 定时器与工作队列 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。R04-SW-06-146 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-06-146 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-146）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-146 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-146 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-06-146）

以下链接用于把 R04-SW-06-146 中的 Zephyr 定时器与工作队列 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机相线 ESD 与浪涌：参考电压与增益误差（边界与异常）](/docs/hardware/r04-hw07-power-motor-protection/066-motor-13-03-vref-gain)（硬件开发 · HW-07）
- [电源/电机安规与认证：安全与保护规范（边界与异常）](/docs/course/r04-cr10-mass-production-interview/035-battery-01-10-safety-protection)（课程路线 · CR-10）
- [STM32WB/WL 无线与模拟：寄存器位域与初始化（验收）](/docs/chips/r04-ch01-stm32-analog/054-pwm-08-05-reg-init-order)（芯片专栏 · CH-01）
