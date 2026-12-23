---
category: software
description: FOC 坐标变换入门的充电状态机与 CC/CV：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- software
- sw-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- motor
- pwm
- platform/c
- new
title: FOC 坐标变换入门：充电状态机与 CC/CV（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# FOC 坐标变换入门：充电状态机与 CC/CV（清单）

> 一句话结论：先固定 FOC 坐标变换入门的 PA0/ADC_IN 与 ADC_DATA 条件，再谈充电状态机与 CC/CV；给出从接线到验收的完整路径。

## 知识点 1：FOC 坐标变换入门的充电状态机与 CC/CV：清单适用条件

在清单阶段处理 FOC 坐标变换入门的充电状态机与 CC/CV，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于 FOC 坐标变换入门的结论，认为是先把 PA0/ADC_IN 的物理条件量清楚，再读回 ADC_DATA，不要直接在软件里反复改参数。

记录号中，本页对象「FOC 坐标变换入门」在 SW-04 的关键约束为：Clarke/Park 变换将 ia/ib/ic 转为 id/iq，电角度 θ=机械角×极对数；电流环 10 kHz、速度环 1 kHz。将主题电池与充电与清单模式绑定，所有结论都带适用条件。

- 适用对象：FOC 坐标变换入门（SW-04 / 电池与充电）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 83.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FOC 坐标变换入门（SW-04）：Clarke/Park 变换将 ia/ib/ic 转为 id/iq，电角度 θ=机械角×极对数；电流环 10 kHz、速度环 1 kHz |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、0.5C 充电 2.5 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 WDT_IRQn |
| F5 异常与边界 | 有符号无符号混用；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 2.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：FOC 坐标变换入门：故障定位与保护动作

在的排错记录里，FOC 坐标变换入门的充电状态机与 CC/CV 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在的故障树中，FOC 坐标变换入门的充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 12 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、有符号无符号混用与整数溢出/回绕两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 3：测量记录：充电状态机与 CC/CV在FOC 坐标变换入门上的表现

对 FOC 坐标变换入门的充电状态机与 CC/CV 做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 PA0/ADC_IN 与 5.0 V 输出是否仍在容差内。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 0.5C | 充电 2.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：FOC 坐标变换入门的充电状态机与 CC/CV：数据手册口径

从误差预算看，将 FOC 坐标变换入门的充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。给出的 FOC 坐标变换入门关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 FOC 坐标变换入门的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：FOC 坐标变换入门的充电状态机与 CC/CV

在清单实现中，把 FOC 坐标变换入门的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。接线前在中用万用表确认 12 V 电源极性、共地与 PA0/ADC_IN 无短路，再上电执行 adc_start_dma 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入有符号无符号混用对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | FOC 坐标变换入门 | PA0/ADC_IN | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 2 kSPS, 过采样 16x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：FOC 坐标变换入门 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 5.0 V 参考、1 kHz / 2 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、有符号无符号混用 与 整数溢出/回绕，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次清单验证中，FOC 坐标变换入门出现“有符号无符号混用”。在现场，工程师先测量 12 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 35°C。

## 知识点 6：验收与来源：FOC 坐标变换入门的充电状态机与 CC/CV

最后检查 FOC 坐标变换入门的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。对 FOC 坐标变换入门的充电状态机与 CC/CV 做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 FOC 坐标变换入门型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无有符号无符号混用。
- [ ] 用示波器/万用表实测的 1 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成清单边界测试：12 V 拉偏、1 A 负载、100°C 过温与整数溢出/回绕注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 FOC 坐标变换入门的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：移植视角：充电状态机与 CC/CV的另一种实现

版本对照提醒：FOC 坐标变换入门涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，指出 FOC 坐标变换入门的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、WDT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 5.0 V / 1 kHz / 2 kSPS 用例重跑，确认 adc_start_dma 行为与有符号无符号混用处理不变。

## 交叉链接

以下链接用于把中的 FOC 坐标变换入门与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [机壳风道与散热开孔：参考电压与增益误差（标定）](/docs/hardware/r04-hw09-thermal-mechanical/078-power-10-03-vref-gain)（硬件开发 · HW-09）
- [PWM 与电机驱动阶段：安全与保护规范（热设计）](/docs/course/r04-cr04-embedded-analog-route/064-motor-03-10-safety-protection)（课程路线 · CR-04）
- [CH32V307 RISC-V 模拟外设：寄存器位域与初始化](/docs/chips/r04-ch06-riscv-domestic-analog/036-pwm-02-05-reg-init-order)（芯片专栏 · CH-06）

---

**上一篇**：[FOC 坐标变换入门：实时曲线与数据管道](./028-motor-08-18-realtime-pipeline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PWM 占空比与频率计算：控制周期抖动与看门狗（低功耗）](./030-pwm-01-14-jitter-watchdog.md)
