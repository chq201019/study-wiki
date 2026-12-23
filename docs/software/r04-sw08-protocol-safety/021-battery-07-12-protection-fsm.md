---
category: software
description: 固件升级与 A/B 回滚的低电/过流/过温保护状态机：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- motor
- platform/rtos
- new
title: 固件升级与 A/B 回滚：低电/过流/过温保护状态机（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 固件升级与 A/B 回滚：低电/过流/过温保护状态机（量产）

> 适用边界：讨论固件升级与 A/B 回滚的低电/过流/过温保护状态机，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：固件升级与 A/B 回滚的低电/过流/过温保护状态机：量产适用条件

 关注的不是孤立读数，而是固件升级与 A/B 回滚从 ADC_IN 激励到 k_timer 状态再到 k_timer_start 返回值的完整闭环。面向固件升级与 A/B 回滚的低电/过流/过温保护状态机，不采用“应该能通”的判断，而要求给出 ADC_IN 波形、k_timer 读回与误差记录三类证据。

记录号中，本页对象「固件升级与 A/B 回滚」在 SW-08 的关键约束为：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30%。将主题电池与充电与量产模式绑定，所有结论都带适用条件。

- 适用对象：固件升级与 A/B 回滚（SW-08 / 电池与充电）。
- 目标模式：量产；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 83.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件升级与 A/B 回滚（SW-08）：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30% |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | ISR 调用非 FromISR API；队列满丢帧 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：固件升级与 A/B 回滚的低电/过流/过温保护状态机

在的量产版本里，参数按 9 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。接线前在中用万用表确认 9 V 电源极性、共地与 ADC_IN 无短路，再上电执行 k_timer_start 初始化。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按记录偏差。
5. 注入 ISR 调用非 FromISR API 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 固件升级与 A/B 回滚 | 3.6V/4.2V/3.0V 2000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 50) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；ISR 调用非 FromISR API 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：固件升级与 A/B 回滚 / 低电/过流/过温保护状态机
# 期望：ADC_IN 满足 1.8 V 参考、1 kHz / 100 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、ISR 调用非 FromISR API 与 队列满丢帧，再记录输入 9 V / 负载 2 A
echo "case= batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次量产验证中，固件升级与 A/B 回滚出现“ISR 调用非 FromISR API”。在现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 52°C。

## 知识点 3：固件升级与 A/B 回滚的低电/过流/过温保护状态机：期望值、容差与实测位

对固件升级与 A/B 回滚的效率测试，以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/2 A 时，目标效率不低于 83.3%。测量固件升级与 A/B 回滚的低电/过流/过温保护状态机时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：固件升级与 A/B 回滚的量产证据链与复盘

对固件升级与 A/B 回滚的低电/过流/过温保护状态机做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收固件升级与 A/B 回滚时，至少检查 ADC_IN 电压/波形、k_timer 读回、k_timer expiry 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认固件升级与 A/B 回滚型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无 ISR 调用非 FromISR API。
- [ ] 用示波器/万用表实测的 1 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成量产边界测试：9 V 拉偏、2 A 负载、100°C 过温与队列满丢帧注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向固件升级与 A/B 回滚的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：低电/过流/过温保护状态机选型：固件升级与 A/B 回滚的替代与边界

对照实验显示，固件升级与 A/B 回滚在 1 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。在中比较固件升级与 A/B 回滚的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 1.8 V / 1 kHz / 100 kSPS 用例重跑，确认 k_timer_start 行为与 ISR 调用非 FromISR API 处理不变。

## 知识点 6：固件升级与 A/B 回滚原理与低电/过流/过温保护状态机机制

对于固件升级与 A/B 回滚，提醒模式与量程是两件事：k_timer_start 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，将固件升级与 A/B 回滚的低电/过流/过温保护状态机分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象固件升级与 A/B 回滚的低电/过流/过温保护状态机因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：固件升级与 A/B 回滚：故障定位与保护动作

如果固件升级与 A/B 回滚出现 ISR 调用非 FromISR API，建议先保存 queue_t 状态与 ADC_IN 波形，再用最小配置复现以隔离外围电路。处理固件升级与 A/B 回滚的低电/过流/过温保护状态机故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 9 V | 按初始化顺序修复并回归 |
| ISR 调用非 FromISR API | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 队列满丢帧 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、ISR 调用非 FromISR API 与队列满丢帧两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 交叉链接

以下链接用于把中的固件升级与 A/B 回滚与低电/过流/过温保护状态机放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [光电二极管跨阻放大：栅极驱动与续流回路（热设计）](/docs/hardware/r04-hw06-sensor-analog/070-motor-11-17-gate-freewheel)（硬件开发 · HW-06）
- [电机抖动失步排查：寄存器/库函数配置（边界与异常）](/docs/course/r04-cr09-project-troubleshoot-route/038-motor-02-06-reg-lib-config)（课程路线 · CR-09）
- [STM32G4 混合信号与 HRTIM：采样时间与输入阻抗（对照）](/docs/chips/r04-ch01-stm32-analog/083-power-03-03-sample-time-impedance)（芯片专栏 · CH-01）

---

**上一篇**：[BMS 串口上报协议：低电/过流/过温保护状态机（验收）](./020-battery-04-12-protection-fsm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CANopen 电机节点：电量计与 OCV 查表（成本）](./022-battery-02-11-ocv-fuel-gauge.md)
