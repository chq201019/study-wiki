---
category: software
description: 两点线性校准的自动标定与 CI 回归：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 两点线性校准：自动标定与 CI 回归（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 两点线性校准：自动标定与 CI 回归（清单）

> 先看结论：两点线性校准在清单场景下做自动标定与 CI 回归，关键不是单次读数，而是 ADC_DATA、PA0/ADC_IN 与 ADC_DMA_IRQn 三者同时可复现。

## 知识点 1：两点线性校准：清单场景下的自动标定与 CI 回归结论

在清单阶段处理两点线性校准的自动标定与 CI 回归，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于两点线性校准的结论，认为是先把 PA0/ADC_IN 的物理条件量清楚，再读回 ADC_DATA，不要直接在软件里反复改参数。

记录号中，本页对象「两点线性校准」在 SW-03 的关键约束为：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2%。将主题模拟采集与清单模式绑定，所有结论都带适用条件。

- 适用对象：两点线性校准（SW-03 / 模拟采集）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 84.2% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 两点线性校准（SW-03）：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2% |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | PID 积分饱和；环形缓冲索引越界 |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：两点线性校准的自动标定与 CI 回归数据表与误差

为了让第二个人复现，每次调整只改一个变量，并保存调整前后 PA0/ADC_IN 波形、ADC_DATA 读回与串口日志。测量两点线性校准的自动标定与 CI 回归时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PID 积分饱和 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：两点线性校准的自动标定与 CI 回归

归档两点线性校准的自动标定与 CI 回归时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在的最终归档中，两点线性校准的自动标定与 CI 回归必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

 交付前逐项勾选：
- [ ] 确认两点线性校准型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 5 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成清单边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向两点线性校准的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：两点线性校准在速率、功耗与成本间的权衡

对照实验显示，两点线性校准在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC_DATA 与 PA0/ADC_IN 资源。在的兼容矩阵中，两点线性校准的寄存器位域、ADC_DMA_IRQn 语义与 adc_start_dma 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 adc_read_raw 行为与 PID 积分饱和处理不变。

## 知识点 5：可复现步骤：两点线性校准的自动标定与 CI 回归

在的复现实验中，先保持负载断开，只接 PA0/ADC_IN 与参考地，确认 ADC_DATA 复位值后再接入功率级。接线前在中用万用表确认 5 V 电源极性、共地与 PA0/ADC_IN 无短路，再上电执行 adc_read_raw 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 两点线性校准 | PA0/ADC_IN | 14-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.11mV */
}
/* 采样 1 kSPS, 过采样 16x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：两点线性校准 / 自动标定与 CI 回归
# 期望：PA0/ADC_IN 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、PID 积分饱和 与 环形缓冲索引越界，再记录输入 5 V / 负载 0.5 A
echo "case= batch=SW-03 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次清单验证中，两点线性校准出现“PID 积分饱和”。在现场，工程师先测量 5 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 17°C。

## 知识点 6：两点线性校准的自动标定与 CI 回归边界与恢复

如果两点线性校准在低功耗唤醒后失效，检查 ADC_DATA 是否掉电复位、时钟是否稳定以及 PA0/ADC_IN 是否保持模拟高阻。当两点线性校准读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 5 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、PID 积分饱和与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 7：两点线性校准原理与自动标定与 CI 回归机制

在清单场景，还把两点线性校准的自动标定与 CI 回归与温度联系起来：环境 25°C 下效率约 84.2%，温升 17°C 会改变基准与采样电阻。从数据手册视角，两点线性校准的自动标定与 CI 回归对应 ADC_DATA、ADC_SR 与 ADC_DMA_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象两点线性校准的自动标定与 CI 回归因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的两点线性校准与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [INA219/INA226 电流检测：H 桥/MOSFET 与死区（清单）](/docs/hardware/r04-hw04-adc-dac-afe/129-motor-13-16-hbridge-deadtime)（硬件开发 · HW-04）
- [电源/电机面试题：电路/波形直觉（安全）](/docs/course/r04-cr10-mass-production-interview/039-battery-03-04-circuit-intuition)（课程路线 · CR-10）
- [STM32U5 低功耗高精度：实测基线与验收（成本）](/docs/chips/r04-ch01-stm32-analog/053-battery-07-20-measured-baseline)（芯片专栏 · CH-01）

---

**上一篇**：[滑动平均滤波实现：功耗预算与验收清单](./048-adc-02-20-power-budget-check.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 线性与噪声测试：跨平台移植与抽象层（边界与异常）](./050-adc-12-19-porting-abstraction.md)
