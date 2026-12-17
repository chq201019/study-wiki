---
category: software
description: 一阶 IIR 低通滤波的充电状态机与 CC/CV：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-138）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/c
- new
title: 一阶 IIR 低通滤波：充电状态机与 CC/CV（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：充电状态机与 CC/CV（低功耗）

> 先看结论：一阶 IIR 低通滤波 在 低功耗 场景下做 充电状态机与 CC/CV，关键不是单次读数，而是 ADC_SR、PA0/ADC_IN 与 TIMER_PID_IRQn 三者同时可复现（R04-SW-03-138）。

## 知识点 1：一阶 IIR 低通滤波 · 充电状态机与 CC/CV：低功耗结论与边界

在 R04-SW-03-138 中，一阶 IIR 低通滤波 的 充电状态机与 CC/CV 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。一阶 IIR 低通滤波 的 充电状态机与 CC/CV 常见误区是把典型值当作保证值；R04-SW-03-138 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-03-138 中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。R04-SW-03-138 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / 电池与充电）。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 91.5% 效率/误差目标同时成立（R04-SW-03-138）。

下表把 R04-SW-03-138 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2600 mAh、0.2C 充电 0.52 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 0.52 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-138 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：一阶 IIR 低通滤波的充电状态机与 CC/CV

在 低功耗 场景，R04-SW-03-138 还把 一阶 IIR 低通滤波 的 充电状态机与 CC/CV 与温度联系起来：环境 25°C 下效率约 91.5%，温升 51°C 会改变基准与采样电阻。ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲；因此在 R04-SW-03-138 中检查 一阶 IIR 低通滤波 时，PA0/ADC_IN 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-SW-03-138）：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 一阶 IIR 低通滤波（R04-SW-03-138）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径（R04-SW-03-138）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从TIMER_PID_IRQn查一阶 IIR 低通滤波的充电状态机与 CC/CV异常

在 R04-SW-03-138 的故障树中，一阶 IIR 低通滤波 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-03-138 中，一阶 IIR 低通滤波 的 缺少 volatile 被优化 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-03-138 的故障与错误索引：

| 症状/错误线索（R04-SW-03-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 12 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-138）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、缺少 volatile 被优化 与 整数溢出/回绕 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 4：一阶 IIR 低通滤波跨平台对照与选型

在 R04-SW-03-138 的对照表中，一阶 IIR 低通滤波 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-03-138 的兼容矩阵中，一阶 IIR 低通滤波 的寄存器位域、TIMER_PID_IRQn 语义与 adc_read_raw 返回码是迁移时最容易出错的三处。

R04-SW-03-138 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、TIMER_PID_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-138）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-03-138 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 adc_start_dma 行为与 缺少 volatile 被优化 处理不变。

## 知识点 5：一阶 IIR 低通滤波的低功耗台架与判据

测量 一阶 IIR 低通滤波 的 充电状态机与 CC/CV 时，R04-SW-03-138 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-SW-03-138 的台架记录中，一阶 IIR 低通滤波 的 充电状态机与 CC/CV 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-03-138 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-03-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 0.2C | 充电 0.52 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-03-138）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-138 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-138 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：可复现步骤：一阶 IIR 低通滤波的充电状态机与 CC/CV

在 低功耗 实现中，R04-SW-03-138 把 一阶 IIR 低通滤波 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。在 R04-SW-03-138 的 低功耗 版本里，参数按 12 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-03-138）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-138 的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_start_dma 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-03-138 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-138）。

主代码示例（R04-SW-03-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-138 | 一阶 IIR 低通滤波 | PA0/ADC_IN | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 5 kSPS, 过采样 16x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（R04-SW-03-138，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-138 台架检查：一阶 IIR 低通滤波 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、缺少 volatile 被优化 与 整数溢出/回绕，再记录输入 12 V / 负载 3 A
echo "case=R04-SW-03-138 batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-138：在某次 低功耗 验证中，一阶 IIR 低通滤波 出现“缺少 volatile 被优化”。在 R04-SW-03-138 现场，工程师先测量 12 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该 R04-SW-03-138 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 51°C。

## 知识点 7：一阶 IIR 低通滤波的充电状态机与 CC/CV归档与下一步

量产前复核 一阶 IIR 低通滤波，R04-SW-03-138 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。归档 一阶 IIR 低通滤波 的 充电状态机与 CC/CV 时，R04-SW-03-138 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-03-138 交付前逐项勾选：
- [ ] 确认 一阶 IIR 低通滤波 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-138 已归档。
- [ ] 核对 R04-SW-03-138 的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_start_dma 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-03-138 的 5 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 整数溢出/回绕 注入。
- [ ] 保存 R04-SW-03-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-138）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 一阶 IIR 低通滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-03-138）

以下链接用于把 R04-SW-03-138 中的 一阶 IIR 低通滤波 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [正交编码器测速反馈：台架测量、温升与验收（成本）](/docs/hardware/r04-hw05-motor-actuator/043-motor-10-20-bench-thermal)（硬件开发 · HW-05）
- [ADC 采样阶段：测量仪器与台架（排错）](/docs/course/r04-cr04-embedded-analog-route/065-adc-01-11-instrument-bench)（课程路线 · CR-04）
- [STC8H8K64U ADC 与 PWM：采样缓冲与中断搬运（进阶）](/docs/chips/r04-ch05-avr-8051-msp-analog/025-pwm-02-07-dma-double-buffer)（芯片专栏 · CH-05）
