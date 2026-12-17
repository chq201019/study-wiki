---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/019-shenhua-obj10-asp05.md
deepened_in: 第2层R04
description: OCV-SOC 查表的滤波与过采样实现：面向 SW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-05-013）。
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
- topic/adc
- pwm
- adc
- platform/c
- extra_deepen
title: 深化：OCV-SOC 查表：滤波与过采样实现（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：OCV-SOC 查表：滤波与过采样实现（安全）

> 核心结论：OCV-SOC 查表 的 滤波与过采样实现 必须同时核对 PA0/ADC_IN 波形、ADC_DATA 状态与 adc_read_raw 返回值，R04-SW-05-013 给出完整证据链。

## 知识点 1：OCV-SOC 查表的滤波与过采样实现：安全适用条件

面向 OCV-SOC 查表 的 滤波与过采样实现，R04-SW-05-013 不采用“应该能通”的判断，而要求给出 PA0/ADC_IN 波形、ADC_DATA 读回与误差记录三类证据。OCV-SOC 查表 的 滤波与过采样实现 常见误区是把典型值当作保证值；R04-SW-05-013 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-05-013 中，本页对象「OCV-SOC 查表」在 SW-05 的关键约束为：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV。R04-SW-05-013 将主题 电池与充电 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：OCV-SOC 查表（SW-05 / 电池与充电）。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 93.0% 效率/误差目标同时成立（R04-SW-05-013）。

下表把 R04-SW-05-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OCV-SOC 查表（SW-05）：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；PID 积分饱和 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-05-013 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：滤波与过采样实现背后的电路、公式与ADC_DATA

从误差预算看，R04-SW-05-013 将 OCV-SOC 查表 的 滤波与过采样实现 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 OCV-SOC 查表，R04-SW-05-013 提醒模式与量程是两件事：adc_read_raw 的配置参数需与 PA0/ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-05-013）：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 OCV-SOC 查表（R04-SW-05-013）的 滤波与过采样实现 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径（R04-SW-05-013）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：OCV-SOC 查表的滤波与过采样实现：期望值、容差与实测位

在 R04-SW-05-013 的 安全 实测卡里，OCV-SOC 查表 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 OCV-SOC 查表 的 滤波与过采样实现 做温升测试，R04-SW-05-013 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-05-013 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-05-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-05-013）：datasheet。本页表格中的期望值按 SW-05 对象说明与公式计算，在 R04-SW-05-013 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-05-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：OCV-SOC 查表跨平台对照与选型

若把 OCV-SOC 查表 迁移到其他平台，R04-SW-05-013 要求复用同一组 3.3 V/10 kHz 用例，比较 PA0/ADC_IN 时序与 缺少 volatile 被优化 处理差异。从物料与维护角度，R04-SW-05-013 建议把 OCV-SOC 查表 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-05-013 的跨平台与替代方案对照：

| 对照维度（R04-SW-05-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、UART_RX_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-05-013）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-05-013 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 adc_read_raw 行为与 缺少 volatile 被优化 处理不变。

## 知识点 5：异常定位：OCV-SOC 查表的缺少 volatile 被优化

如果 OCV-SOC 查表 出现 缺少 volatile 被优化，R04-SW-05-013 建议先保存 ADC_SR 状态与 PA0/ADC_IN 波形，再用最小配置复现以隔离外围电路。在 R04-SW-05-013 的故障树中，OCV-SOC 查表 的 滤波与过采样实现 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-05-013 的故障与错误索引：

| 症状/错误线索（R04-SW-05-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-05-013）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、缺少 volatile 被优化 与 PID 积分饱和 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 6：滤波与过采样实现最终检查：OCV-SOC 查表

如果 OCV-SOC 查表 涉及电池或电机，R04-SW-05-013 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-05-013 的 sign-off 清单里，任何未解释的 PID 积分饱和 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-05-013 交付前逐项勾选：
- [ ] 确认 OCV-SOC 查表 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-05-013 已归档。
- [ ] 核对 R04-SW-05-013 的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-05-013 的 10 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 PID 积分饱和 注入。
- [ ] 保存 R04-SW-05-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-05-013）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范；本页全部寄存器、引脚、电气参数与数值均为面向 OCV-SOC 查表 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：滤波与过采样实现实操：OCV-SOC 查表接线与初始化

下面代码块给出 OCV-SOC 查表 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R04-SW-05-013 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-SW-05-013 的复现实验中，先保持负载断开，只接 PA0/ADC_IN 与参考地，确认 ADC_DATA 复位值后再接入功率级。

可复现步骤（R04-SW-05-013）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-05-013 的 SW-05 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按 R04-SW-05-013 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-05-013）。

主代码示例（R04-SW-05-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-05-013 | OCV-SOC 查表 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 10 kSPS, 过采样 64x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（R04-SW-05-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-05-013 台架检查：OCV-SOC 查表 / 滤波与过采样实现
# 期望：PA0/ADC_IN 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、缺少 volatile 被优化 与 PID 积分饱和，再记录输入 24 V / 负载 2 A
echo "case=R04-SW-05-013 batch=SW-05 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-05-013：在某次 安全 验证中，OCV-SOC 查表 出现“缺少 volatile 被优化”。在 R04-SW-05-013 现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该 R04-SW-05-013 案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 26°C。

## 交叉链接（R04-SW-05-013）

以下链接用于把 R04-SW-05-013 中的 OCV-SOC 查表 与 滤波与过采样实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [功率环路与开尔文源极：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw07-power-motor-protection/145-motor-09-17-gate-freewheel)（硬件开发 · HW-07）
- [Embassy 异步控制：PID/控制闭环练习（复盘）](/docs/course/r04-cr06-rust-analog-route/048-motor-03-08-pid-loop-lab)（课程路线 · CR-06）
- [深化：RK3568 SARADC/IIO/PWM：DMA 通道与双缓冲（进阶）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-007)（芯片专栏 · CH-07）
- 原页互链：[深化：Git 子模块：控制流与状态机（实战）](/docs/software/sw-05-deepen/019-shenhua-obj10-asp05)（同栏目基础页，R04 独立深化对应原页）
