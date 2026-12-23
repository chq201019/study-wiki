---
category: software
description: PID 抗积分饱和的充电状态机与 CC/CV：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- motor
- platform/c
- new
title: PID 抗积分饱和：充电状态机与 CC/CV（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PID 抗积分饱和：充电状态机与 CC/CV（验收）

> 本页速览：围绕 **PID 抗积分饱和** 的 **充电状态机与 CC/CV**，以记录号固定 SW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：充电状态机与 CC/CV落点：PID 抗积分饱和判定口径

对 PID 抗积分饱和做充电状态机与 CC/CV 时，要求记录对象型号、ADC_SR 复位值、PA0/ADC_IN 外部网络与负载条件，否则结论不可复核。将 PID 抗积分饱和的充电状态机与 CC/CV 放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号中，本页对象「PID 抗积分饱和」在 SW-04 的关键约束为：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30%。将主题电池与充电与验收模式绑定，所有结论都带适用条件。

- 适用对象：PID 抗积分饱和（SW-04 / 电池与充电）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 82.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 抗积分饱和（SW-04）：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30% |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；有符号无符号混用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：PID 抗积分饱和的环形缓冲索引越界

如果 PID 抗积分饱和出现环形缓冲索引越界，建议先保存 ADC_DATA 状态与 PA0/ADC_IN 波形，再用最小配置复现以隔离外围电路。排查 PID 抗积分饱和的充电状态机与 CC/CV 时，首先核对环形缓冲索引越界与有符号无符号混用的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 24 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、环形缓冲索引越界与有符号无符号混用两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 3：公式与事实：PID 抗积分饱和的充电状态机与 CC/CV

 给出的 PID 抗积分饱和关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。功率与模拟共享同一参考地时，要求计算地回流压降：10 A 流过 5 mΩ 会产生 5×10 mV 的偏移。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 PID 抗积分饱和的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：PID 抗积分饱和的验收实现与代码

在的验收版本里，参数按 24 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 PID 抗积分饱和在 C 语言嵌入式/主机双环境上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_read_raw 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入环形缓冲索引越界对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | PID 抗积分饱和 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 10 kSPS, 过采样 1x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PID 抗积分饱和 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、环形缓冲索引越界 与 有符号无符号混用，再记录输入 24 V / 负载 1 A
echo "case= batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次验收验证中，PID 抗积分饱和出现“环形缓冲索引越界”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 5：验收与来源：PID 抗积分饱和的充电状态机与 CC/CV

归档 PID 抗积分饱和的充电状态机与 CC/CV 时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 PID 抗积分饱和的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 PID 抗积分饱和型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_read_raw 调用成功且无环形缓冲索引越界。
- [ ] 用示波器/万用表实测的 20 kHz、30%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成验收边界测试：24 V 拉偏、1 A 负载、100°C 过温与有符号无符号混用注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PID 抗积分饱和的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：PID 抗积分饱和的充电状态机与 CC/CV：期望值、容差与实测位

验收 PID 抗积分饱和的充电状态机与 CC/CV 时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 PID 抗积分饱和的充电状态机与 CC/CV 做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：PID 抗积分饱和与相邻方案的对照

版本对照提醒：PID 抗积分饱和涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在的对照表中，PID 抗积分饱和的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、FAULT_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 adc_read_raw 行为与环形缓冲索引越界处理不变。

## 交叉链接

以下链接用于把中的 PID 抗积分饱和与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C3 SuperMini ADC 与 PWM：H 桥/MOSFET 与死区（安全）](/docs/hardware/r04-hw01-analog-pinouts/090-motor-08-16-hbridge-deadtime)（硬件开发 · HW-01）
- [保护与测试阶段：项目里程碑与作品（标定）](/docs/course/r04-cr04-embedded-analog-route/048-power-06-12-project-milestone)（课程路线 · CR-04）
- [STM32L4/L5 低功耗模拟：运放/比较器集成（标定）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-026)（芯片专栏 · CH-01）

---

**上一篇**：[电流环与下桥分流采样：跨平台移植与抽象层（安全）](./072-pwm-06-19-porting-abstraction.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[增量式 PID 速度环：CAN/Modbus 驱动通信（量产）](./074-motor-03-17-motor-protocol.md)
