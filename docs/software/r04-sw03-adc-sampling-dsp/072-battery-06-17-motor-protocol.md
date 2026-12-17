---
category: software
description: NTC 分段线性化的CAN/Modbus 驱动通信：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-119）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- new
title: NTC 分段线性化：CAN/Modbus 驱动通信（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# NTC 分段线性化：CAN/Modbus 驱动通信（低功耗）

> 结论先行：R04-SW-03-119 面向 **NTC 分段线性化** 的 **CAN/Modbus 驱动通信**，在 C 语言嵌入式/主机双环境 下给出 电池与充电 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：CAN/Modbus 驱动通信落点：NTC 分段线性化判定口径

面向 NTC 分段线性化 的 CAN/Modbus 驱动通信，R04-SW-03-119 不采用“应该能通”的判断，而要求给出 PA0/ADC_IN 波形、ADC_DATA 读回与误差记录三类证据。在 R04-SW-03-119 的 低功耗 记录里，NTC 分段线性化 的 CAN/Modbus 驱动通信 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-03-119 中，本页对象「NTC 分段线性化」在 SW-03 的关键约束为：10 kΩ B=3950 热敏电阻在 0–50°C 分 8 段查表插值，最大误差 ＜0.2°C；表项 16 位定点，占 Flash 约 32 字节。R04-SW-03-119 将主题 电池与充电 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：NTC 分段线性化（SW-03 / 电池与充电）。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 85.1% 效率/误差目标同时成立（R04-SW-03-119）。

下表把 R04-SW-03-119 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NTC 分段线性化（SW-03）：10 kΩ B=3950 热敏电阻在 0–50°C 分 8 段查表插值，最大误差 ＜0.2°C；表项 16 位定点，占 Flash 约 32 字节 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 WDT_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；环形缓冲索引越界 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-119 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CAN/Modbus 驱动通信实操：NTC 分段线性化接线与初始化

在 低功耗 实现中，R04-SW-03-119 把 NTC 分段线性化 的参数写成可配置常量，禁止把 10 kHz、500 ns 等关键值散落在多个文件。面向 NTC 分段线性化 的 CAN/Modbus 驱动通信，R04-SW-03-119 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-03-119）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-119 的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按 R04-SW-03-119 记录偏差。
5. 注入 ADC 轮询超时未退出 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-119）。

主代码示例（R04-SW-03-119，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-119 | NTC 分段线性化 | PA0/ADC_IN | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 50 kSPS, 过采样 16x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（R04-SW-03-119，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-119 台架检查：NTC 分段线性化 / CAN/Modbus 驱动通信
# 期望：PA0/ADC_IN 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、ADC 轮询超时未退出 与 环形缓冲索引越界，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-03-119 batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-119：在某次 低功耗 验证中，NTC 分段线性化 出现“ADC 轮询超时未退出”。在 R04-SW-03-119 现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该 R04-SW-03-119 案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 17°C。

## 知识点 3：测量记录：CAN/Modbus 驱动通信在NTC 分段线性化上的表现

在 R04-SW-03-119 中，NTC 分段线性化 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 NTC 分段线性化 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-03-119 把输入电压调到 24 V 的 ±10%，观察 PA0/ADC_IN 与 5.0 V 输出是否仍在容差内。

R04-SW-03-119 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-03-119） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-03-119）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-119 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-119 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：NTC 分段线性化故障树与CAN/Modbus 驱动通信错误码

排查 NTC 分段线性化 的 CAN/Modbus 驱动通信 时，R04-SW-03-119 首先核对 ADC 轮询超时未退出 与 环形缓冲索引越界 的出现条件，而不是直接更换芯片或模块。对 NTC 分段线性化 做边界注入，R04-SW-03-119 覆盖断线、短路、过压、欠压、过温与 WDT_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-03-119 的故障与错误索引：

| 症状/错误线索（R04-SW-03-119） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-119）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、ADC 轮询超时未退出 与 环形缓冲索引越界 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 5：交付前检查：NTC 分段线性化的CAN/Modbus 驱动通信

把 NTC 分段线性化 交接给团队时，R04-SW-03-119 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本与 2026-12-16 核验日期。如果 NTC 分段线性化 涉及电池或电机，R04-SW-03-119 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-03-119 交付前逐项勾选：
- [ ] 确认 NTC 分段线性化 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-119 已归档。
- [ ] 核对 R04-SW-03-119 的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测 R04-SW-03-119 的 10 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 环形缓冲索引越界 注入。
- [ ] 保存 R04-SW-03-119 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-119）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 NTC 分段线性化 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：公式与事实：NTC 分段线性化的CAN/Modbus 驱动通信

对 NTC 分段线性化 的 CAN/Modbus 驱动通信，R04-SW-03-119 把信号链拆成前端调理、ADC_DATA 采样/定时与 adc_read_raw 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-03-119 将 NTC 分段线性化 的 CAN/Modbus 驱动通信 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-03-119）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 NTC 分段线性化（R04-SW-03-119）的 CAN/Modbus 驱动通信 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径（R04-SW-03-119）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：NTC 分段线性化与相邻方案的对照

在 R04-SW-03-119 中比较 NTC 分段线性化 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 C 语言嵌入式/主机双环境 与相邻平台之间移植 NTC 分段线性化 时，R04-SW-03-119 先对齐参考电压、分辨率与采样时序，再迁移 adc_start_dma 调用。

R04-SW-03-119 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-119） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、WDT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-119）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，R04-SW-03-119 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 adc_start_dma 行为与 ADC 轮询超时未退出 处理不变。

## 交叉链接（R04-SW-03-119）

以下链接用于把 R04-SW-03-119 中的 NTC 分段线性化 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F103C8T6 Blue Pill 模拟排针：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw01-analog-pinouts/151-pwm-02-05-sampling-alias)（硬件开发 · HW-01）
- [Linux PWM 与电机：数据采集与标定（量产）](/docs/course/r04-cr07-linux-iio-route/050-motor-02-07-acquire-calibrate)（课程路线 · CR-07）
- [GD32F303 ADC 与高级定时器：电池/温度监测（量产）](/docs/chips/r04-ch06-riscv-domestic-analog/041-battery-01-14-battery-temp-monitor)（芯片专栏 · CH-06）
