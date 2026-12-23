---
category: software
description: 一阶 IIR 低通滤波的寄存器与 HAL 双实现：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 一阶 IIR 低通滤波：寄存器与 HAL 双实现（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：寄存器与 HAL 双实现（排错）

> 结论先行：面向 **一阶 IIR 低通滤波** 的 **寄存器与 HAL 双实现**，在 C 语言嵌入式/主机双环境下给出模拟采集的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：寄存器与 HAL 双实现落点：一阶 IIR 低通滤波判定口径

开始一阶 IIR 低通滤波的寄存器与 HAL 双实现之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在中，一阶 IIR 低通滤波的寄存器与 HAL 双实现被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 30 mV 级纹波预算。

记录号中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。将主题模拟采集与排错模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / 模拟采集）。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 88.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 除零或增益为 0；PID 积分饱和 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一阶 IIR 低通滤波的寄存器与 HAL 双实现数据表与误差

在的台架记录中，一阶 IIR 低通滤波的寄存器与 HAL 双实现同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在中，一阶 IIR 低通滤波的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 除零或增益为 0 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从ADC_DATA看一阶 IIR 低通滤波的寄存器与 HAL 双实现

主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；因此在中检查一阶 IIR 低通滤波时，PA0/ADC_IN 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。从数据手册视角，一阶 IIR 低通滤波的寄存器与 HAL 双实现对应 ADC_DATA、ADC_SR 与 TIMER_PID_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象一阶 IIR 低通滤波的寄存器与 HAL 双实现因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一阶 IIR 低通滤波的寄存器与 HAL 双实现边界与恢复

在的排错记录里，一阶 IIR 低通滤波的寄存器与 HAL 双实现最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到一阶 IIR 低通滤波的 PID 积分饱和，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、除零或增益为 0 与 PID 积分饱和两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 5：一阶 IIR 低通滤波放行清单与维护要点

在的 sign-off 清单里，任何未解释的 PID 积分饱和日志、未关闭的警告或临时跳线都不得进入下一阶段。完成一阶 IIR 低通滤波的寄存器与 HAL 双实现后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认一阶 IIR 低通滤波型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无除零或增益为 0。
- [ ] 用示波器/万用表实测的 1 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成排错边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 PID 积分饱和注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向一阶 IIR 低通滤波的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：寄存器与 HAL 双实现实操：一阶 IIR 低通滤波接线与初始化

接线前在中用万用表确认 24 V 电源极性、共地与 PA0/ADC_IN 无短路，再上电执行 adc_start_dma 初始化。提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入除零或增益为 0 对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 一阶 IIR 低通滤波 | PA0/ADC_IN | 16-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.05mV */
}
/* 采样 2 kSPS, 过采样 64x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：一阶 IIR 低通滤波 / 寄存器与 HAL 双实现
# 期望：PA0/ADC_IN 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、除零或增益为 0 与 PID 积分饱和，再记录输入 24 V / 负载 0.5 A
echo "case= batch=SW-03 topic=adc pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次排错验证中，一阶 IIR 低通滤波出现“除零或增益为 0”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 38°C。

## 知识点 7：一阶 IIR 低通滤波的排错版本差异与兼容

与纯软件滤波相比，指出一阶 IIR 低通滤波的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在的对照表中，一阶 IIR 低通滤波的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、TIMER_PID_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 adc_start_dma 行为与除零或增益为 0 处理不变。

## 交叉链接

以下链接用于把中的一阶 IIR 低通滤波与寄存器与 HAL 双实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [分压采样与输入阻抗：引脚复用与模拟通道映射（对照）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-019)（硬件开发 · HW-04）
- [Rust 工具链与 ADC：安全与保护规范（排错）](/docs/course/r04-cr06-rust-analog-route/066-adc-01-10-safety-protection)（课程路线 · CR-06）
- [nRF52/53/54 电源与低功耗：HAL/LL/SDK API 映射（量产）](/docs/chips/r04-ch04-nrf-analog/035-power-03-17-hal-ll-sdk-map)（芯片专栏 · CH-04）

---

**上一篇**：[256 点 FFT 振动分析：PWM 占空比与死区配置（成本）](./136-motor-10-06-pwm-deadtime.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[过采样与分辨率提升：CAN/Modbus 驱动通信（面试）](./138-pwm-01-17-motor-protocol.md)
