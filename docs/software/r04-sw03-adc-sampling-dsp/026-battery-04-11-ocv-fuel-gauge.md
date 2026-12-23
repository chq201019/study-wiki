---
category: software
description: 一阶 IIR 低通滤波的电量计与 OCV 查表：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 一阶 IIR 低通滤波：电量计与 OCV 查表（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：电量计与 OCV 查表（进阶）

> 先看结论：一阶 IIR 低通滤波在进阶场景下做电量计与 OCV 查表，关键不是单次读数，而是 ADC_DATA、PA0/ADC_IN 与 WDT_IRQn 三者同时可复现。

## 知识点 1：一阶 IIR 低通滤波 · 电量计与 OCV 查表：进阶结论与边界

一阶 IIR 低通滤波的电量计与 OCV 查表常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在进阶阶段处理一阶 IIR 低通滤波的电量计与 OCV 查表，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。将主题电池与充电与进阶模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / 电池与充电）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 83.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 WDT_IRQn |
| F5 异常与边界 | 整数溢出/回绕；栈溢出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：一阶 IIR 低通滤波的电量计与 OCV 查表

 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向一阶 IIR 低通滤波的电量计与 OCV 查表，按以下进阶步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_start_dma 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入整数溢出/回绕对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 一阶 IIR 低通滤波 | PA0/ADC_IN | 10-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 整数溢出/回绕 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=2.444mV */
}
/* 采样 20 kSPS, 过采样 16x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：一阶 IIR 低通滤波 / 电量计与 OCV 查表
# 期望：PA0/ADC_IN 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、整数溢出/回绕 与 栈溢出，再记录输入 24 V / 负载 5 A
echo "case= batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次进阶验证中，一阶 IIR 低通滤波出现“整数溢出/回绕”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 30°C。

## 知识点 3：电量计与 OCV 查表最终检查：一阶 IIR 低通滤波

验收一阶 IIR 低通滤波时，至少检查 PA0/ADC_IN 电压/波形、ADC_DATA 读回、WDT_IRQn 计数、保护动作与温升五项。完成一阶 IIR 低通滤波的电量计与 OCV 查表后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认一阶 IIR 低通滤波型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_start_dma 调用成功且无整数溢出/回绕。
- [ ] 用示波器/万用表实测的 10 kHz、80%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成进阶边界测试：24 V 拉偏、5 A 负载、100°C 过温与栈溢出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向一阶 IIR 低通滤波的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：对照与取舍：一阶 IIR 低通滤波的电量计与 OCV 查表

从选型看，认为一阶 IIR 低通滤波适合进阶场景的前提是 α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；若条件变化，需重新核算 80 mV 与 30°C 余量。把一阶 IIR 低通滤波的电量计与 OCV 查表与其他方案对照时，比较 ADC_DATA、adc_start_dma、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、WDT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 adc_start_dma 行为与整数溢出/回绕处理不变。

## 知识点 5：一阶 IIR 低通滤波常见失败模式与栈溢出

如果一阶 IIR 低通滤波出现整数溢出/回绕，建议先保存 ADC_SR 状态与 PA0/ADC_IN 波形，再用最小配置复现以隔离外围电路。在中，一阶 IIR 低通滤波的整数溢出/回绕通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 24 V | 按初始化顺序修复并回归 |
| 整数溢出/回绕 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、整数溢出/回绕与栈溢出两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 6：台架复核：一阶 IIR 低通滤波的电量计与 OCV 查表

测量一阶 IIR 低通滤波的电量计与 OCV 查表时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对一阶 IIR 低通滤波的电量计与 OCV 查表做拉偏测试，把输入电压调到 24 V 的 ±10%，观察 PA0/ADC_IN 与 3.3 V 输出是否仍在容差内。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从ADC_DATA看一阶 IIR 低通滤波的电量计与 OCV 查表

对一阶 IIR 低通滤波的电量计与 OCV 查表，把信号链拆成前端调理、ADC_DATA 采样/定时与 adc_read_raw 数据处理三段，任何一段饱和都会让后级失真。用公式把一阶 IIR 低通滤波的电量计与 OCV 查表落到数值：输入 24 V、输出 3.3 V/5 A 时，理想占空比约 3.3/24，实际需补偿压降与死区。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象一阶 IIR 低通滤波的电量计与 OCV 查表因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的一阶 IIR 低通滤波与电量计与 OCV 查表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [K 型热电偶与 MAX31855：输入阻抗与采样保持核算（复盘）](/docs/hardware/r04-hw06-sensor-analog/154-power-03-02-input-impedance)（硬件开发 · HW-06）
- [L6–L7 系统与量产导学：数据采集与标定（低功耗）](/docs/course/r04-cr03-level-guides/016-battery-03-07-acquire-calibrate)（课程路线 · CR-03）
- [ESP32-C6 ADC 与 Wi-Fi 6：HAL/LL/SDK API 映射（验收）](/docs/chips/r04-ch02-esp-analog/036-battery-04-17-hal-ll-sdk-map)（芯片专栏 · CH-02）

---

**上一篇**：[两点线性校准：低电/过流/过温保护状态机（标定）](./025-adc-05-12-protection-fsm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[256 点 FFT 振动分析：CAN/Modbus 驱动通信（对照）](./027-motor-10-17-motor-protocol.md)
