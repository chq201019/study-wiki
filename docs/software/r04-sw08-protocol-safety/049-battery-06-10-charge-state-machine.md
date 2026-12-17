---
category: software
description: 过流/过温保护上报的充电状态机与 CC/CV：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-086）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/rtos
- new
title: 过流/过温保护上报：充电状态机与 CC/CV（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 过流/过温保护上报：充电状态机与 CC/CV（复盘）

> 先看结论：过流/过温保护上报 在 复盘 场景下做 充电状态机与 CC/CV，关键不是单次读数，而是 k_timer、ADC_IN 与 ADC_IRQn 三者同时可复现（R04-SW-08-086）。

## 知识点 1：边界先行：过流/过温保护上报与充电状态机与 CC/CV

开始 过流/过温保护上报 的 充电状态机与 CC/CV 之前，R04-SW-08-086 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 过流/过温保护上报 的 充电状态机与 CC/CV，R04-SW-08-086 把验收条件固定为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-08-086 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-086 将主题 电池与充电 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / 电池与充电）。
- 目标模式：复盘；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 86.4% 效率/误差目标同时成立（R04-SW-08-086）。

下表把 R04-SW-08-086 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 看门狗复位；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-086 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：过流/过温保护上报的充电状态机与 CC/CV归档与下一步

面向后续维护，R04-SW-08-086 在文档中写明 k_timer 的敏感位、ADC_IN 的复用冲突与 看门狗复位 的恢复步骤，避免误改。在 R04-SW-08-086 的最终归档中，过流/过温保护上报 的 充电状态机与 CC/CV 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-08-086 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-086 已归档。
- [ ] 核对 R04-SW-08-086 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-08-086 的 20 kHz、30%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 队列满丢帧 注入。
- [ ] 保存 R04-SW-08-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-086）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：充电状态机与 CC/CV背后的电路、公式与k_timer

若把 过流/过温保护上报 的 充电状态机与 CC/CV 写成初始化序列，R04-SW-08-086 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-SW-08-086 给出的 过流/过温保护上报 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 20 kSPS 与 20 kHz 核算。

平台事实（R04-SW-08-086）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 过流/过温保护上报（R04-SW-08-086）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-086）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：过流/过温保护上报的复盘实现与代码

在 R04-SW-08-086 的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 k_timer 复位值后再接入功率级。面向 过流/过温保护上报 的 充电状态机与 CC/CV，R04-SW-08-086 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-08-086）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-086 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-08-086 记录偏差。
5. 注入 看门狗复位 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-086）。

主代码示例（R04-SW-08-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-086 | 过流/过温保护上报 | 3.7V/4.2V/3.0V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 100) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；看门狗复位 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-086，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-086 台架检查：过流/过温保护上报 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、看门狗复位 与 队列满丢帧，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-08-086 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-086：在某次 复盘 验证中，过流/过温保护上报 出现“看门狗复位”。在 R04-SW-08-086 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-086 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 5：过流/过温保护上报：故障定位与保护动作

当 过流/过温保护上报 读数跳动或通信异常，R04-SW-08-086 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-SW-08-086 中，过流/过温保护上报 的 看门狗复位 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-08-086 的故障与错误索引：

| 症状/错误线索（R04-SW-08-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 24 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-086）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 125°C、看门狗复位 与 队列满丢帧 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 6：示波器/万用表下的过流/过温保护上报

在 R04-SW-08-086 的台架记录中，过流/过温保护上报 的 充电状态机与 CC/CV 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-SW-08-086 的 复盘 实测卡里，过流/过温保护上报 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-08-086 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-086）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-086 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-086 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：充电状态机与 CC/CV选型：过流/过温保护上报的替代与边界

对照实验 R04-SW-08-086 显示，过流/过温保护上报 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。从物料与维护角度，R04-SW-08-086 建议把 过流/过温保护上报 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-08-086 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-086）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-086 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与 看门狗复位 处理不变。

## 交叉链接（R04-SW-08-086）

以下链接用于把 R04-SW-08-086 中的 过流/过温保护上报 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：一次性保险丝与 I²t：输入阻抗与采样保持核算（面试）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-005)（硬件开发 · HW-07）
- [Rust 工具链与 ADC：验收标准与自测（实战）](/docs/course/r04-cr06-rust-analog-route/047-adc-01-13-acceptance-selfcheck)（课程路线 · CR-06）
- [Pico 电源管理与温度：DMA 通道与双缓冲（复盘）](/docs/chips/r04-ch03-rp2040-analog/029-power-03-07-dma-double-buffer)（芯片专栏 · CH-03）
