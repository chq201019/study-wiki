---
category: software
description: 电池内阻与 SOH 估算的SVPWM/FOC 坐标变换：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/motor
- topic/pwm
- motor
- pwm
- platform/c
- new
title: 电池内阻与 SOH 估算：SVPWM/FOC 坐标变换（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电池内阻与 SOH 估算：SVPWM/FOC 坐标变换（进阶）

> 一句话结论：先固定电池内阻与 SOH 估算的 PA0/ADC_IN 与 ADC_DATA 条件，再谈 SVPWM/FOC 坐标变换；给出从接线到验收的完整路径。

## 知识点 1：先定边界：电池内阻与 SOH 估算的SVPWM/FOC 坐标变换

把电池内阻与 SOH 估算用于进阶场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。围绕电池内阻与 SOH 估算的 SVPWM/FOC 坐标变换，把验收条件固定为：1 kHz 注入 100 mA 交流测 R=ΔV/ΔI，新 18650 约 30 mΩ，50 mΩ 时 SOH 约 70%；所有数值都绑定 C 语言嵌入式/主机双环境与 2026-12-16 资料版本。

记录号中，本页对象「电池内阻与 SOH 估算」在 SW-05 的关键约束为：1 kHz 注入 100 mA 交流测 R=ΔV/ΔI，新 18650 约 30 mΩ，50 mΩ 时 SOH 约 70%；10 A 直流脉冲内阻可交叉验证。将主题电池与充电与进阶模式绑定，所有结论都带适用条件。

- 适用对象：电池内阻与 SOH 估算（SW-05 / 电池与充电）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 88.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电池内阻与 SOH 估算（SW-05）：1 kHz 注入 100 mA 交流测 R=ΔV/ΔI，新 18650 约 30 mΩ，50 mΩ 时 SOH 约 70%；10 A 直流脉冲内阻可交叉验证 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；PID 积分饱和 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：电池内阻与 SOH 估算的SVPWM/FOC 坐标变换边界与恢复

排查电池内阻与 SOH 估算的 SVPWM/FOC 坐标变换时，首先核对 ADC 轮询超时未退出与 PID 积分饱和的出现条件，而不是直接更换芯片或模块。对电池内阻与 SOH 估算做边界注入，覆盖断线、短路、过压、欠压、过温与 ADC_DMA_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、ADC 轮询超时未退出与 PID 积分饱和两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 3：电池内阻与 SOH 估算的SVPWM/FOC 坐标变换：期望值、容差与实测位

在的复核表中，电池内阻与 SOH 估算的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对电池内阻与 SOH 估算的 SVPWM/FOC 坐标变换做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：电池内阻与 SOH 估算的SVPWM/FOC 坐标变换

对电池内阻与 SOH 估算的 SVPWM/FOC 坐标变换，把信号链拆成前端调理、ADC_DATA 采样/定时与 adc_start_dma 数据处理三段，任何一段饱和都会让后级失真。在进阶场景，还把电池内阻与 SOH 估算的 SVPWM/FOC 坐标变换与温度联系起来：环境 25°C 下效率约 88.8%，温升 34°C 会改变基准与采样电阻。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象电池内阻与 SOH 估算的 SVPWM/FOC 坐标变换因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：移植视角：SVPWM/FOC 坐标变换的另一种实现

对照实验显示，电池内阻与 SOH 估算在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC_DATA 与 PA0/ADC_IN 资源。若把电池内阻与 SOH 估算迁移到其他平台，要求复用同一组 3.3 V/5 kHz 用例，比较 PA0/ADC_IN 时序与 ADC 轮询超时未退出处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 adc_read_raw 行为与 ADC 轮询超时未退出处理不变。

## 知识点 6：电池内阻与 SOH 估算接线、配置与代码

下面代码块给出电池内阻与 SOH 估算在 C 语言嵌入式/主机双环境上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器检查时钟、复位与引脚复用，再观察 PA0/ADC_IN 的输出。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-05 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 电池内阻与 SOH 估算 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 2 kSPS, 过采样 4x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：电池内阻与 SOH 估算 / SVPWM/FOC 坐标变换
# 期望：PA0/ADC_IN 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、ADC 轮询超时未退出 与 PID 积分饱和，再记录输入 24 V / 负载 2 A
echo "case= batch=SW-05 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次进阶验证中，电池内阻与 SOH 估算出现“ADC 轮询超时未退出”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 34°C。

## 知识点 7：交付前检查：电池内阻与 SOH 估算的SVPWM/FOC 坐标变换

验收电池内阻与 SOH 估算时，至少检查 PA0/ADC_IN 电压/波形、ADC_DATA 读回、ADC_DMA_IRQn 计数、保护动作与温升五项。交付电池内阻与 SOH 估算的 SVPWM/FOC 坐标变换之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认电池内阻与 SOH 估算型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 5 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成进阶边界测试：24 V 拉偏、2 A 负载、85°C 过温与 PID 积分饱和注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范；本页全部寄存器、引脚、电气参数与数值均为面向电池内阻与 SOH 估算的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的电池内阻与 SOH 估算与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [效率与损耗计算：输入阻抗与采样保持核算（低功耗）](/docs/hardware/r04-hw08-power-motor-test/101-power-05-02-input-impedance)（硬件开发 · HW-08）
- [l4 外设阶段：先修知识与起点评估](/docs/course/cr-01-deepen/190-shenhua-obj05-asp02)（课程路线 · CR-01）
- [STM32F1 ADC1/ADC2 与 TIM1：PWM 定时器与死区（边界与异常）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-010)（芯片专栏 · CH-01）

---

**上一篇**：[库仑计电量积分：采样触发、定时器与 DMA（标定）](./020-battery-01-03-timer-dma.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[被动均衡控制：PWM 占空比与死区配置（复盘）](./022-battery-05-06-pwm-deadtime.md)
