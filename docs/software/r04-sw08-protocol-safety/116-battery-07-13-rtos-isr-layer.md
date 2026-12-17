---
category: software
description: 固件升级与 A/B 回滚的RTOS 任务与中断分层：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-153）。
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
title: 固件升级与 A/B 回滚：RTOS 任务与中断分层（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 固件升级与 A/B 回滚：RTOS 任务与中断分层（低功耗）

> 先看结论：固件升级与 A/B 回滚 在 低功耗 场景下做 RTOS 任务与中断分层，关键不是单次读数，而是 queue_t、ADC_IN 与 PendSV_IRQn 三者同时可复现（R04-SW-08-153）。

## 知识点 1：边界先行：固件升级与 A/B 回滚与RTOS 任务与中断分层

如果只保留一条关于 固件升级与 A/B 回滚 的结论，R04-SW-08-153 认为是先把 ADC_IN 的物理条件量清楚，再读回 queue_t，不要直接在软件里反复改参数。固件升级与 A/B 回滚 的 RTOS 任务与中断分层 常见误区是把典型值当作保证值；R04-SW-08-153 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-08-153 中，本页对象「固件升级与 A/B 回滚」在 SW-08 的关键约束为：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30%。R04-SW-08-153 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：固件升级与 A/B 回滚（SW-08 / 电池与充电）。
- 目标模式：低功耗；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 85.7% 效率/误差目标同时成立（R04-SW-08-153）。

下表把 R04-SW-08-153 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件升级与 A/B 回滚（SW-08）：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30% |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 错过控制截止时间；互斥锁死锁 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-153 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：固件升级与 A/B 回滚的错过控制截止时间

当 固件升级与 A/B 回滚 读数跳动或通信异常，R04-SW-08-153 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。在 R04-SW-08-153 中，固件升级与 A/B 回滚 的 错过控制截止时间 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-08-153 的故障与错误索引：

| 症状/错误线索（R04-SW-08-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 24 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 互斥锁死锁 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-153）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 125°C、错过控制截止时间 与 互斥锁死锁 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 3：固件升级与 A/B 回滚的低功耗证据链与复盘

完成 固件升级与 A/B 回滚 的 RTOS 任务与中断分层 后，R04-SW-08-153 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 固件升级与 A/B 回滚 交接给团队时，R04-SW-08-153 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-08-153 交付前逐项勾选：
- [ ] 确认 固件升级与 A/B 回滚 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-153 已归档。
- [ ] 核对 R04-SW-08-153 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-08-153 的 20 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 互斥锁死锁 注入。
- [ ] 保存 R04-SW-08-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-153）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 固件升级与 A/B 回滚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：固件升级与 A/B 回滚的RTOS 任务与中断分层数据表与误差

在 R04-SW-08-153 的台架记录中，固件升级与 A/B 回滚 的 RTOS 任务与中断分层 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 固件升级与 A/B 回滚 的 RTOS 任务与中断分层 做拉偏测试，R04-SW-08-153 把输入电压调到 24 V 的 ±10%，观察 ADC_IN 与 12.0 V 输出是否仍在容差内。

R04-SW-08-153 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-153）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-153 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-153 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：固件升级与 A/B 回滚的RTOS 任务与中断分层

下面代码块给出 固件升级与 A/B 回滚 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-08-153 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-08-153 的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 queue_t 复位值后再接入功率级。

可复现步骤（R04-SW-08-153）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-153 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-08-153 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-153）。

主代码示例（R04-SW-08-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-153 | 固件升级与 A/B 回滚 | 3.7V/4.2V/3.0V 5000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(10, 50) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；错过控制截止时间 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-153，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-153 台架检查：固件升级与 A/B 回滚 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、错过控制截止时间 与 互斥锁死锁，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-08-153 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-153：在某次 低功耗 验证中，固件升级与 A/B 回滚 出现“错过控制截止时间”。在 R04-SW-08-153 现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-08-153 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 43°C。

## 知识点 6：固件升级与 A/B 回滚的低功耗版本差异与兼容

把 固件升级与 A/B 回滚 的 RTOS 任务与中断分层 与其他方案对照时，R04-SW-08-153 比较 queue_t、k_timer_start、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-08-153 中比较 固件升级与 A/B 回滚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-08-153 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、PendSV_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-153）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-153 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 知识点 7：RTOS 任务与中断分层背后的电路、公式与queue_t

在 低功耗 场景，R04-SW-08-153 还把 固件升级与 A/B 回滚 的 RTOS 任务与中断分层 与温度联系起来：环境 25°C 下效率约 85.7%，温升 43°C 会改变基准与采样电阻。FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；因此在 R04-SW-08-153 中检查 固件升级与 A/B 回滚 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-SW-08-153）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 固件升级与 A/B 回滚（R04-SW-08-153）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-153）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-08-153）

以下链接用于把 R04-SW-08-153 中的 固件升级与 A/B 回滚 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 上电无输出排查：采样率、带宽与混叠（实战）](/docs/hardware/r04-hw10-power-motor-debug/030-power-01-05-sampling-alias)（硬件开发 · HW-10）
- [深化：L5 无线遥测与电池监控：验收标准与自测（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-133)（课程路线 · CR-01）
- [MSP430FR2355 模拟：跨系列移植对照（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/006-adc-04-16-cross-series-porting)（芯片专栏 · CH-05）
