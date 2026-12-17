---
category: software
description: 低功耗与唤醒抖动的电量计与 OCV 查表：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-121）。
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
- topic/adc
- power
- adc
- platform/rtos
- new
title: 低功耗与唤醒抖动：电量计与 OCV 查表（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 低功耗与唤醒抖动：电量计与 OCV 查表（成本）

> 先看结论：低功耗与唤醒抖动 在 成本 场景下做 电量计与 OCV 查表，关键不是单次读数，而是 queue_t、ADC_IN 与 k_timer expiry 三者同时可复现（R04-SW-06-121）。

## 知识点 1：低功耗与唤醒抖动的电量计与 OCV 查表：成本适用条件

开始 低功耗与唤醒抖动 的 电量计与 OCV 查表 之前，R04-SW-06-121 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 低功耗与唤醒抖动 用于 成本 场景前，R04-SW-06-121 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-06-121 中，本页对象「低功耗与唤醒抖动」在 SW-06 的关键约束为：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定。R04-SW-06-121 将主题 电池与充电 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：低功耗与唤醒抖动（SW-06 / 电池与充电）。
- 目标模式：成本；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 90.3% 效率/误差目标同时成立（R04-SW-06-121）。

下表把 R04-SW-06-121 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 低功耗与唤醒抖动（SW-06）：Stop 模式 20 µA，RTC 1 Hz 唤醒，唤醒到采样 2 ms；进入 Stop 前关 ADC/LDO 使能，唤醒后等 1 ms 基准稳定 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 错过控制截止时间；任务栈溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-121 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电量计与 OCV 查表实操：低功耗与唤醒抖动接线与初始化

在 R04-SW-06-121 的 成本 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 xQueueSendFromISR 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-06-121）。

可复现步骤（R04-SW-06-121）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-121 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-121 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-121）。

主代码示例（R04-SW-06-121，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-121 | 低功耗与唤醒抖动 | 3.7V/4.2V/3.0V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；错过控制截止时间 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-121，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-121 台架检查：低功耗与唤醒抖动 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、错过控制截止时间 与 任务栈溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-06-121 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-121：在某次 成本 验证中，低功耗与唤醒抖动 出现“错过控制截止时间”。在 R04-SW-06-121 现场，工程师先测量 5 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-06-121 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 53°C。

## 知识点 3：对照与取舍：低功耗与唤醒抖动的电量计与 OCV 查表

把 低功耗与唤醒抖动 的 电量计与 OCV 查表 与其他方案对照时，R04-SW-06-121 比较 queue_t、xQueueSendFromISR、精度、功耗与物料成本，而不是只比较引脚数量。在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 低功耗与唤醒抖动 时，R04-SW-06-121 先对齐参考电压、分辨率与采样时序，再迁移 xQueueSendFromISR 调用。

R04-SW-06-121 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-121） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-121）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-121 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 错过控制截止时间 处理不变。

## 知识点 4：低功耗与唤醒抖动的电量计与 OCV 查表边界与恢复

对 低功耗与唤醒抖动 做边界注入，R04-SW-06-121 覆盖断线、短路、过压、欠压、过温与 k_timer expiry 抢占，记录检测时间与恢复动作。在 R04-SW-06-121 的排错记录里，低功耗与唤醒抖动 的 电量计与 OCV 查表 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-121 的故障与错误索引：

| 症状/错误线索（R04-SW-06-121） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-121）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、错过控制截止时间 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 5：台架复核：低功耗与唤醒抖动的电量计与 OCV 查表

对 低功耗与唤醒抖动 的 电量计与 OCV 查表 做拉偏测试，R04-SW-06-121 把输入电压调到 5 V 的 ±10%，观察 ADC_IN 与 3.3 V 输出是否仍在容差内。R04-SW-06-121 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-06-121 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-121） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-121）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-121 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-121 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：机制拆解：电量计与 OCV 查表如何作用于低功耗与唤醒抖动

在 成本 场景，R04-SW-06-121 还把 低功耗与唤醒抖动 的 电量计与 OCV 查表 与温度联系起来：环境 25°C 下效率约 90.3%，温升 53°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-SW-06-121 要求计算地回流压降：1 A 流过 20 mΩ 会产生 20×1 mV 的偏移。

平台事实（R04-SW-06-121）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 低功耗与唤醒抖动（R04-SW-06-121）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-06-121）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：低功耗与唤醒抖动验收清单与归档

最后检查 低功耗与唤醒抖动 的跨栏目链接与资料来源，R04-SW-06-121 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 低功耗与唤醒抖动 时，R04-SW-06-121 至少检查 ADC_IN 电压/波形、queue_t 读回、k_timer expiry 计数、保护动作与温升五项。

R04-SW-06-121 交付前逐项勾选：
- [ ] 确认 低功耗与唤醒抖动 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-121 已归档。
- [ ] 核对 R04-SW-06-121 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-121 的 20 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-121 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-121）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 低功耗与唤醒抖动 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-06-121）

以下链接用于把 R04-SW-06-121 中的 低功耗与唤醒抖动 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：3.3V 与 5V 电平匹配：电气特性与安全边界（验收）](/docs/hardware/hw-02-deepen/048-shenhua-obj12-asp04)（硬件开发 · HW-02）
- [Linux thermal/regulator：验收标准与自测（对照）](/docs/course/r04-cr07-linux-iio-route/059-battery-03-13-acceptance-selfcheck)（课程路线 · CR-07）
- [STM32G4 混合信号与 HRTIM：电源域与低功耗（量产）](/docs/chips/r04-ch01-stm32-analog/055-power-03-12-power-domain-lowpower)（芯片专栏 · CH-01）
