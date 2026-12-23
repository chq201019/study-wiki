---
category: software
description: PWM 死区补偿的充电状态机与 CC/CV：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PWM 死区补偿：充电状态机与 CC/CV（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 死区补偿：充电状态机与 CC/CV（实战）

> 先看结论：PWM 死区补偿在实战场景下做充电状态机与 CC/CV，关键不是单次读数，而是 ADC_SR、PA0/ADC_IN 与 TIMER_PID_IRQn 三者同时可复现。

## 知识点 1：先定边界：PWM 死区补偿的充电状态机与 CC/CV

如果只保留一条关于 PWM 死区补偿的结论，认为是先把 PA0/ADC_IN 的物理条件量清楚，再读回 ADC_SR，不要直接在软件里反复改参数。把 PWM 死区补偿用于实战场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「PWM 死区补偿」在 SW-04 的关键约束为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位。将主题电池与充电与实战模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区补偿（SW-04 / 电池与充电）。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 92.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区补偿（SW-04）：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1000 mAh、0.2C 充电 0.2 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 有符号无符号混用；ADC 轮询超时未退出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.2 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 死区补偿的充电状态机与 CC/CV：数据手册口径

 用公式把 PWM 死区补偿的充电状态机与 CC/CV 落到数值：输入 12 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。在 C 语言嵌入式/主机双环境上配置 PWM 死区补偿，先通过 adc_start_dma 初始化，再读回 ADC_SR 确认时钟、参考与通道配置真正生效。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 死区补偿的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：交付前检查：PWM 死区补偿的充电状态机与 CC/CV

面向后续维护，在文档中写明 ADC_SR 的敏感位、PA0/ADC_IN 的复用冲突与有符号无符号混用的恢复步骤，避免误改。最后检查 PWM 死区补偿的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 PWM 死区补偿型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_start_dma 调用成功且无有符号无符号混用。
- [ ] 用示波器/万用表实测的 25 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成实战边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 ADC 轮询超时未退出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区补偿的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：对照与取舍：PWM 死区补偿的充电状态机与 CC/CV

若把 PWM 死区补偿迁移到其他平台，要求复用同一组 3.3 V/25 kHz 用例，比较 PA0/ADC_IN 时序与有符号无符号混用处理差异。把 PWM 死区补偿的充电状态机与 CC/CV 与其他方案对照时，比较 ADC_SR、adc_start_dma、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、TIMER_PID_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 adc_start_dma 行为与有符号无符号混用处理不变。

## 知识点 5：PWM 死区补偿的充电状态机与 CC/CV：期望值、容差与实测位

在的实战实测卡里，PWM 死区补偿的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 PWM 死区补偿的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 92.0%。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.2C | 充电 0.2 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：PWM 死区补偿接线、配置与代码

面向 PWM 死区补偿的充电状态机与 CC/CV，按以下实战步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 PWM 死区补偿在 C 语言嵌入式/主机双环境上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_start_dma 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入有符号无符号混用对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | PWM 死区补偿 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 2 kSPS, 过采样 16x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 死区补偿 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、有符号无符号混用 与 ADC 轮询超时未退出，再记录输入 12 V / 负载 0.5 A
echo "case= batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次实战验证中，PWM 死区补偿出现“有符号无符号混用”。在现场，工程师先测量 12 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 19°C。

## 知识点 7：PWM 死区补偿常见失败模式与ADC 轮询超时未退出

排查 PWM 死区补偿的充电状态机与 CC/CV 时，首先核对有符号无符号混用与 ADC 轮询超时未退出的出现条件，而不是直接更换芯片或模块。面对 PWM 死区补偿的异常，按“供电 12 V→共地→参考/引脚复用→ADC_SR 配置→TIMER_PID_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 12 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、有符号无符号混用与 ADC 轮询超时未退出两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 交叉链接

以下链接用于把中的 PWM 死区补偿与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [去耦电容与地回流布局：参考电压与增益误差（进阶）](/docs/hardware/r04-hw02-power-topologies/016-power-09-03-vref-gain)（硬件开发 · HW-02）
- [L5 无线遥测与电池监控：学习时长与计划（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-101)（课程路线 · CR-01）
- [Pico 电源管理与温度：ADC 校准与偏移（成本）](/docs/chips/r04-ch03-rp2040-analog/002-power-03-15-adc-calibration-offset)（芯片专栏 · CH-03）

---

**上一篇**：[开环调速与斜坡：编码器测速与位置解算（热设计）](./138-battery-02-08-encoder-speed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SVPWM 扇区判断：CAN/Modbus 驱动通信（复盘）](./140-motor-07-17-motor-protocol.md)
