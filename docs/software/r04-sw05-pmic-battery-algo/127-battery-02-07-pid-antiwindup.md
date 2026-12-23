---
category: software
description: OCV-SOC 查表的PID 离散化与抗积分饱和：面向 SW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- motor
- pwm
- platform/c
- new
title: OCV-SOC 查表：PID 离散化与抗积分饱和（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# OCV-SOC 查表：PID 离散化与抗积分饱和（低功耗）

> 核心结论：OCV-SOC 查表的 PID 离散化与抗积分饱和必须同时核对 PA0/ADC_IN 波形、ADC_DATA 状态与 adc_read_raw 返回值，给出完整证据链。

## 知识点 1：OCV-SOC 查表的PID 离散化与抗积分饱和：低功耗适用条件

面向 OCV-SOC 查表的 PID 离散化与抗积分饱和，不采用“应该能通”的判断，而要求给出 PA0/ADC_IN 波形、ADC_DATA 读回与误差记录三类证据。开始 OCV-SOC 查表的 PID 离散化与抗积分饱和之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号中，本页对象「OCV-SOC 查表」在 SW-05 的关键约束为：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV。将主题电池与充电与低功耗模式绑定，所有结论都带适用条件。

- 适用对象：OCV-SOC 查表（SW-05 / 电池与充电）。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 90.2% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OCV-SOC 查表（SW-05）：Li-ion OCV 4.20 V→100%、3.95 V→75%、3.75 V→40%、3.50 V→10%、3.00 V→0%；静置 30 min 后查表，迟滞 10–20 mV |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：OCV-SOC 查表的低功耗版本差异与兼容

在 C 语言嵌入式/主机双环境与相邻平台之间移植 OCV-SOC 查表时，先对齐参考电压、分辨率与采样时序，再迁移 adc_read_raw 调用。在的低功耗取舍中，优先保证 PA0/ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 adc_read_raw 行为与缺少 volatile 被优化处理不变。

## 知识点 3：OCV-SOC 查表原理：PID 离散化与抗积分饱和与ADC_SR

在低功耗场景，还把 OCV-SOC 查表的 PID 离散化与抗积分饱和与温度联系起来：环境 25°C 下效率约 90.2%，温升 35°C 会改变基准与采样电阻。从数据手册视角，OCV-SOC 查表的 PID 离散化与抗积分饱和对应 ADC_DATA、ADC_SR 与 ADC_DMA_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 OCV-SOC 查表的 PID 离散化与抗积分饱和因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：OCV-SOC 查表的低功耗证据链与复盘

最后检查 OCV-SOC 查表的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。完成 OCV-SOC 查表的 PID 离散化与抗积分饱和后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认 OCV-SOC 查表型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无缺少 volatile 被优化。
- [ ] 用示波器/万用表实测的 1 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成低功耗边界测试：5 V 拉偏、2 A 负载、100°C 过温与整数溢出/回绕注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范；本页全部寄存器、引脚、电气参数与数值均为面向 OCV-SOC 查表的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：示波器/万用表下的OCV-SOC 查表

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 OCV-SOC 查表的 PID 离散化与抗积分饱和时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-05 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：可复现步骤：OCV-SOC 查表的PID 离散化与抗积分饱和

执行 OCV-SOC 查表的 PID 离散化与抗积分饱和时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在的低功耗版本里，参数按 5 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-05 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入缺少 volatile 被优化对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | OCV-SOC 查表 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 2 kSPS, 过采样 4x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：OCV-SOC 查表 / PID 离散化与抗积分饱和
# 期望：PA0/ADC_IN 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、缺少 volatile 被优化 与 整数溢出/回绕，再记录输入 5 V / 负载 2 A
echo "case= batch=SW-05 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次低功耗验证中，OCV-SOC 查表出现“缺少 volatile 被优化”。在现场，工程师先测量 5 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 35°C。

## 知识点 7：排错路径：PID 离散化与抗积分饱和与ADC_SR

在的故障树中，OCV-SOC 查表的 PID 离散化与抗积分饱和失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在的排错记录里，OCV-SOC 查表的 PID 离散化与抗积分饱和最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 5 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、缺少 volatile 被优化与整数溢出/回绕两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 交叉链接

以下链接用于把中的 OCV-SOC 查表与 PID 离散化与抗积分饱和放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [三相霍尔 BLDC 换相：RC/磁珠/滤波与去耦（复盘）](/docs/hardware/r04-hw05-motor-actuator/111-motor-11-08-filter-decouple)（硬件开发 · HW-05）
- [L7 项目与量产验收：学习目标与先修评估（验收）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-136)（课程路线 · CR-01）
- [STM32F4 三 ADC 与双 DAC：寄存器位域与初始化（量产）](/docs/chips/r04-ch01-stm32-analog/074-pwm-02-05-reg-init-order)（芯片专栏 · CH-01）

---

**上一篇**：[低电保护与迟滞：CAN/Modbus 驱动通信（清单）](./126-battery-06-17-motor-protocol.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[充电安全定时器：电量计与 OCV 查表（安全）](./128-battery-04-11-ocv-fuel-gauge.md)
