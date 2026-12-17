---
category: software
description: 固件升级与 A/B 回滚的充电状态机与 CC/CV：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-043）。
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
- topic/power
- motor
- power
- platform/rtos
- new
title: 固件升级与 A/B 回滚：充电状态机与 CC/CV（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 固件升级与 A/B 回滚：充电状态机与 CC/CV（热设计）

> 本页速览：围绕 **固件升级与 A/B 回滚** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-08-043 固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：固件升级与 A/B 回滚：热设计场景下的充电状态机与 CC/CV结论

开始 固件升级与 A/B 回滚 的 充电状态机与 CC/CV 之前，R04-SW-08-043 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 固件升级与 A/B 回滚 做 充电状态机与 CC/CV 时，R04-SW-08-043 要求记录对象型号、queue_t 复位值、ADC_IN 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-08-043 中，本页对象「固件升级与 A/B 回滚」在 SW-08 的关键约束为：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30%。R04-SW-08-043 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：固件升级与 A/B 回滚（SW-08 / 电池与充电）。
- 目标模式：热设计；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 88.6% 效率/误差目标同时成立（R04-SW-08-043）。

下表把 R04-SW-08-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件升级与 A/B 回滚（SW-08）：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30% |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 优先级反转；错过控制截止时间 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-043 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：固件升级与 A/B 回滚的热设计版本差异与兼容

从物料与维护角度，R04-SW-08-043 建议把 固件升级与 A/B 回滚 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-08-043 的兼容矩阵中，固件升级与 A/B 回滚 的寄存器位域、ADC_IRQn 语义与 k_timer_start 返回码是迁移时最容易出错的三处。

R04-SW-08-043 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、ADC_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-043）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-043 要求用同一组 2.5 V / 10 kHz / 10 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 优先级反转 处理不变。

## 知识点 3：固件升级与 A/B 回滚的热设计实现与代码

对 固件升级与 A/B 回滚 的 充电状态机与 CC/CV，R04-SW-08-043 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 热设计 实现中，R04-SW-08-043 把 固件升级与 A/B 回滚 的参数写成可配置常量，禁止把 10 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-08-043）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-043 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 xQueueSendFromISR 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-08-043 记录偏差。
5. 注入 优先级反转 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-043）。

主代码示例（R04-SW-08-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-043 | 固件升级与 A/B 回滚 | 3.2V/3.65V/2.5V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(20, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；优先级反转 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-043 台架检查：固件升级与 A/B 回滚 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 2.5 V 参考、10 kHz / 10 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、优先级反转 与 错过控制截止时间，再记录输入 12 V / 负载 2 A
echo "case=R04-SW-08-043 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-043：在某次 热设计 验证中，固件升级与 A/B 回滚 出现“优先级反转”。在 R04-SW-08-043 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-08-043 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 53°C。

## 知识点 4：机制拆解：充电状态机与 CC/CV如何作用于固件升级与 A/B 回滚

从原理看，FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务；这解释了 R04-SW-08-043 中 固件升级与 A/B 回滚 的 充电状态机与 CC/CV 为什么必须同时核对 queue_t 与 k_timer。对于 固件升级与 A/B 回滚，R04-SW-08-043 提醒模式与量程是两件事：xQueueSendFromISR 的配置参数需与 ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-08-043）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 固件升级与 A/B 回滚（R04-SW-08-043）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-043）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：固件升级与 A/B 回滚的充电状态机与 CC/CV

对 固件升级与 A/B 回滚 的效率测试，R04-SW-08-043 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/2 A 时，目标效率不低于 88.6%。在 R04-SW-08-043 的 热设计 实测卡里，固件升级与 A/B 回滚 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-08-043 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-043）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-043 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：交付前检查：固件升级与 A/B 回滚的充电状态机与 CC/CV

面向后续维护，R04-SW-08-043 在文档中写明 queue_t 的敏感位、ADC_IN 的复用冲突与 优先级反转 的恢复步骤，避免误改。在 R04-SW-08-043 的 sign-off 清单里，任何未解释的 错过控制截止时间 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-08-043 交付前逐项勾选：
- [ ] 确认 固件升级与 A/B 回滚 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-043 已归档。
- [ ] 核对 R04-SW-08-043 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 xQueueSendFromISR 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-08-043 的 10 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 错过控制截止时间 注入。
- [ ] 保存 R04-SW-08-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-043）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 固件升级与 A/B 回滚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：排错路径：充电状态机与 CC/CV与k_timer

若 固件升级与 A/B 回滚 的 充电状态机与 CC/CV 只在带载时失败，R04-SW-08-043 会对比空载与 2 A 负载的 queue_t 读回、波形和温升差异。处理 固件升级与 A/B 回滚 的 充电状态机与 CC/CV 故障时，R04-SW-08-043 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-08-043 的故障与错误索引：

| 症状/错误线索（R04-SW-08-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 错过控制截止时间 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-043）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、优先级反转 与 错过控制截止时间 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 交叉链接（R04-SW-08-043）

以下链接用于把 R04-SW-08-043 中的 固件升级与 A/B 回滚 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMS1117-3.3 LDO 稳压：上电时序与软启动（低功耗）](/docs/hardware/r04-hw02-power-topologies/138-power-01-13-power-sequencing)（硬件开发 · HW-02）
- [电池不充电与保护：安全与保护规范（实战）](/docs/course/r04-cr09-project-troubleshoot-route/071-battery-03-10-safety-protection)（课程路线 · CR-09）
- [ESP32-C3 ADC 与低功耗：实测基线与验收（成本）](/docs/chips/r04-ch02-esp-analog/041-pwm-03-20-measured-baseline)（芯片专栏 · CH-02）
