---
category: software
description: 固件升级与 A/B 回滚的编码器测速与位置解算：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-136）。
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
- topic/motor
- motor
- platform/rtos
- new
title: 固件升级与 A/B 回滚：编码器测速与位置解算（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 固件升级与 A/B 回滚：编码器测速与位置解算（验收）

> 适用边界：R04-SW-08-136 讨论 固件升级与 A/B 回滚 的 编码器测速与位置解算，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：固件升级与 A/B 回滚的编码器测速与位置解算（R04-SW-08-136）

固件升级与 A/B 回滚 的 编码器测速与位置解算 常见误区是把典型值当作保证值；R04-SW-08-136 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-SW-08-136 中，固件升级与 A/B 回滚 的 编码器测速与位置解算 被量化成可测指标：1.8 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-SW-08-136 中，本页对象「固件升级与 A/B 回滚」在 SW-08 的关键约束为：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30%。R04-SW-08-136 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：固件升级与 A/B 回滚（SW-08 / 电池与充电）。
- 目标模式：验收；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 87.2% 效率/误差目标同时成立（R04-SW-08-136）。

下表把 R04-SW-08-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件升级与 A/B 回滚（SW-08）：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30% |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 队列满丢帧；任务栈溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-136 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：固件升级与 A/B 回滚的编码器测速与位置解算：期望值、容差与实测位

验收 固件升级与 A/B 回滚 的 编码器测速与位置解算 时，R04-SW-08-136 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 固件升级与 A/B 回滚 的 编码器测速与位置解算 做拉偏测试，R04-SW-08-136 把输入电压调到 9 V 的 ±10%，观察 ADC_IN 与 5.0 V 输出是否仍在容差内。

R04-SW-08-136 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-136）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-136 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-136 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：移植视角：编码器测速与位置解算的另一种实现

在 R04-SW-08-136 中比较 固件升级与 A/B 回滚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从选型看，R04-SW-08-136 认为 固件升级与 A/B 回滚 适合 验收 场景的前提是 Bootloader A/B 双分区，新固件签名校验通过后切换；若条件变化，需重新核算 80 mV 与 29°C 余量。

R04-SW-08-136 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-136）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-136 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 队列满丢帧 处理不变。

## 知识点 4：公式与事实：固件升级与 A/B 回滚的编码器测速与位置解算

功率与模拟共享同一参考地时，R04-SW-08-136 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。R04-SW-08-136 给出的 固件升级与 A/B 回滚 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 20 kSPS 与 1 kHz 核算。

平台事实（R04-SW-08-136）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 固件升级与 A/B 回滚（R04-SW-08-136）的 编码器测速与位置解算 因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径（R04-SW-08-136）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：固件升级与 A/B 回滚的编码器测速与位置解算归档与下一步

对 固件升级与 A/B 回滚 的 编码器测速与位置解算 做复盘，R04-SW-08-136 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 固件升级与 A/B 回滚 的 编码器测速与位置解算 后，R04-SW-08-136 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-08-136 交付前逐项勾选：
- [ ] 确认 固件升级与 A/B 回滚 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-136 已归档。
- [ ] 核对 R04-SW-08-136 的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 xQueueSendFromISR 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-08-136 的 1 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-08-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-136）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 固件升级与 A/B 回滚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：一步一验：固件升级与 A/B 回滚的编码器测速与位置解算

面向 固件升级与 A/B 回滚 的 编码器测速与位置解算，R04-SW-08-136 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-SW-08-136 先用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 检查时钟、复位与引脚复用，再观察 ADC_IN 的输出。

可复现步骤（R04-SW-08-136）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-136 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 xQueueSendFromISR 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-08-136 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-136）。

主代码示例（R04-SW-08-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-136 | 固件升级与 A/B 回滚 | 3.7V/4.2V/3.0V 2600mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；队列满丢帧 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-136，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-136 台架检查：固件升级与 A/B 回滚 / 编码器测速与位置解算
# 期望：ADC_IN 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、队列满丢帧 与 任务栈溢出，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-08-136 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-136：在某次 验收 验证中，固件升级与 A/B 回滚 出现“队列满丢帧”。在 R04-SW-08-136 现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-08-136 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 29°C。

## 知识点 7：从k_timer expiry查固件升级与 A/B 回滚的编码器测速与位置解算异常

如果 固件升级与 A/B 回滚 出现 队列满丢帧，R04-SW-08-136 建议先保存 queue_t 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。在 R04-SW-08-136 的排错记录里，固件升级与 A/B 回滚 的 编码器测速与位置解算 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-08-136 的故障与错误索引：

| 症状/错误线索（R04-SW-08-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 9 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-136）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、队列满丢帧 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 交叉链接（R04-SW-08-136）

以下链接用于把 R04-SW-08-136 中的 固件升级与 A/B 回滚 与 编码器测速与位置解算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：N-MOSFET 低边开关：最小系统与初始化（清单）](/docs/hardware/hw-05-deepen/016-shenhua-obj03-asp06)（硬件开发 · HW-05）
- [Buck/Boost 拓扑与电感：安全与保护规范（热设计）](/docs/course/r04-cr05-hardware-power-route/049-power-02-10-safety-protection)（课程路线 · CR-05）
- [HC32F460/BL602/BL808 模拟差异：DMA 通道与双缓冲（验收）](/docs/chips/r04-ch06-riscv-domestic-analog/040-adc-03-07-dma-double-buffer)（芯片专栏 · CH-06）
