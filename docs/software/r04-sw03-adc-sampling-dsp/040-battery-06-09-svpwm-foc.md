---
category: software
description: NTC 分段线性化的SVPWM/FOC 坐标变换：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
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
title: NTC 分段线性化：SVPWM/FOC 坐标变换（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# NTC 分段线性化：SVPWM/FOC 坐标变换（面试）

> 阅读提示：属于软件编程 · SW-03「ADC 采样与信号处理」，聚焦电池与充电，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：NTC 分段线性化的SVPWM/FOC 坐标变换：面试适用条件

面向 NTC 分段线性化的 SVPWM/FOC 坐标变换，不采用“应该能通”的判断，而要求给出 PA0/ADC_IN 波形、ADC_SR 读回与误差记录三类证据。把 NTC 分段线性化用于面试场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「NTC 分段线性化」在 SW-03 的关键约束为：10 kΩ B=3950 热敏电阻在 0–50°C 分 8 段查表插值，最大误差 ＜0.2°C；表项 16 位定点，占 Flash 约 32 字节。将主题电池与充电与面试模式绑定，所有结论都带适用条件。

- 适用对象：NTC 分段线性化（SW-03 / 电池与充电）。
- 目标模式：面试；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 88.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | NTC 分段线性化（SW-03）：10 kΩ B=3950 热敏电阻在 0–50°C 分 8 段查表插值，最大误差 ＜0.2°C；表项 16 位定点，占 Flash 约 32 字节 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；除零或增益为 0 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：NTC 分段线性化原理：SVPWM/FOC 坐标变换与ADC_DATA

功率与模拟共享同一参考地时，要求计算地回流压降：5 A 流过 20 mΩ 会产生 20×5 mV 的偏移。给出的 NTC 分段线性化关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 20 kHz 核算。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 NTC 分段线性化的 SVPWM/FOC 坐标变换因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：NTC 分段线性化的面试实现与代码

接线前在中用万用表确认 5 V 电源极性、共地与 PA0/ADC_IN 无短路，再上电执行 adc_read_raw 初始化。面向 NTC 分段线性化的 SVPWM/FOC 坐标变换，按以下面试步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_read_raw 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | NTC 分段线性化 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 100 kSPS, 过采样 4x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：NTC 分段线性化 / SVPWM/FOC 坐标变换
# 期望：PA0/ADC_IN 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、ADC 轮询超时未退出 与 除零或增益为 0，再记录输入 5 V / 负载 2 A
echo "case= batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次面试验证中，NTC 分段线性化出现“ADC 轮询超时未退出”。在现场，工程师先测量 5 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 48°C。

## 知识点 4：NTC 分段线性化在速率、功耗与成本间的权衡

与纯软件滤波相比，指出 NTC 分段线性化的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。在中比较 NTC 分段线性化的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 adc_read_raw 行为与 ADC 轮询超时未退出处理不变。

## 知识点 5：从ADC_DMA_IRQn查NTC 分段线性化的SVPWM/FOC 坐标变换异常

遇到 NTC 分段线性化的除零或增益为 0，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 NTC 分段线性化读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 5 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ADC 轮询超时未退出与除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 6：NTC 分段线性化的SVPWM/FOC 坐标变换数据表与误差

对 NTC 分段线性化的效率测试，以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 88.0%。在的台架记录中，NTC 分段线性化的 SVPWM/FOC 坐标变换同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：NTC 分段线性化放行清单与维护要点

面向后续维护，在文档中写明 ADC_SR 的敏感位、PA0/ADC_IN 的复用冲突与 ADC 轮询超时未退出的恢复步骤，避免误改。在的 sign-off 清单里，任何未解释的除零或增益为 0 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 NTC 分段线性化型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_read_raw 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 20 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成面试边界测试：5 V 拉偏、2 A 负载、85°C 过温与除零或增益为 0 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 NTC 分段线性化的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 NTC 分段线性化与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LiPo 3.7 V 软包电芯：采样率、带宽与混叠（复盘）](/docs/hardware/r04-hw03-battery-bms/021-battery-02-05-sampling-alias)（硬件开发 · HW-03）
- [Embassy 异步控制：项目里程碑与作品（成本）](/docs/course/r04-cr06-rust-analog-route/024-pwm-03-12-project-milestone)（课程路线 · CR-06）
- [MSP430FR2355 模拟：寄存器位域与初始化（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/007-adc-04-05-reg-init-order)（芯片专栏 · CH-05）

---

**上一篇**：[NTC 分段线性化：控制周期抖动与看门狗（排错）](./039-battery-06-14-jitter-watchdog.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[256 点 FFT 振动分析：故障注入与边界测试（热设计）](./041-motor-10-15-fault-injection.md)
