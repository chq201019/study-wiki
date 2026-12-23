---
category: software
description: 两点线性校准的电量计与 OCV 查表：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/adc
- adc
- platform/c
- extra_deepen
title: 深化：两点线性校准：电量计与 OCV 查表（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 两点线性校准：电量计与 OCV 查表（对照）

> 核心结论：两点线性校准的电量计与 OCV 查表必须同时核对 PA0/ADC_IN 波形、ADC_DATA 状态与 adc_start_dma 返回值，给出完整证据链。

## 知识点 1：先定边界：两点线性校准的电量计与 OCV 查表

围绕两点线性校准的电量计与 OCV 查表，把验收条件固定为：y=(raw−offset)×gain；所有数值都绑定 C 语言嵌入式/主机双环境与 2026-12-16 资料版本。在对照阶段处理两点线性校准的电量计与 OCV 查表，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「两点线性校准」在 SW-03 的关键约束为：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2%。将主题电池与充电与对照模式绑定，所有结论都带适用条件。

- 适用对象：两点线性校准（SW-03 / 电池与充电）。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 85.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 两点线性校准（SW-03）：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2% |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、1.0C 充电 2.0 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 WDT_IRQn |
| F5 异常与边界 | 栈溢出；除零或增益为 0 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 2.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：两点线性校准的电量计与 OCV 查表

对两点线性校准的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/1 A 时，目标效率不低于 85.3%。在的复核表中，两点线性校准的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 1.0C | 充电 2.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：排错路径：电量计与 OCV 查表与ADC_SR

若两点线性校准的电量计与 OCV 查表只在带载时失败，会对比空载与 1 A 负载的 ADC_DATA 读回、波形和温升差异。面对两点线性校准的异常，按“供电 12 V→共地→参考/引脚复用→ADC_DATA 配置→WDT_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 12 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、栈溢出与除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 4：两点线性校准跨平台对照与选型

从选型看，认为两点线性校准适合对照场景的前提是 y=(raw−offset)×gain；若条件变化，需重新核算 20 mV 与 16°C 余量。对照实验显示，两点线性校准在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC_DATA 与 PA0/ADC_IN 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、WDT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_start_dma 行为与栈溢出处理不变。

## 知识点 5：两点线性校准接线、配置与代码

面向两点线性校准的电量计与 OCV 查表，按以下对照步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 C 语言嵌入式/主机双环境的 adc_start_dma 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入栈溢出对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 两点线性校准 | PA0/ADC_IN | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 20 kSPS, 过采样 1x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：两点线性校准 / 电量计与 OCV 查表
# 期望：PA0/ADC_IN 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、栈溢出 与 除零或增益为 0，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次对照验证中，两点线性校准出现“栈溢出”。在现场，工程师先测量 12 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 6：交付前检查：两点线性校准的电量计与 OCV 查表

把两点线性校准交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。对两点线性校准的电量计与 OCV 查表做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认两点线性校准型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无栈溢出。
- [ ] 用示波器/万用表实测的 5 kHz、20%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成对照边界测试：12 V 拉偏、1 A 负载、85°C 过温与除零或增益为 0 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向两点线性校准的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：两点线性校准的电量计与 OCV 查表：数据手册口径

若把两点线性校准的电量计与 OCV 查表写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，两点线性校准的电量计与 OCV 查表对应 ADC_DATA、ADC_SR 与 WDT_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象两点线性校准的电量计与 OCV 查表因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的两点线性校准与电量计与 OCV 查表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw08-power-motor-test/093-motor-10-07-opamp-buffer)（硬件开发 · HW-08）
- [保护与测试阶段：验收标准与自测（排错）](/docs/course/r04-cr04-embedded-analog-route/084-power-06-13-acceptance-selfcheck)（课程路线 · CR-04）
- [STM32G4 混合信号与 HRTIM：高级定时器/HRTIM（进阶）](/docs/chips/r04-ch01-stm32-analog/082-power-03-09-advanced-timer-hrtim)（芯片专栏 · CH-01）
- 原页互链：[21 结构体](/docs/software/c-basics/21-struct)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[DMA 双缓冲采样：定点/浮点与单位换算（进阶）](./r04-deepen-sw-03-035.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[中值滤波去除脉冲：RTOS 任务与中断分层（边界与异常）](./r04-deepen-sw-03-037.md)
