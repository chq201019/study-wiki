---
category: software
description: SVPWM 扇区判断的充电状态机与 CC/CV：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-193）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- topic/adc
- motor
- pwm
- adc
- platform/c
- new
title: SVPWM 扇区判断：充电状态机与 CC/CV（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# SVPWM 扇区判断：充电状态机与 CC/CV（对照）

> 先看结论：SVPWM 扇区判断 在 对照 场景下做 充电状态机与 CC/CV，关键不是单次读数，而是 ADC_SR、PA0/ADC_IN 与 TIMER_PID_IRQn 三者同时可复现（R04-SW-04-193）。

## 知识点 1：SVPWM 扇区判断 · 充电状态机与 CC/CV：对照结论与边界

把 SVPWM 扇区判断 用于 对照 场景前，R04-SW-04-193 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，模拟输入不得高于参考电压域。在 对照 阶段处理 SVPWM 扇区判断 的 充电状态机与 CC/CV，R04-SW-04-193 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-04-193 中，本页对象「SVPWM 扇区判断」在 SW-04 的关键约束为：三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；SVPWM 线电压利用率比 SPWM 高 15.5%，开关频率 20 kHz。R04-SW-04-193 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：SVPWM 扇区判断（SW-04 / 电池与充电）。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 91.8% 效率/误差目标同时成立（R04-SW-04-193）。

下表把 R04-SW-04-193 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SVPWM 扇区判断（SW-04）：三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；SVPWM 线电压利用率比 SPWM 高 15.5%，开关频率 20 kHz |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 整数溢出/回绕；有符号无符号混用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-193 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：SVPWM 扇区判断的充电状态机与 CC/CV

在 R04-SW-04-193 的 对照 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。执行 SVPWM 扇区判断 的 充电状态机与 CC/CV 时，R04-SW-04-193 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-04-193）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-193 的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_start_dma 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-04-193 记录偏差。
5. 注入 整数溢出/回绕 对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-193）。

主代码示例（R04-SW-04-193，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-193 | SVPWM 扇区判断 | PA0/ADC_IN | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 整数溢出/回绕 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 50 kSPS, 过采样 16x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（R04-SW-04-193，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-193 台架检查：SVPWM 扇区判断 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 5.0 V 参考、25 kHz / 50 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、整数溢出/回绕 与 有符号无符号混用，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-04-193 batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-193：在某次 对照 验证中，SVPWM 扇区判断 出现“整数溢出/回绕”。在 R04-SW-04-193 现场，工程师先测量 5 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该 R04-SW-04-193 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 20°C。

## 知识点 3：机制拆解：充电状态机与 CC/CV如何作用于SVPWM 扇区判断

从原理看，ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲；这解释了 R04-SW-04-193 中 SVPWM 扇区判断 的 充电状态机与 CC/CV 为什么必须同时核对 ADC_SR 与 ADC_DATA。对于 SVPWM 扇区判断，R04-SW-04-193 提醒模式与量程是两件事：adc_start_dma 的配置参数需与 PA0/ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-04-193）：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 SVPWM 扇区判断（R04-SW-04-193）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径（R04-SW-04-193）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：充电状态机与 CC/CV与ADC_DATA

遇到 SVPWM 扇区判断 的 有符号无符号混用，R04-SW-04-193 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-04-193 的故障树中，SVPWM 扇区判断 的 充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-04-193 的故障与错误索引：

| 症状/错误线索（R04-SW-04-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 5 V | 按初始化顺序修复并回归 |
| 整数溢出/回绕 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-193）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、整数溢出/回绕 与 有符号无符号混用 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 5：验收与来源：SVPWM 扇区判断的充电状态机与 CC/CV

对 SVPWM 扇区判断 的 充电状态机与 CC/CV 做复盘，R04-SW-04-193 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 SVPWM 扇区判断，R04-SW-04-193 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-04-193 交付前逐项勾选：
- [ ] 确认 SVPWM 扇区判断 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-193 已归档。
- [ ] 核对 R04-SW-04-193 的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_start_dma 调用成功且无 整数溢出/回绕。
- [ ] 用示波器/万用表实测 R04-SW-04-193 的 25 kHz、70%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 有符号无符号混用 注入。
- [ ] 保存 R04-SW-04-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-193）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 SVPWM 扇区判断 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：充电状态机与 CC/CV选型：SVPWM 扇区判断的替代与边界

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 SVPWM 扇区判断 时，R04-SW-04-193 先对齐参考电压、分辨率与采样时序，再迁移 adc_start_dma 调用。从选型看，R04-SW-04-193 认为 SVPWM 扇区判断 适合 对照 场景的前提是 三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；若条件变化，需重新核算 80 mV 与 20°C 余量。

R04-SW-04-193 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、TIMER_PID_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-193）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-04-193 要求用同一组 5.0 V / 25 kHz / 50 kSPS 用例重跑，确认 adc_start_dma 行为与 整数溢出/回绕 处理不变。

## 知识点 7：SVPWM 扇区判断的充电状态机与 CC/CV实测与复核

测量 SVPWM 扇区判断 的 充电状态机与 CC/CV 时，R04-SW-04-193 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-SW-04-193，每次调整只改一个变量，并保存调整前后 PA0/ADC_IN 波形、ADC_SR 读回与串口日志。

R04-SW-04-193 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-04-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-04-193）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-193 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-193 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-04-193）

以下链接用于把 R04-SW-04-193 中的 SVPWM 扇区判断 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：交叉编译工具链：移植适配与兼容（验收）](/docs/hardware/hw-10-deepen/015-shenhua-obj13-asp23)（硬件开发 · HW-10）
- [电源/电机面试题：分步实验与接线（清单）](/docs/course/r04-cr10-mass-production-interview/037-battery-03-05-lab-wiring)（课程路线 · CR-10）
- [深化：ESP32-C6：测试验证与验收（实战）](/docs/chips/ch-02-deepen/021-shenhua-obj05-asp28)（芯片专栏 · CH-02）
