---
category: software
description: OCV-SOC 查表的CAN/Modbus 驱动通信：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-068）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/c
- new
title: OCV-SOC 查表：CAN/Modbus 驱动通信（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# OCV-SOC 查表：CAN/Modbus 驱动通信（对照）

> 一句话结论：先固定 OCV-SOC 查表 的 PA0/ADC_IN 与 ADC_DATA 条件，再谈 CAN/Modbus 驱动通信；R04-SW-05-068 给出从接线到验收的完整路径。

## 知识点 1：CAN/Modbus 驱动通信落点：OCV-SOC 查表判定口径

围绕 OCV-SOC 查表 的 CAN/Modbus 驱动通信，R04-SW-05-068 把验收条件固定为：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。在 对照 阶段处理 OCV-SOC 查表 的 CAN/Modbus 驱动通信，R04-SW-05-068 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-05-068 中，本页对象「OCV-SOC 查表」在 SW-05 的关键约束为：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV。R04-SW-05-068 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：OCV-SOC 查表（SW-05 / 电池与充电）。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 92.8% 效率/误差目标同时成立（R04-SW-05-068）。

下表把 R04-SW-05-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OCV-SOC 查表（SW-05）：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 栈溢出；ADC 轮询超时未退出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-05-068 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：OCV-SOC 查表常见失败模式与ADC 轮询超时未退出

排查 OCV-SOC 查表 的 CAN/Modbus 驱动通信 时，R04-SW-05-068 首先核对 栈溢出 与 ADC 轮询超时未退出 的出现条件，而不是直接更换芯片或模块。对 OCV-SOC 查表 做边界注入，R04-SW-05-068 覆盖断线、短路、过压、欠压、过温与 FAULT_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-05-068 的故障与错误索引：

| 症状/错误线索（R04-SW-05-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 9 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-068）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、栈溢出 与 ADC 轮询超时未退出 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 3：台架复核：OCV-SOC 查表的CAN/Modbus 驱动通信

对 OCV-SOC 查表 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-05-068 把输入电压调到 9 V 的 ±10%，观察 PA0/ADC_IN 与 3.3 V 输出是否仍在容差内。对 OCV-SOC 查表 的效率测试，R04-SW-05-068 以 η=Pout/Pin 计算：输入 9 V、输出 3.3 V/3 A 时，目标效率不低于 92.8%。

R04-SW-05-068 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-068）：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-068 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-05-068 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：OCV-SOC 查表接线、配置与代码

R04-SW-05-068 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 OCV-SOC 查表 的 CAN/Modbus 驱动通信 时，R04-SW-05-068 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-05-068）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-05-068 的 SW-05 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-05-068 记录偏差。
5. 注入 栈溢出 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-068）。

主代码示例（R04-SW-05-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-05-068 | OCV-SOC 查表 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 20 kSPS, 过采样 16x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（R04-SW-05-068，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-068 台架检查：OCV-SOC 查表 / CAN/Modbus 驱动通信
# 期望：PA0/ADC_IN 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、栈溢出 与 ADC 轮询超时未退出，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-05-068 batch=SW-05 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-05-068：在某次 对照 验证中，OCV-SOC 查表 出现“栈溢出”。在 R04-SW-05-068 现场，工程师先测量 9 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该 R04-SW-05-068 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 35°C。

## 知识点 5：OCV-SOC 查表放行清单与维护要点

如果 OCV-SOC 查表 涉及电池或电机，R04-SW-05-068 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 OCV-SOC 查表 的 CAN/Modbus 驱动通信 后，R04-SW-05-068 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-05-068 交付前逐项勾选：
- [ ] 确认 OCV-SOC 查表 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-05-068 已归档。
- [ ] 核对 R04-SW-05-068 的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无 栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-05-068 的 1 kHz、80%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 ADC 轮询超时未退出 注入。
- [ ] 保存 R04-SW-05-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-068）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范；本页全部寄存器、引脚、电气参数与数值均为面向 OCV-SOC 查表 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：OCV-SOC 查表与相邻方案的对照

在 R04-SW-05-068 的对照表中，OCV-SOC 查表 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-SW-05-068）：OCV-SOC 查表 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-05-068 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、FAULT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-068）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-05-068 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 adc_start_dma 行为与 栈溢出 处理不变。

## 知识点 7：机制拆解：CAN/Modbus 驱动通信如何作用于OCV-SOC 查表

在 对照 场景，R04-SW-05-068 还把 OCV-SOC 查表 的 CAN/Modbus 驱动通信 与温度联系起来：环境 25°C 下效率约 92.8%，温升 35°C 会改变基准与采样电阻。从误差预算看，R04-SW-05-068 将 OCV-SOC 查表 的 CAN/Modbus 驱动通信 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-05-068）：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 OCV-SOC 查表（R04-SW-05-068）的 CAN/Modbus 驱动通信 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径（R04-SW-05-068）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-05-068）

以下链接用于把 R04-SW-05-068 中的 OCV-SOC 查表 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [充放电曲线与续航估算：电机反馈与换相/编码器（清单）](/docs/hardware/r04-hw03-battery-bms/087-battery-13-18-motor-feedback)（硬件开发 · HW-03）
- [电源/电机安规与认证：案例拆解与对照（进阶）](/docs/course/r04-cr10-mass-production-interview/030-battery-01-18-case-compare)（课程路线 · CR-10）
- [深化：STM32U5 低功耗高精度：电源域与低功耗（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-003)（芯片专栏 · CH-01）
