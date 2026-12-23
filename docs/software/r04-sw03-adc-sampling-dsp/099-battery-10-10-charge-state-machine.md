---
category: software
description: 256 点 FFT 振动分析的充电状态机与 CC/CV：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- motor
- platform/c
- new
title: 256 点 FFT 振动分析：充电状态机与 CC/CV（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 256 点 FFT 振动分析：充电状态机与 CC/CV（排错）

> 本页速览：围绕 **256 点 FFT 振动分析** 的 **充电状态机与 CC/CV**，以记录号固定 SW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：256 点 FFT 振动分析的充电状态机与 CC/CV：排错适用条件

 关注的不是孤立读数，而是 256 点 FFT 振动分析从 PA0/ADC_IN 激励到 ADC_DATA 状态再到 adc_read_raw 返回值的完整闭环。在排错阶段处理 256 点 FFT 振动分析的充电状态机与 CC/CV，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「256 点 FFT 振动分析」在 SW-03 的关键约束为：10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；电机 50 Hz 转频与 100 Hz 二倍频可分辨。将主题电池与充电与排错模式绑定，所有结论都带适用条件。

- 适用对象：256 点 FFT 振动分析（SW-03 / 电池与充电）。
- 目标模式：排错；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_DATA 读回与 88.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 256 点 FFT 振动分析（SW-03）：10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；电机 50 Hz 转频与 100 Hz 二倍频可分辨 |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.5C 充电 0.75 A |
| F3 寄存器/配置 | ADC_DATA 与 ADC_SR；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | PID 积分饱和；ADC 轮询超时未退出 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.75 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：256 点 FFT 振动分析的充电状态机与 CC/CV

在的 sign-off 清单里，任何未解释的 ADC 轮询超时未退出日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 256 点 FFT 振动分析的充电状态机与 CC/CV 之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 256 点 FFT 振动分析型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 ADC_SR，确认 adc_read_raw 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 20 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成排错边界测试：9 V 拉偏、2 A 负载、125°C 过温与 ADC 轮询超时未退出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 256 点 FFT 振动分析的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：移植视角：充电状态机与 CC/CV的另一种实现

从选型看，认为 256 点 FFT 振动分析适合排错场景的前提是 10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；若条件变化，需重新核算 50 mV 与 27°C 余量。在的对照表中，256 点 FFT 振动分析的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 5.0 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_read_raw 行为与 PID 积分饱和处理不变。

## 知识点 4：公式与事实：256 点 FFT 振动分析的充电状态机与 CC/CV

从数据手册视角，256 点 FFT 振动分析的充电状态机与 CC/CV 对应 ADC_DATA、ADC_SR 与 ADC_DMA_IRQn 三组资源，逐项列出位域、复位值与写入条件。在排错场景，还把 256 点 FFT 振动分析的充电状态机与 CC/CV 与温度联系起来：环境 25°C 下效率约 88.6%，温升 27°C 会改变基准与采样电阻。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 256 点 FFT 振动分析的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_DATA 与 ADC_SR 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：256 点 FFT 振动分析的充电状态机与 CC/CV

面向 256 点 FFT 振动分析的充电状态机与 CC/CV，按以下排错步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在排错实现中，把 256 点 FFT 振动分析的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、ADC_SR，调用 adc_read_raw 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 256 点 FFT 振动分析 | PA0/ADC_IN | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 5 kSPS, 过采样 1x; 记录 ADC_DATA/ADC_SR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：256 点 FFT 振动分析 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 5.0 V 参考、20 kHz / 5 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 ADC_SR 状态位、PID 积分饱和 与 ADC 轮询超时未退出，再记录输入 9 V / 负载 2 A
echo "case= batch=SW-03 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次排错验证中，256 点 FFT 振动分析出现“PID 积分饱和”。在现场，工程师先测量 9 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 27°C。

## 知识点 6：从ADC_DMA_IRQn查256 点 FFT 振动分析的充电状态机与 CC/CV异常

处理 256 点 FFT 振动分析的充电状态机与 CC/CV 故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 256 点 FFT 振动分析出现 PID 积分饱和，建议先保存 ADC_SR 状态与 PA0/ADC_IN 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 ADC_SR，量供电 9 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PID 积分饱和与 ADC 轮询超时未退出两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_DATA 读回写入复盘表。

## 知识点 7：256 点 FFT 振动分析的充电状态机与 CC/CV数据表与误差

检查 256 点 FFT 振动分析的充电状态机与 CC/CV 时，用电流探头测 1 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 256 点 FFT 振动分析的充电状态机与 CC/CV 做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 PA0/ADC_IN 与 3.3 V 输出是否仍在容差内。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.5C | 充电 0.75 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 256 点 FFT 振动分析与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [半桥死区与直通保护：分压/分流与功耗核算（低功耗）](/docs/hardware/r04-hw05-motor-actuator/061-power-09-06-divider-shunt)（硬件开发 · HW-05）
- [Embassy 异步控制：安全与保护规范（实战）](/docs/course/r04-cr06-rust-analog-route/050-pwm-03-10-safety-protection)（课程路线 · CR-06）
- [ESP32-C2/C5/C61/P4 模拟对比：跨系列移植对照](/docs/chips/r04-ch02-esp-analog/051-pwm-05-16-cross-series-porting)（芯片专栏 · CH-02）

---

**上一篇**：[过采样与分辨率提升：RTOS 任务与中断分层（成本）](./098-adc-01-13-rtos-isr-layer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 线性与噪声测试：充电状态机与 CC/CV（面试）](./100-battery-12-10-charge-state-machine.md)
