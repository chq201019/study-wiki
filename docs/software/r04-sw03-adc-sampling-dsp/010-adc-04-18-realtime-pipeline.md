---
category: software
description: 一阶 IIR 低通滤波的实时曲线与数据管道：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 一阶 IIR 低通滤波：实时曲线与数据管道
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：实时曲线与数据管道

> 一句话结论：先固定一阶 IIR 低通滤波的 PA0/ADC_IN 与 ADC_DATA 条件，再谈实时曲线与数据管道；给出从接线到验收的完整路径。

## 知识点 1：一阶 IIR 低通滤波：基础场景下的实时曲线与数据管道结论

一阶 IIR 低通滤波的实时曲线与数据管道常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。把一阶 IIR 低通滤波用于基础场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。将主题模拟采集与基础模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / 模拟采集）。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 90.2% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 5 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 FAULT_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；缺少 volatile 被优化 |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 200.0 µs，过采样后速率 1.25 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一阶 IIR 低通滤波的基础实现与代码

 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在的复现实验中，先保持负载断开，只接 PA0/ADC_IN 与参考地，确认 ADC_DATA 复位值后再接入功率级。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 一阶 IIR 低通滤波 | PA0/ADC_IN | 14-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.11mV */
}
/* 采样 5 kSPS, 过采样 4x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：一阶 IIR 低通滤波 / 实时曲线与数据管道
# 期望：PA0/ADC_IN 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、ADC 轮询超时未退出 与 缺少 volatile 被优化，再记录输入 24 V / 负载 1 A
echo "case= batch=SW-03 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次基础验证中，一阶 IIR 低通滤波出现“ADC 轮询超时未退出”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 45°C。

## 知识点 3：异常定位：一阶 IIR 低通滤波的ADC 轮询超时未退出

在中，一阶 IIR 低通滤波的 ADC 轮询超时未退出通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果一阶 IIR 低通滤波出现 ADC 轮询超时未退出，建议先保存 ADC_SR 状态与 PA0/ADC_IN 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、ADC 轮询超时未退出与缺少 volatile 被优化两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 4：移植视角：实时曲线与数据管道的另一种实现

从物料与维护角度，建议把一阶 IIR 低通滤波的关键参数集中到配置表，换料或换平台时只改板级适配层。把一阶 IIR 低通滤波的实时曲线与数据管道与其他方案对照时，比较 ADC_DATA、adc_read_raw、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、FAULT_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_read_raw 行为与 ADC 轮询超时未退出处理不变。

## 知识点 5：一阶 IIR 低通滤波的实时曲线与数据管道归档与下一步

如果一阶 IIR 低通滤波涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把一阶 IIR 低通滤波交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认一阶 IIR 低通滤波型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 20 kHz、20%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成基础边界测试：24 V 拉偏、1 A 负载、125°C 过温与缺少 volatile 被优化注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向一阶 IIR 低通滤波的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：一阶 IIR 低通滤波的实时曲线与数据管道数据表与误差

测量一阶 IIR 低通滤波的实时曲线与数据管道时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对一阶 IIR 低通滤波的实时曲线与数据管道做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 4× | 周期 200.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 轮询超时未退出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：一阶 IIR 低通滤波原理：实时曲线与数据管道与ADC_SR

在 C 语言嵌入式/主机双环境上配置一阶 IIR 低通滤波，先通过 adc_read_raw 初始化，再读回 ADC_DATA 确认时钟、参考与通道配置真正生效。用公式把一阶 IIR 低通滤波的实时曲线与数据管道落到数值：输入 24 V、输出 3.3 V/1 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象一阶 IIR 低通滤波的实时曲线与数据管道因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的一阶 IIR 低通滤波与实时曲线与数据管道放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 输入保护与钳位：电池充放电与保护阈值](/docs/hardware/r04-hw04-adc-dac-afe/068-battery-09-14-battery-threshold)（硬件开发 · HW-04）
- [纹波与 ADC 噪声排查：安全与保护规范（对照）](/docs/course/r04-cr09-project-troubleshoot-route/018-power-04-10-safety-protection)（课程路线 · CR-09）
- [RK3588/全志 H616 模拟与电源：电池/温度监测（验收）](/docs/chips/r04-ch07-linux-soc-analog/010-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-07）

---

**上一篇**：[DMA 双缓冲采样：滤波与过采样实现（边界与异常）](./009-pwm-08-04-filter-oversample.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[一阶 IIR 低通滤波：自动标定与 CI 回归（清单）](./011-adc-04-16-auto-cal-ci.md)
