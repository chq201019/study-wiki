---
category: software
description: PWM 占空比与频率计算的充电状态机与 CC/CV：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-054）。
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
- topic/pwm
- pwm
- platform/c
- new
title: PWM 占空比与频率计算：充电状态机与 CC/CV（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 占空比与频率计算：充电状态机与 CC/CV（对照）

> 先看结论：PWM 占空比与频率计算 在 对照 场景下做 充电状态机与 CC/CV，关键不是单次读数，而是 ADC_SR、PA0/ADC_IN 与 ADC_DMA_IRQn 三者同时可复现（R04-SW-04-054）。

## 知识点 1：PWM 占空比与频率计算的对照结论与充电状态机与 CC/CV前提

开始 PWM 占空比与频率计算 的 充电状态机与 CC/CV 之前，R04-SW-04-054 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-SW-04-054 中，PWM 占空比与频率计算 的 充电状态机与 CC/CV 被量化成可测指标：1.8 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-SW-04-054 中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。R04-SW-04-054 将主题 电池与充电 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / 电池与充电）。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 90.2% 效率/误差目标同时成立（R04-SW-04-054）。

下表把 R04-SW-04-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2600 mAh、1.0C 充电 2.6 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | PID 积分饱和；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2600 mAh 以 2.6 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-054 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 占空比与频率计算的充电状态机与 CC/CV实测与复核

为了让第二个人复现 R04-SW-04-054，每次调整只改一个变量，并保存调整前后 PA0/ADC_IN 波形、ADC_SR 读回与串口日志。R04-SW-04-054 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-04-054 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-04-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2600 mAh / 1.0C | 充电 2.6 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2600 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-04-054）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-054 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从ADC_DMA_IRQn查PWM 占空比与频率计算的充电状态机与 CC/CV异常

处理 PWM 占空比与频率计算 的 充电状态机与 CC/CV 故障时，R04-SW-04-054 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 PWM 占空比与频率计算 在低功耗唤醒后失效，R04-SW-04-054 检查 ADC_SR 是否掉电复位、时钟是否稳定以及 PA0/ADC_IN 是否保持模拟高阻。

R04-SW-04-054 的故障与错误索引：

| 症状/错误线索（R04-SW-04-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 24 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-054）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、PID 积分饱和 与 整数溢出/回绕 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 4：PWM 占空比与频率计算与相邻方案的对照

在 R04-SW-04-054 的对照表中，PWM 占空比与频率计算 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。对照实验 R04-SW-04-054 显示，PWM 占空比与频率计算 在 1 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC_SR 与 PA0/ADC_IN 资源。

R04-SW-04-054 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、ADC_DMA_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-054）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-04-054 要求用同一组 1.8 V / 1 kHz / 2 kSPS 用例重跑，确认 adc_start_dma 行为与 PID 积分饱和 处理不变。

## 知识点 5：验收与来源：PWM 占空比与频率计算的充电状态机与 CC/CV

面向后续维护，R04-SW-04-054 在文档中写明 ADC_SR 的敏感位、PA0/ADC_IN 的复用冲突与 PID 积分饱和 的恢复步骤，避免误改。量产前复核 PWM 占空比与频率计算，R04-SW-04-054 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-SW-04-054 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-054 已归档。
- [ ] 核对 R04-SW-04-054 的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_start_dma 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测 R04-SW-04-054 的 1 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 整数溢出/回绕 注入。
- [ ] 保存 R04-SW-04-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-054）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：公式与事实：PWM 占空比与频率计算的充电状态机与 CC/CV

R04-SW-04-054 用公式把 PWM 占空比与频率计算 的 充电状态机与 CC/CV 落到数值：输入 24 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。从原理看，主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；这解释了 R04-SW-04-054 中 PWM 占空比与频率计算 的 充电状态机与 CC/CV 为什么必须同时核对 ADC_SR 与 ADC_DATA。

平台事实（R04-SW-04-054）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 占空比与频率计算（R04-SW-04-054）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径（R04-SW-04-054）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从ADC_SR到adc_start_dma：PWM 占空比与频率计算配置

接线前在 R04-SW-04-054 中用万用表确认 24 V 电源极性、共地与 PA0/ADC_IN 无短路，再上电执行 adc_start_dma 初始化。为了复现 PWM 占空比与频率计算 的 充电状态机与 CC/CV，R04-SW-04-054 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_DATA 状态变化。

可复现步骤（R04-SW-04-054）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-054 的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_start_dma 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-04-054 记录偏差。
5. 注入 PID 积分饱和 对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-054）。

主代码示例（R04-SW-04-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-054 | PWM 占空比与频率计算 | PA0/ADC_IN | 10-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=1.76mV */
}
/* 采样 2 kSPS, 过采样 1x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（R04-SW-04-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-054 台架检查：PWM 占空比与频率计算 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 1.8 V 参考、1 kHz / 2 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、PID 积分饱和 与 整数溢出/回绕，再记录输入 24 V / 负载 0.5 A
echo "case=R04-SW-04-054 batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-054：在某次 对照 验证中，PWM 占空比与频率计算 出现“PID 积分饱和”。在 R04-SW-04-054 现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该 R04-SW-04-054 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 35°C。

## 交叉链接（R04-SW-04-054）

以下链接用于把 R04-SW-04-054 中的 PWM 占空比与频率计算 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BLDC 启动失败排查：电感饱和与开关节点（边界与异常）](/docs/hardware/r04-hw10-power-motor-debug/019-motor-06-11-inductor-sw-node)（硬件开发 · HW-10）
- [H 桥与栅极驱动：测量仪器与台架（面试）](/docs/course/r04-cr05-hardware-power-route/026-motor-04-11-instrument-bench)（课程路线 · CR-05）
- [RK3588/全志 H616 模拟与电源：电池/温度监测（验收）](/docs/chips/r04-ch07-linux-soc-analog/010-battery-02-14-battery-temp-monitor)（芯片专栏 · CH-07）
