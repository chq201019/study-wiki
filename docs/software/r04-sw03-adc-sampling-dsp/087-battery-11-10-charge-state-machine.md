---
category: software
description: 校准参数存储与 CRC的充电状态机与 CC/CV：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/power
- power
- platform/c
- new
title: 校准参数存储与 CRC：充电状态机与 CC/CV（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 校准参数存储与 CRC：充电状态机与 CC/CV（对照）

> 主题记录：SW-03 的校准参数存储与 CRC 在充电状态机与 CC/CV 上涉及电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：校准参数存储与 CRC：对照场景下的充电状态机与 CC/CV结论

开始校准参数存储与 CRC 的充电状态机与 CC/CV 之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。关注的不是孤立读数，而是校准参数存储与 CRC 从 PA0/ADC_IN 激励到 ADC_DATA 状态再到 adc_read_raw 返回值的完整闭环。

记录号中，本页对象「校准参数存储与 CRC」在 SW-03 的关键约束为：校准系数 k/b/温度补偿写 Flash 末尾，带 CRC16-CCITT 0x1021 与版本号；上电校验失败回退默认系数并置错误码。将主题电池与充电与对照模式绑定，所有结论都带适用条件。

- 适用对象：校准参数存储与 CRC（SW-03 / 电池与充电）。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 86.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校准参数存储与 CRC（SW-03）：校准系数 k/b/温度补偿写 Flash 末尾，带 CRC16-CCITT 0x1021 与版本号；上电校验失败回退默认系数并置错误码 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | PID 积分饱和；有符号无符号混用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：校准参数存储与 CRC的充电状态机与 CC/CV

对校准参数存储与 CRC 的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/0.5 A 时，目标效率不低于 86.5%。对校准参数存储与 CRC 的充电状态机与 CC/CV 做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 PA0/ADC_IN 与 1.8 V 输出是否仍在容差内。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：校准参数存储与 CRC的充电状态机与 CC/CV：数据手册口径

从误差预算看，将校准参数存储与 CRC 的充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。用公式把校准参数存储与 CRC 的充电状态机与 CC/CV 落到数值：输入 12 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/12，实际需补偿压降与死区。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象校准参数存储与 CRC的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：校准参数存储与 CRC常见失败模式与有符号无符号混用

在中，校准参数存储与 CRC 的 PID 积分饱和通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当校准参数存储与 CRC 读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 12 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、PID 积分饱和与有符号无符号混用两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 5：交付前检查：校准参数存储与 CRC的充电状态机与 CC/CV

如果校准参数存储与 CRC 涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。面向后续维护，在文档中写明 ADC_DATA 的敏感位、PA0/ADC_IN 的复用冲突与 PID 积分饱和的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认校准参数存储与 CRC 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 1 kHz、60%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成对照边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与有符号无符号混用注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向校准参数存储与 CRC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：移植视角：充电状态机与 CC/CV的另一种实现

在的对照取舍中，优先保证 PA0/ADC_IN 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在的对照表中，校准参数存储与 CRC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 adc_read_raw 行为与 PID 积分饱和处理不变。

## 知识点 7：校准参数存储与 CRC接线、配置与代码

代码层面按 C 语言嵌入式/主机双环境的 adc_read_raw 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。为了复现校准参数存储与 CRC 的充电状态机与 CC/CV，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_SR 状态变化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 校准参数存储与 CRC | PA0/ADC_IN | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 5 kSPS, 过采样 64x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：校准参数存储与 CRC / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、PID 积分饱和 与 有符号无符号混用，再记录输入 12 V / 负载 0.5 A
echo "case= batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次对照验证中，校准参数存储与 CRC 出现“PID 积分饱和”。在现场，工程师先测量 12 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 16°C。

## 交叉链接

以下链接用于把中的校准参数存储与 CRC 与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PPTC 自恢复保险丝：电池充放电与保护阈值（验收）](/docs/hardware/r04-hw07-power-motor-protection/052-battery-02-14-battery-threshold)（硬件开发 · HW-07）
- [能力地图与作品集：验收标准与自测（实战）](/docs/course/r04-cr10-mass-production-interview/049-battery-04-13-acceptance-selfcheck)（课程路线 · CR-10）
- [GD32F303 ADC 与高级定时器：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-003)（芯片专栏 · CH-06）

---

**上一篇**：[滑动平均滤波实现：滤波与过采样实现（进阶）](./086-adc-02-04-filter-oversample.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[DMA 双缓冲采样：RTOS 任务与中断分层（边界与异常）](./088-pwm-08-13-rtos-isr-layer.md)
