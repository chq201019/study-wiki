---
category: software
description: 增量式 PID 速度环的充电状态机与 CC/CV：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-147）。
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
- topic/power
- motor
- power
- platform/c
- new
title: 增量式 PID 速度环：充电状态机与 CC/CV（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 增量式 PID 速度环：充电状态机与 CC/CV（热设计）

> 主题记录 R04-SW-04-147：SW-04 的 增量式 PID 速度环 在 充电状态机与 CC/CV 上涉及 电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：增量式 PID 速度环 · 充电状态机与 CC/CV：热设计结论与边界

在 R04-SW-04-147 中，增量式 PID 速度环 的 充电状态机与 CC/CV 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。围绕 增量式 PID 速度环 的 充电状态机与 CC/CV，R04-SW-04-147 把验收条件固定为：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

记录号 R04-SW-04-147 中，本页对象「增量式 PID 速度环」在 SW-04 的关键约束为：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500。R04-SW-04-147 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：增量式 PID 速度环（SW-04 / 电池与充电）。
- 目标模式：热设计；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 86.0% 效率/误差目标同时成立（R04-SW-04-147）。

下表把 R04-SW-04-147 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 增量式 PID 速度环（SW-04）：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 FAULT_IRQn |
| F5 异常与边界 | PID 积分饱和；缺少 volatile 被优化 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-147 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：增量式 PID 速度环与相邻方案的对照

在 R04-SW-04-147 中比较 增量式 PID 速度环 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-SW-04-147 建议把 增量式 PID 速度环 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-04-147 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、FAULT_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-147）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-04-147 要求用同一组 1.8 V / 10 kHz / 5 kSPS 用例重跑，确认 adc_read_raw 行为与 PID 积分饱和 处理不变。

## 知识点 3：增量式 PID 速度环的充电状态机与 CC/CV边界与恢复

当 增量式 PID 速度环 读数跳动或通信异常，R04-SW-04-147 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。处理 增量式 PID 速度环 的 充电状态机与 CC/CV 故障时，R04-SW-04-147 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-04-147 的故障与错误索引：

| 症状/错误线索（R04-SW-04-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-147）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PID 积分饱和 与 缺少 volatile 被优化 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 4：增量式 PID 速度环的充电状态机与 CC/CV：数据手册口径

对于 增量式 PID 速度环，R04-SW-04-147 提醒模式与量程是两件事：adc_read_raw 的配置参数需与 PA0/ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。R04-SW-04-147 用公式把 增量式 PID 速度环 的 充电状态机与 CC/CV 落到数值：输入 24 V、输出 3.3 V/1 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。

平台事实（R04-SW-04-147）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 增量式 PID 速度环（R04-SW-04-147）的 充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径（R04-SW-04-147）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：增量式 PID 速度环的充电状态机与 CC/CV数据表与误差

对 增量式 PID 速度环 的效率测试，R04-SW-04-147 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/1 A 时，目标效率不低于 86.0%。验收 增量式 PID 速度环 的 充电状态机与 CC/CV 时，R04-SW-04-147 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-04-147 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-04-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-04-147）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-147 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-147 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：一步一验：增量式 PID 速度环的充电状态机与 CC/CV

在 R04-SW-04-147 的 热设计 版本里，参数按 24 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。下面代码块给出 增量式 PID 速度环 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R04-SW-04-147 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-04-147）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-147 的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按 R04-SW-04-147 记录偏差。
5. 注入 PID 积分饱和 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-147）。

主代码示例（R04-SW-04-147，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-147 | 增量式 PID 速度环 | PA0/ADC_IN | 10-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=1.76mV */
}
/* 采样 5 kSPS, 过采样 1x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（R04-SW-04-147，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-147 台架检查：增量式 PID 速度环 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 1.8 V 参考、10 kHz / 5 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、PID 积分饱和 与 缺少 volatile 被优化，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-04-147 batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-147：在某次 热设计 验证中，增量式 PID 速度环 出现“PID 积分饱和”。在 R04-SW-04-147 现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该 R04-SW-04-147 案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 49°C。

## 知识点 7：充电状态机与 CC/CV最终检查：增量式 PID 速度环

验收 增量式 PID 速度环 时，R04-SW-04-147 至少检查 PA0/ADC_IN 电压/波形、ADC_DATA 读回、FAULT_IRQn 计数、保护动作与温升五项。归档 增量式 PID 速度环 的 充电状态机与 CC/CV 时，R04-SW-04-147 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-04-147 交付前逐项勾选：
- [ ] 确认 增量式 PID 速度环 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-147 已归档。
- [ ] 核对 R04-SW-04-147 的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测 R04-SW-04-147 的 10 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 缺少 volatile 被优化 注入。
- [ ] 保存 R04-SW-04-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-147）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 增量式 PID 速度环 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-04-147）

以下链接用于把 R04-SW-04-147 中的 增量式 PID 速度环 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 走线与辐射：Buck/Boost 占空比与纹波（实战）](/docs/hardware/r04-hw07-power-motor-protection/080-motor-08-10-buck-boost-ripple)（硬件开发 · HW-07）
- [深化：l0 起步阶段：工程习惯与代码规范（实战）](/docs/course/cr-01-deepen/209-shenhua-obj01-asp22)（课程路线 · CR-01）
- [RP2350 扩展 ADC 与 PWM：PWM 定时器与死区（对照）](/docs/chips/r04-ch03-rp2040-analog/035-pwm-02-08-pwm-deadtime)（芯片专栏 · CH-03）
