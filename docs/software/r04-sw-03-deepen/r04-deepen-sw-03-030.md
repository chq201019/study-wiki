---
category: software
description: ADC 线性与噪声测试的自动标定与 CI 回归：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- extra_deepen
title: 深化：ADC 线性与噪声测试：自动标定与 CI 回归（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：自动标定与 CI 回归（复盘）

> 先看结论：ADC 线性与噪声测试在复盘场景下做自动标定与 CI 回归，关键不是单次读数，而是 ADC_SR、PA0/ADC_IN 与 ADC_DMA_IRQn 三者同时可复现。

## 知识点 1：边界先行：ADC 线性与噪声测试与自动标定与 CI 回归

如果只保留一条关于 ADC 线性与噪声测试的结论，认为是先把 PA0/ADC_IN 的物理条件量清楚，再读回 ADC_SR，不要直接在软件里反复改参数。关注的不是孤立读数，而是 ADC 线性与噪声测试从 PA0/ADC_IN 激励到 ADC_SR 状态再到 adc_read_raw 返回值的完整闭环。

记录号中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。将主题模拟采集与复盘模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / 模拟采集）。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 91.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；环形缓冲索引越界 |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ADC 线性与噪声测试的复盘版本差异与兼容

从选型看，认为 ADC 线性与噪声测试适合复盘场景的前提是输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；若条件变化，需重新核算 10 mV 与 29°C 余量。在的复盘取舍中，优先保证 PA0/ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 adc_read_raw 行为与缺少 volatile 被优化处理不变。

## 知识点 3：公式与事实：ADC 线性与噪声测试的自动标定与 CI 回归

两点线性校准 y=kx+b 的 k/b 应存入带 CRC 的非易失区，上电校验失败回退默认系数并置故障标志；因此在中检查 ADC 线性与噪声测试时，PA0/ADC_IN 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。若把 ADC 线性与噪声测试的自动标定与 CI 回归写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：两点线性校准 y=kx+b 的 k/b 应存入带 CRC 的非易失区，上电校验失败回退默认系数并置故障标志。本页对象 ADC 线性与噪声测试的自动标定与 CI 回归因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从ADC_DMA_IRQn查ADC 线性与噪声测试的自动标定与 CI 回归异常

遇到 ADC 线性与噪声测试的环形缓冲索引越界，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 ADC 线性与噪声测试的异常，按“供电 24 V→共地→参考/引脚复用→ADC_SR 配置→ADC_DMA_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 24 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、缺少 volatile 被优化与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 5：验收与来源：ADC 线性与噪声测试的自动标定与 CI 回归

在的 sign-off 清单里，任何未解释的环形缓冲索引越界日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 ADC 线性与噪声测试的自动标定与 CI 回归之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_read_raw 调用成功且无缺少 volatile 被优化。
- [ ] 用示波器/万用表实测的 25 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成复盘边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：台架复核：ADC 线性与噪声测试的自动标定与 CI 回归

对 ADC 线性与噪声测试的自动标定与 CI 回归做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在的台架记录中，ADC 线性与噪声测试的自动标定与 CI 回归同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 缺少 volatile 被优化 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：自动标定与 CI 回归实操：ADC 线性与噪声测试接线与初始化

在的复现实验中，先保持负载断开，只接 PA0/ADC_IN 与参考地，确认 ADC_SR 复位值后再接入功率级。在复盘实现中，把 ADC 线性与噪声测试的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_read_raw 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入缺少 volatile 被优化对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | ADC 线性与噪声测试 | PA0/ADC_IN | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 20 kSPS, 过采样 4x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ADC 线性与噪声测试 / 自动标定与 CI 回归
# 期望：PA0/ADC_IN 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、缺少 volatile 被优化 与 环形缓冲索引越界，再记录输入 24 V / 负载 0.5 A
echo "case= batch=SW-03 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次复盘验证中，ADC 线性与噪声测试出现“缺少 volatile 被优化”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 29°C。

## 交叉链接

以下链接用于把中的 ADC 线性与噪声测试与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [4–20 mA 电流环：分辨率、LSB 与量化噪声（复盘）](/docs/hardware/r04-hw06-sensor-analog/075-power-04-04-lsb-noise)（硬件开发 · HW-06）
- [Linux PWM 与电机：中英术语对照（成本）](/docs/course/r04-cr07-linux-iio-route/051-motor-02-15-bilingual-terms)（课程路线 · CR-07）
- [HC32F460/BL602/BL808 模拟差异：电气阈值与驱动能力（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/008-pwm-03-19-electrical-drive)（芯片专栏 · CH-06）
- 原页互链：[哈希表：硬件交互与驱动接口（对照）](/docs/software/sw-03-deepen/015-shenhua-obj06-asp26)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[温漂补偿：跨平台移植与抽象层（实战）](./r04-deepen-sw-03-029.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[校准参数存储与 CRC：标定、线性化与温漂补偿（标定）](./r04-deepen-sw-03-031.md)
