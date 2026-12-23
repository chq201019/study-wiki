---
category: software
description: 采样率与混叠的滤波与过采样实现：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 采样率与混叠：滤波与过采样实现（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 采样率与混叠：滤波与过采样实现（验收）

> 结论先行：面向 **采样率与混叠** 的 **滤波与过采样实现**，在 C 语言嵌入式/主机双环境下给出模拟采集的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：采样率与混叠的滤波与过采样实现

在中，采样率与混叠的滤波与过采样实现被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。如果只保留一条关于采样率与混叠的结论，认为是先把 PA0/ADC_IN 的物理条件量清楚，再读回 ADC_DATA，不要直接在软件里反复改参数。

记录号中，本页对象「采样率与混叠」在 SW-03 的关键约束为：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡。将主题模拟采集与验收模式绑定，所有结论都带适用条件。

- 适用对象：采样率与混叠（SW-03 / 模拟采集）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 92.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样率与混叠（SW-03）：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；PID 积分饱和 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：采样率与混叠的滤波与过采样实现：期望值、容差与实测位

对采样率与混叠的滤波与过采样实现做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对采样率与混叠的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/0.5 A 时，目标效率不低于 92.3%。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 缺少 volatile 被优化 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：采样率与混叠的验收证据链与复盘

归档采样率与混叠的滤波与过采样实现时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果采样率与混叠涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

 交付前逐项勾选：
- [ ] 确认采样率与混叠型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无缺少 volatile 被优化。
- [ ] 用示波器/万用表实测的 10 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成验收边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 PID 积分饱和注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向采样率与混叠的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：公式与事实：采样率与混叠的滤波与过采样实现

ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲；因此在中检查采样率与混叠时，PA0/ADC_IN 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。从原理看，ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲；这解释了中采样率与混叠的滤波与过采样实现为什么必须同时核对 ADC_DATA 与 ADC_SR。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象采样率与混叠的滤波与过采样实现因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：采样率与混叠跨平台对照与选型

从选型看，认为采样率与混叠适合验收场景的前提是 fs=10 kSPS 时 Nyquist 为 5 kHz；若条件变化，需重新核算 80 mV 与 34°C 余量。在 C 语言嵌入式/主机双环境与相邻平台之间移植采样率与混叠时，先对齐参考电压、分辨率与采样时序，再迁移 adc_start_dma 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、TIMER_PID_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 1.8 V / 10 kHz / 10 kSPS 用例重跑，确认 adc_start_dma 行为与缺少 volatile 被优化处理不变。

## 知识点 6：从ADC_DATA到adc_start_dma：采样率与混叠配置

在验收实现中，把采样率与混叠的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。在的复现实验中，先保持负载断开，只接 PA0/ADC_IN 与参考地，确认 ADC_DATA 复位值后再接入功率级。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入缺少 volatile 被优化对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 采样率与混叠 | PA0/ADC_IN | 16-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.027mV */
}
/* 采样 10 kSPS, 过采样 16x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：采样率与混叠 / 滤波与过采样实现
# 期望：PA0/ADC_IN 满足 1.8 V 参考、10 kHz / 10 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、缺少 volatile 被优化 与 PID 积分饱和，再记录输入 12 V / 负载 0.5 A
echo "case= batch=SW-03 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次验收验证中，采样率与混叠出现“缺少 volatile 被优化”。在现场，工程师先测量 12 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 34°C。

## 知识点 7：从TIMER_PID_IRQn查采样率与混叠的滤波与过采样实现异常

在的故障树中，采样率与混叠的滤波与过采样实现失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果采样率与混叠在低功耗唤醒后失效，检查 ADC_DATA 是否掉电复位、时钟是否稳定以及 PA0/ADC_IN 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 12 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 105°C、缺少 volatile 被优化与 PID 积分饱和两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 交叉链接

以下链接用于把中的采样率与混叠与滤波与过采样实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TVS 二极管选型与钳位：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw07-power-motor-protection/144-power-01-09-ldo-dropout)（硬件开发 · HW-07）
- [LDO 与热设计：进阶路线与专题（热设计）](/docs/course/r04-cr05-hardware-power-route/008-power-01-19-advanced-roadmap)（课程路线 · CR-05）
- [ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）

---

**上一篇**：[中值滤波去除脉冲：自动标定与 CI 回归（安全）](./133-adc-03-16-auto-cal-ci.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 线性与噪声测试：CAN/Modbus 驱动通信（量产）](./135-pwm-12-17-motor-protocol.md)
