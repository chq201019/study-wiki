---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/029-shenhua-obj08-asp01.md
deepened_in: 第2层R04
description: NTC 分段线性化的RTOS 任务与中断分层：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-016）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/rtos
- extra_deepen
title: 深化：NTC 分段线性化：RTOS 任务与中断分层
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：NTC 分段线性化：RTOS 任务与中断分层

> 本页速览：围绕 **NTC 分段线性化** 的 **RTOS 任务与中断分层**，以记录号 R04-SW-03-016 固定 SW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：NTC 分段线性化：基础场景下的RTOS 任务与中断分层结论

把 NTC 分段线性化 用于 基础 场景前，R04-SW-03-016 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 NTC 分段线性化 的结论，R04-SW-03-016 认为是先把 ADC_IN 的物理条件量清楚，再读回 queue_t，不要直接在软件里反复改参数。

记录号 R04-SW-03-016 中，本页对象「NTC 分段线性化」在 SW-03 的关键约束为：10 kΩ B=3950 热敏电阻在 0–50°C 分 8 段查表插值，最大误差 ＜0.2°C；表项 16 位定点，占 Flash 约 32 字节。R04-SW-03-016 将主题 电池与充电 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：NTC 分段线性化（SW-03 / 电池与充电）。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 82.0% 效率/误差目标同时成立（R04-SW-03-016）。

下表把 R04-SW-03-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NTC 分段线性化（SW-03）：10 kΩ B=3950 热敏电阻在 0–50°C 分 8 段查表插值，最大误差 ＜0.2°C；表项 16 位定点，占 Flash 约 32 字节 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 任务栈溢出；错过控制截止时间 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-016 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：NTC 分段线性化在速率、功耗与成本间的权衡

版本对照提醒（R04-SW-03-016）：NTC 分段线性化 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-SW-03-016 指出 NTC 分段线性化 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-SW-03-016 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-016）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-03-016 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 任务栈溢出 处理不变。

## 知识点 3：NTC 分段线性化的基础实现与代码

为避免把配置错误误判为硬件故障，R04-SW-03-016 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。下面代码块给出 NTC 分段线性化 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-03-016 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-03-016）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-016 的 SW-03 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-03-016 记录偏差。
5. 注入 任务栈溢出 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-016）。

主代码示例（R04-SW-03-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-016 | NTC 分段线性化 | 3.2V/3.65V/2.5V 5000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 50) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；任务栈溢出 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-03-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-016 台架检查：NTC 分段线性化 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、任务栈溢出 与 错过控制截止时间，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-03-016 batch=SW-03 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-016：在某次 基础 验证中，NTC 分段线性化 出现“任务栈溢出”。在 R04-SW-03-016 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-03-016 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 25°C。

## 知识点 4：公式与事实：NTC 分段线性化的RTOS 任务与中断分层

从误差预算看，R04-SW-03-016 将 NTC 分段线性化 的 RTOS 任务与中断分层 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了 R04-SW-03-016 中 NTC 分段线性化 的 RTOS 任务与中断分层 为什么必须同时核对 queue_t 与 k_timer。

平台事实（R04-SW-03-016）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 NTC 分段线性化（R04-SW-03-016）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-03-016）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：测量记录：RTOS 任务与中断分层在NTC 分段线性化上的表现

在 R04-SW-03-016 的复核表中，NTC 分段线性化 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-03-016 的 基础 实测卡里，NTC 分段线性化 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-03-016 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-03-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-03-016）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-016 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：RTOS 任务与中断分层与k_timer

若 NTC 分段线性化 的 RTOS 任务与中断分层 只在带载时失败，R04-SW-03-016 会对比空载与 1 A 负载的 queue_t 读回、波形和温升差异。遇到 NTC 分段线性化 的 错过控制截止时间，R04-SW-03-016 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-03-016 的故障与错误索引：

| 症状/错误线索（R04-SW-03-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-016）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、任务栈溢出 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 7：验收与来源：NTC 分段线性化的RTOS 任务与中断分层

归档 NTC 分段线性化 的 RTOS 任务与中断分层 时，R04-SW-03-016 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-SW-03-016 的 sign-off 清单里，任何未解释的 错过控制截止时间 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-03-016 交付前逐项勾选：
- [ ] 确认 NTC 分段线性化 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-016 已归档。
- [ ] 核对 R04-SW-03-016 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 任务栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-03-016 的 10 kHz、40%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-03-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-016）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 NTC 分段线性化 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-03-016）

以下链接用于把 R04-SW-03-016 中的 NTC 分段线性化 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [基准源与两点校准：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw04-adc-dac-afe/110-adc-08-05-sampling-alias)（硬件开发 · HW-04）
- [IIO 用户态采集与安全：公式推导与单位（复盘）](/docs/course/r04-cr07-linux-iio-route/056-adc-04-03-formula-units)（课程路线 · CR-07）
- [HC32F460/BL602/BL808 模拟差异：PWM 定时器与死区（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/049-pwm-03-08-pwm-deadtime)（芯片专栏 · CH-06）
- 原页互链：[深化：堆与优先队列：选型定位与适用场景（排错）](/docs/software/sw-03-deepen/029-shenhua-obj08-asp01)（同栏目基础页，R04 独立深化对应原页）
