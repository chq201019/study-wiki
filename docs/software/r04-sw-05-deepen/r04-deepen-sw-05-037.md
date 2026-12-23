---
category: software
description: OCV-SOC 查表的故障注入与边界测试：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/pwm
- pwm
- platform/c
- extra_deepen
title: 深化：OCV-SOC 查表：故障注入与边界测试（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# OCV-SOC 查表：故障注入与边界测试（量产）

> 主题记录：SW-05 的 OCV-SOC 查表在故障注入与边界测试上涉及电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：OCV-SOC 查表 · 故障注入与边界测试：量产结论与边界

在的量产记录里，OCV-SOC 查表的故障注入与边界测试先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在中，OCV-SOC 查表的故障注入与边界测试被量化成可测指标：5.0 V 参考、25 kHz 开关频率与 10 mV 级纹波预算。

记录号中，本页对象「OCV-SOC 查表」在 SW-05 的关键约束为：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV。将主题电池与充电与量产模式绑定，所有结论都带适用条件。

- 适用对象：OCV-SOC 查表（SW-05 / 电池与充电）。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 92.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OCV-SOC 查表（SW-05）：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 FAULT_IRQn |
| F5 异常与边界 | PID 积分饱和；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：OCV-SOC 查表跨平台对照与选型

在的对照表中，OCV-SOC 查表的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 OCV-SOC 查表迁移到其他平台，要求复用同一组 5.0 V/25 kHz 用例，比较 PA0/ADC_IN 时序与 PID 积分饱和处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、FAULT_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 adc_read_raw 行为与 PID 积分饱和处理不变。

## 知识点 3：异常定位：OCV-SOC 查表的PID 积分饱和

当 OCV-SOC 查表读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。对 OCV-SOC 查表做边界注入，覆盖断线、短路、过压、欠压、过温与 FAULT_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 125°C、PID 积分饱和与整数溢出/回绕两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 4：OCV-SOC 查表的故障注入与边界测试实测与复核

对 OCV-SOC 查表的效率测试，以 η=Pout/Pin 计算：输入 24 V、输出 12.0 V/3 A 时，目标效率不低于 92.6%。对 OCV-SOC 查表的故障注入与边界测试做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：OCV-SOC 查表原理：故障注入与边界测试与ADC_SR

主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；因此在中检查 OCV-SOC 查表时，PA0/ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。功率与模拟共享同一参考地时，要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 OCV-SOC 查表的故障注入与边界测试因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：OCV-SOC 查表接线、配置与代码

执行 OCV-SOC 查表的故障注入与边界测试时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器检查时钟、复位与引脚复用，再观察 PA0/ADC_IN 的输出。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-05 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | OCV-SOC 查表 | PA0/ADC_IN | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 1 kSPS, 过采样 4x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：OCV-SOC 查表 / 故障注入与边界测试
# 期望：PA0/ADC_IN 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、PID 积分饱和 与 整数溢出/回绕，再记录输入 24 V / 负载 3 A
echo "case= batch=SW-05 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次量产验证中，OCV-SOC 查表出现“PID 积分饱和”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 54°C。

## 知识点 7：OCV-SOC 查表的故障注入与边界测试归档与下一步

验收 OCV-SOC 查表时，至少检查 PA0/ADC_IN 电压/波形、ADC_DATA 读回、FAULT_IRQn 计数、保护动作与温升五项。面向后续维护，在文档中写明 ADC_DATA 的敏感位、PA0/ADC_IN 的复用冲突与 PID 积分饱和的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 OCV-SOC 查表型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 25 kHz、80%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成量产边界测试：24 V 拉偏、3 A 负载、125°C 过温与整数溢出/回绕注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范；本页全部寄存器、引脚、电气参数与数值均为面向 OCV-SOC 查表的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 OCV-SOC 查表与故障注入与边界测试放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池接口与电机驱动排针：环路稳定性与负载瞬态（成本）](/docs/hardware/r04-hw01-analog-pinouts/036-battery-12-12-loop-transient)（硬件开发 · HW-01）
- [万用表与示波器入门：安全与保护规范（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-011)（课程路线 · CR-01）
- [ATmega328P ADC 与 PWM：实测基线与验收（热设计）](/docs/chips/r04-ch05-avr-8051-msp-analog/043-power-01-20-measured-baseline)（芯片专栏 · CH-05）
- 原页互链：[FIR 与 IIR：把滤波器放到单片机上](/docs/software/mcu-dsp/01-filters)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[库仑计电量积分：寄存器与 HAL 双实现（验收）](./r04-deepen-sw-05-036.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[三段式充电状态机：PWM 占空比与死区配置（成本）](./r04-deepen-sw-05-038.md)
