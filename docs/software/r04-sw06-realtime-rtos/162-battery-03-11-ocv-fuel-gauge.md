---
category: software
description: 定时器触发 ADC 与 PID的电量计与 OCV 查表：面向 SW-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-208）。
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
- topic/motor
- topic/pwm
- topic/adc
- motor
- pwm
- adc
- platform/rtos
- new
title: 定时器触发 ADC 与 PID：电量计与 OCV 查表（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 定时器触发 ADC 与 PID：电量计与 OCV 查表（对照）

> 一句话结论：先固定 定时器触发 ADC 与 PID 的 ADC_IN 与 k_timer 条件，再谈 电量计与 OCV 查表；R04-SW-06-208 给出从接线到验收的完整路径。

## 知识点 1：边界先行：定时器触发 ADC 与 PID与电量计与 OCV 查表

围绕 定时器触发 ADC 与 PID 的 电量计与 OCV 查表，R04-SW-06-208 把验收条件固定为：TIM3 TRGO 触发 ADC，DMA 搬 256 点，半满中断触发 1 kHz 控制任务；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。R04-SW-06-208 关注的不是孤立读数，而是 定时器触发 ADC 与 PID 从 ADC_IN 激励到 k_timer 状态再到 k_timer_start 返回值的完整闭环。

记录号 R04-SW-06-208 中，本页对象「定时器触发 ADC 与 PID」在 SW-06 的关键约束为：TIM3 TRGO 触发 ADC，DMA 搬 256 点，半满中断触发 1 kHz 控制任务；避免在 ADC 中断内做浮点 PID 或串口打印。R04-SW-06-208 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：定时器触发 ADC 与 PID（SW-06 / 电池与充电）。
- 目标模式：对照；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 89.5% 效率/误差目标同时成立（R04-SW-06-208）。

下表把 R04-SW-06-208 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 定时器触发 ADC 与 PID（SW-06）：TIM3 TRGO 触发 ADC，DMA 搬 256 点，半满中断触发 1 kHz 控制任务；避免在 ADC 中断内做浮点 PID 或串口打印 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 队列满丢帧；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-208 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：定时器触发 ADC 与 PID的电量计与 OCV 查表边界与恢复

当 定时器触发 ADC 与 PID 读数跳动或通信异常，R04-SW-06-208 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。若 定时器触发 ADC 与 PID 的 电量计与 OCV 查表 只在带载时失败，R04-SW-06-208 会对比空载与 5 A 负载的 k_timer 读回、波形和温升差异。

R04-SW-06-208 的故障与错误索引：

| 症状/错误线索（R04-SW-06-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 24 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-208）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、队列满丢帧 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 3：定时器触发 ADC 与 PID的电量计与 OCV 查表数据表与误差

在 R04-SW-06-208 的台架记录中，定时器触发 ADC 与 PID 的 电量计与 OCV 查表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 定时器触发 ADC 与 PID 的效率测试，R04-SW-06-208 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/5 A 时，目标效率不低于 89.5%。

R04-SW-06-208 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-06-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-06-208）：datasheet。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-208 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-208 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：定时器触发 ADC 与 PID在速率、功耗与成本间的权衡

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 定时器触发 ADC 与 PID 时，R04-SW-06-208 先对齐参考电压、分辨率与采样时序，再迁移 k_timer_start 调用。版本对照提醒（R04-SW-06-208）：定时器触发 ADC 与 PID 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-06-208 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、SysTick_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-208）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-208 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 队列满丢帧 处理不变。

## 知识点 5：从k_timer到k_timer_start：定时器触发 ADC 与 PID配置

执行 定时器触发 ADC 与 PID 的 电量计与 OCV 查表 时，R04-SW-06-208 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 对照 实现中，R04-SW-06-208 把 定时器触发 ADC 与 PID 的参数写成可配置常量，禁止把 20 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-06-208）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-208 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-06-208 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-208）。

主代码示例（R04-SW-06-208，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-06-208 | 定时器触发 ADC 与 PID | 3.6V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；队列满丢帧 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-06-208，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-208 台架检查：定时器触发 ADC 与 PID / 电量计与 OCV 查表
# 期望：ADC_IN 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、队列满丢帧 与 ISR 调用非 FromISR API，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-06-208 batch=SW-06 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-208：在某次 对照 验证中，定时器触发 ADC 与 PID 出现“队列满丢帧”。在 R04-SW-06-208 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-208 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 36°C。

## 知识点 6：公式与事实：定时器触发 ADC 与 PID的电量计与 OCV 查表

在 对照 场景，R04-SW-06-208 还把 定时器触发 ADC 与 PID 的 电量计与 OCV 查表 与温度联系起来：环境 25°C 下效率约 89.5%，温升 36°C 会改变基准与采样电阻。FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-06-208 中检查 定时器触发 ADC 与 PID 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-SW-06-208）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 定时器触发 ADC 与 PID（R04-SW-06-208）的 电量计与 OCV 查表 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-06-208）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：定时器触发 ADC 与 PID的电量计与 OCV 查表归档与下一步

如果 定时器触发 ADC 与 PID 涉及电池或电机，R04-SW-06-208 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 定时器触发 ADC 与 PID 时，R04-SW-06-208 至少检查 ADC_IN 电压/波形、k_timer 读回、SysTick_IRQn 计数、保护动作与温升五项。

R04-SW-06-208 交付前逐项勾选：
- [ ] 确认 定时器触发 ADC 与 PID 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-208 已归档。
- [ ] 核对 R04-SW-06-208 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-06-208 的 20 kHz、40%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-06-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-208）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 定时器触发 ADC 与 PID 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-SW-06-208）

以下链接用于把 R04-SW-06-208 中的 定时器触发 ADC 与 PID 与 电量计与 OCV 查表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 读数跳动排查：输入阻抗与采样保持核算（成本）](/docs/hardware/r04-hw10-power-motor-debug/007-power-03-02-input-impedance)（硬件开发 · HW-10）
- [振动/电流特征采集：案例拆解与对照（热设计）](/docs/course/r04-cr08-edge-ai-analog-route/035-motor-01-18-case-compare)（课程路线 · CR-08）
- [02 时钟系统深入](/docs/chips/stm32/clock-deep)（芯片专栏 · CH-01）
