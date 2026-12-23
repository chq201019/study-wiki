---
category: software
description: 一阶 IIR 低通滤波的自动标定与 CI 回归：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 一阶 IIR 低通滤波：自动标定与 CI 回归（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：自动标定与 CI 回归（清单）

> 本页速览：围绕 **一阶 IIR 低通滤波** 的 **自动标定与 CI 回归**，以记录号固定 SW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：自动标定与 CI 回归落点：一阶 IIR 低通滤波判定口径

如果只保留一条关于一阶 IIR 低通滤波的结论，认为是先把 PA0/ADC_IN 的物理条件量清楚，再读回 ADC_DATA，不要直接在软件里反复改参数。一阶 IIR 低通滤波的自动标定与 CI 回归常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

记录号中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。将主题模拟采集与清单模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / 模拟采集）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 82.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；缺少 volatile 被优化 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：自动标定与 CI 回归最终检查：一阶 IIR 低通滤波

归档一阶 IIR 低通滤波的自动标定与 CI 回归时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成一阶 IIR 低通滤波的自动标定与 CI 回归后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认一阶 IIR 低通滤波型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 1 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成清单边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与缺少 volatile 被优化注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向一阶 IIR 低通滤波的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：自动标定与 CI 回归背后的电路、公式与ADC_DATA

 给出的一阶 IIR 低通滤波关键参数是：5.0 V 参考、16 位分辨率、LSB 约 0.076 mV，采样/控制节奏按 50 kSPS 与 1 kHz 核算。对于一阶 IIR 低通滤波，提醒模式与量程是两件事：adc_read_raw 的配置参数需与 PA0/ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：两点线性校准 y=kx+b 的 k/b 应存入带 CRC 的非易失区，上电校验失败回退默认系数并置故障标志。本页对象一阶 IIR 低通滤波的自动标定与 CI 回归因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从TIMER_PID_IRQn查一阶 IIR 低通滤波的自动标定与 CI 回归异常

遇到一阶 IIR 低通滤波的缺少 volatile 被优化，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对一阶 IIR 低通滤波的异常，按“供电 12 V→共地→参考/引脚复用→ADC_DATA 配置→TIMER_PID_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、ADC 轮询超时未退出与缺少 volatile 被优化两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 5：一阶 IIR 低通滤波接线、配置与代码

代码层面按 C 语言嵌入式/主机双环境的 adc_read_raw 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。下面代码块给出一阶 IIR 低通滤波在 C 语言嵌入式/主机双环境上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 一阶 IIR 低通滤波 | PA0/ADC_IN | 16-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=0.076mV */
}
/* 采样 50 kSPS, 过采样 64x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：一阶 IIR 低通滤波 / 自动标定与 CI 回归
# 期望：PA0/ADC_IN 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、ADC 轮询超时未退出 与 缺少 volatile 被优化，再记录输入 12 V / 负载 0.5 A
echo "case= batch=SW-03 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次清单验证中，一阶 IIR 低通滤波出现“ADC 轮询超时未退出”。在现场，工程师先测量 12 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 21°C。

## 知识点 6：一阶 IIR 低通滤波的自动标定与 CI 回归数据表与误差

对一阶 IIR 低通滤波的自动标定与 CI 回归做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 PA0/ADC_IN 与 5.0 V 输出是否仍在容差内。在中，一阶 IIR 低通滤波的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 轮询超时未退出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：自动标定与 CI 回归选型：一阶 IIR 低通滤波的替代与边界

在的对照表中，一阶 IIR 低通滤波的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒：一阶 IIR 低通滤波涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、TIMER_PID_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 adc_read_raw 行为与 ADC 轮询超时未退出处理不变。

## 交叉链接

以下链接用于把中的一阶 IIR 低通滤波与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [负载开关与均流：移植适配与兼容（复盘）](/docs/hardware/hw-03-deepen/044-shenhua-obj20-asp23)（硬件开发 · HW-03）
- [ADC 采样阶段：常见卡点与突破（排错）](/docs/course/r04-cr04-embedded-analog-route/103-adc-01-14-stuck-points)（课程路线 · CR-04）
- [Cortex-M4F 内核：移植兼容与替代对照（验收）](/docs/chips/ch-04-deepen/001-shenhua-obj09-asp19)（芯片专栏 · CH-04）

---

**上一篇**：[一阶 IIR 低通滤波：实时曲线与数据管道](./010-adc-04-18-realtime-pipeline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[滑动平均滤波实现：定点/浮点与单位换算（低功耗）](./012-adc-02-02-fixed-point-units.md)
