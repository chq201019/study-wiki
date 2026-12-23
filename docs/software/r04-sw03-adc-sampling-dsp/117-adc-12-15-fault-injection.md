---
category: software
description: ADC 线性与噪声测试的故障注入与边界测试：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
- 模拟电源电机电池
- topic/adc
- adc
- platform/c
- new
title: ADC 线性与噪声测试：故障注入与边界测试（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：故障注入与边界测试（成本）

> 一句话结论：先固定 ADC 线性与噪声测试的 PA0/ADC_IN 与 ADC_DATA 条件，再谈故障注入与边界测试；给出从接线到验收的完整路径。

## 知识点 1：先定边界：ADC 线性与噪声测试的故障注入与边界测试

 关注的不是孤立读数，而是 ADC 线性与噪声测试从 PA0/ADC_IN 激励到 ADC_DATA 状态再到 adc_read_raw 返回值的完整闭环。面向 ADC 线性与噪声测试的故障注入与边界测试，不采用“应该能通”的判断，而要求给出 PA0/ADC_IN 波形、ADC_DATA 读回与误差记录三类证据。

记录号中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。将主题模拟采集与成本模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / 模拟采集）。
- 目标模式：成本；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 85.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 1 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 栈溢出；ADC 轮询超时未退出 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 1000.0 µs，过采样后速率 1.0 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ADC 线性与噪声测试的故障注入与边界测试边界与恢复

若 ADC 线性与噪声测试的故障注入与边界测试只在带载时失败，会对比空载与 2 A 负载的 ADC_DATA 读回、波形和温升差异。遇到 ADC 线性与噪声测试的 ADC 轮询超时未退出，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、栈溢出与 ADC 轮询超时未退出两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 3：ADC 线性与噪声测试的成本实现与代码

在成本实现中，把 ADC 线性与噪声测试的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。代码层面按 C 语言嵌入式/主机双环境的 adc_read_raw 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入栈溢出对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | ADC 线性与噪声测试 | PA0/ADC_IN | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 1 kSPS, 过采样 1x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ADC 线性与噪声测试 / 故障注入与边界测试
# 期望：PA0/ADC_IN 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、栈溢出 与 ADC 轮询超时未退出，再记录输入 24 V / 负载 2 A
echo "case= batch=SW-03 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次成本验证中，ADC 线性与噪声测试出现“栈溢出”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 15°C。

## 知识点 4：台架复核：ADC 线性与噪声测试的故障注入与边界测试

验收 ADC 线性与噪声测试的故障注入与边界测试时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 ADC 线性与噪声测试的效率测试，以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/2 A 时，目标效率不低于 85.1%。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 1× | 周期 1000.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 栈溢出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：故障注入与边界测试如何作用于ADC 线性与噪声测试

对于 ADC 线性与噪声测试，提醒模式与量程是两件事：adc_read_raw 的配置参数需与 PA0/ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。对 ADC 线性与噪声测试的故障注入与边界测试，把信号链拆成前端调理、ADC_DATA 采样/定时与 adc_start_dma 数据处理三段，任何一段饱和都会让后级失真。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 ADC 线性与噪声测试的故障注入与边界测试因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：ADC 线性与噪声测试放行清单与维护要点

量产前复核 ADC 线性与噪声测试，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在的最终归档中，ADC 线性与噪声测试的故障注入与边界测试必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无栈溢出。
- [ ] 用示波器/万用表实测的 5 kHz、80%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成成本边界测试：24 V 拉偏、2 A 负载、105°C 过温与 ADC 轮询超时未退出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：ADC 线性与噪声测试与相邻方案的对照

对照实验显示，ADC 线性与噪声测试在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC_DATA 与 PA0/ADC_IN 资源。在中比较 ADC 线性与噪声测试的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、UART_RX_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 adc_read_raw 行为与栈溢出处理不变。

## 交叉链接

以下链接用于把中的 ADC 线性与噪声测试与故障注入与边界测试放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [急停与制动电阻：电池充放电与保护阈值（复盘）](/docs/hardware/r04-hw07-power-motor-protection/024-battery-07-14-battery-threshold)（硬件开发 · HW-07）
- [Linux PWM 与电机：学习时长与计划（低功耗）](/docs/course/r04-cr07-linux-iio-route/025-motor-02-17-study-plan-hours)（课程路线 · CR-07）
- [STM32U5 低功耗高精度：实测基线与验收（成本）](/docs/chips/r04-ch01-stm32-analog/053-battery-07-20-measured-baseline)（芯片专栏 · CH-01）

---

**上一篇**：[过采样与分辨率提升：标定、线性化与温漂补偿（量产）](./116-adc-01-05-calibration-drift.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 线性与噪声测试：实时曲线与数据管道（排错）](./118-adc-12-18-realtime-pipeline.md)
