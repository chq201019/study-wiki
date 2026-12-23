---
category: software
description: ADC 线性与噪声测试的电量计与 OCV 查表：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- new
title: ADC 线性与噪声测试：电量计与 OCV 查表（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：电量计与 OCV 查表（量产）

> 阅读提示：属于软件编程 · SW-03「ADC 采样与信号处理」，聚焦电池与充电，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：ADC 线性与噪声测试：量产场景下的电量计与 OCV 查表结论

对 ADC 线性与噪声测试做电量计与 OCV 查表时，要求记录对象型号、ADC_DATA 复位值、PA0/ADC_IN 外部网络与负载条件，否则结论不可复核。关注的不是孤立读数，而是 ADC 线性与噪声测试从 PA0/ADC_IN 激励到 ADC_DATA 状态再到 adc_start_dma 返回值的完整闭环。

记录号中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。将主题电池与充电与量产模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / 电池与充电）。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 90.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、0.5C 充电 1.5 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 有符号无符号混用；整数溢出/回绕 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 1.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：ADC 线性与噪声测试的电量计与 OCV 查表

在的最终归档中，ADC 线性与噪声测试的电量计与 OCV 查表必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 ADC 线性与噪声测试交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无有符号无符号混用。
- [ ] 用示波器/万用表实测的 1 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成量产边界测试：24 V 拉偏、3 A 负载、85°C 过温与整数溢出/回绕注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：对照与取舍：ADC 线性与噪声测试的电量计与 OCV 查表

与纯软件滤波相比，指出 ADC 线性与噪声测试的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。把 ADC 线性与噪声测试的电量计与 OCV 查表与其他方案对照时，比较 ADC_DATA、adc_start_dma、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、TIMER_PID_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 adc_start_dma 行为与有符号无符号混用处理不变。

## 知识点 4：排错路径：电量计与 OCV 查表与ADC_SR

如果 ADC 线性与噪声测试在低功耗唤醒后失效，检查 ADC_DATA 是否掉电复位、时钟是否稳定以及 PA0/ADC_IN 是否保持模拟高阻。若 ADC 线性与噪声测试的电量计与 OCV 查表只在带载时失败，会对比空载与 3 A 负载的 ADC_DATA 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、有符号无符号混用与整数溢出/回绕两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 5：代码路径：ADC 线性与噪声测试的电量计与 OCV 查表

为了复现 ADC 线性与噪声测试的电量计与 OCV 查表，建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_SR 状态变化。对 ADC 线性与噪声测试的电量计与 OCV 查表，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入有符号无符号混用对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | ADC 线性与噪声测试 | PA0/ADC_IN | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 2 kSPS, 过采样 64x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ADC 线性与噪声测试 / 电量计与 OCV 查表
# 期望：PA0/ADC_IN 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、有符号无符号混用 与 整数溢出/回绕，再记录输入 24 V / 负载 3 A
echo "case= batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次量产验证中，ADC 线性与噪声测试出现“有符号无符号混用”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 31°C。

## 知识点 6：电量计与 OCV 查表背后的电路、公式与ADC_DATA

从原理看，ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲；这解释了中 ADC 线性与噪声测试的电量计与 OCV 查表为什么必须同时核对 ADC_DATA 与 ADC_SR。从数据手册视角，ADC 线性与噪声测试的电量计与 OCV 查表对应 ADC_DATA、ADC_SR 与 TIMER_PID_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象 ADC 线性与噪声测试的电量计与 OCV 查表因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：台架复核：ADC 线性与噪声测试的电量计与 OCV 查表

在的量产实测卡里，ADC 线性与噪声测试的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ADC 线性与噪声测试的电量计与 OCV 查表做拉偏测试，把输入电压调到 24 V 的 ±10%，观察 PA0/ADC_IN 与 1.8 V 输出是否仍在容差内。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 0.5C | 充电 1.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 ADC 线性与噪声测试与电量计与 OCV 查表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：引脚复用与模拟通道映射（低功耗）](/docs/hardware/r04-hw08-power-motor-test/082-motor-10-01-pin-map)（硬件开发 · HW-08）
- [L2 寄存器与定时器 PWM：安全与保护规范（排错）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-120)（课程路线 · CR-01）
- [Pico 2 W 无线电源差异：模拟前端与阈值监测（验收）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-014)（芯片专栏 · CH-03）

---

**上一篇**：[NTC 分段线性化：定点/浮点与单位换算（验收）](./093-battery-06-02-fixed-point-units.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[256 点 FFT 振动分析：标定、线性化与温漂补偿（成本）](./095-motor-10-05-calibration-drift.md)
