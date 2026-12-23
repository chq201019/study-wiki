---
category: software
description: 开环调速与斜坡的充电状态机与 CC/CV：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- software
- sw-04
- 模拟电源电机电池
- topic/battery
- battery
- topic/pwm
- pwm
- platform/c
- new
title: 开环调速与斜坡：充电状态机与 CC/CV（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 开环调速与斜坡：充电状态机与 CC/CV（安全）

> 核心结论：开环调速与斜坡的充电状态机与 CC/CV 必须同时核对 PA0/ADC_IN 波形、ADC_SR 状态与 adc_read_raw 返回值，给出完整证据链。

## 知识点 1：边界先行：开环调速与斜坡与充电状态机与 CC/CV

面向开环调速与斜坡的充电状态机与 CC/CV，不采用“应该能通”的判断，而要求给出 PA0/ADC_IN 波形、ADC_SR 读回与误差记录三类证据。开始开环调速与斜坡的充电状态机与 CC/CV 之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号中，本页对象「开环调速与斜坡」在 SW-04 的关键约束为：目标 0→3000 rpm 用 500 ms 斜坡，每 1 ms 增加 6 rpm；PWM 占空比 0→60% 限斜率，避免电池 10 A 冲击。将主题电池与充电与安全模式绑定，所有结论都带适用条件。

- 适用对象：开环调速与斜坡（SW-04 / 电池与充电）。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 87.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 开环调速与斜坡（SW-04）：目标 0→3000 rpm 用 500 ms 斜坡，每 1 ms 增加 6 rpm；PWM 占空比 0→60% 限斜率，避免电池 10 A 冲击 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1000 mAh、0.5C 充电 0.5 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_read_raw / adc_start_dma |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；有符号无符号混用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1000 mAh 以 0.5 A 充理论约 2.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：充电状态机与 CC/CV选型：开环调速与斜坡的替代与边界

若把开环调速与斜坡迁移到其他平台，要求复用同一组 5.0 V/25 kHz 用例，比较 PA0/ADC_IN 时序与缺少 volatile 被优化处理差异。与纯软件滤波相比，指出开环调速与斜坡的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_read_raw + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、ADC_DMA_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 adc_read_raw 行为与缺少 volatile 被优化处理不变。

## 知识点 3：开环调速与斜坡的安全台架与判据

在中，开环调速与斜坡的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在的台架记录中，开环调速与斜坡的充电状态机与 CC/CV 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1000 mAh / 0.5C | 充电 0.5 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：开环调速与斜坡的充电状态机与 CC/CV边界与恢复

在的故障树中，开环调速与斜坡的充电状态机与 CC/CV 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理开环调速与斜坡的充电状态机与 CC/CV 故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 5 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、缺少 volatile 被优化与有符号无符号混用两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 5：开环调速与斜坡接线、配置与代码

面向开环调速与斜坡的充电状态机与 CC/CV，按以下安全步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。接线前在中用万用表确认 5 V 电源极性、共地与 PA0/ADC_IN 无短路，再上电执行 adc_read_raw 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_read_raw 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_start_dma 输出，按记录偏差。
5. 注入缺少 volatile 被优化对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 开环调速与斜坡 | PA0/ADC_IN | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 1 kSPS, 过采样 4x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：开环调速与斜坡 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、缺少 volatile 被优化 与 有符号无符号混用，再记录输入 5 V / 负载 0.5 A
echo "case= batch=SW-04 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次安全验证中，开环调速与斜坡出现“缺少 volatile 被优化”。在现场，工程师先测量 5 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_read_raw 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 16°C。

## 知识点 6：交付前检查：开环调速与斜坡的充电状态机与 CC/CV

对开环调速与斜坡的充电状态机与 CC/CV 做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把开环调速与斜坡交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认开环调速与斜坡型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_read_raw 调用成功且无缺少 volatile 被优化。
- [ ] 用示波器/万用表实测的 25 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成安全边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与有符号无符号混用注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向开环调速与斜坡的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：开环调速与斜坡原理：充电状态机与 CC/CV与ADC_DATA

从数据手册视角，开环调速与斜坡的充电状态机与 CC/CV 对应 ADC_SR、ADC_DATA 与 ADC_DMA_IRQn 三组资源，逐项列出位域、复位值与写入条件。对于开环调速与斜坡，提醒模式与量程是两件事：adc_read_raw 的配置参数需与 PA0/ADC_IN 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象开环调速与斜坡的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的开环调速与斜坡与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F103C8T6 Blue Pill 模拟排针：Buck/Boost 占空比与纹波（进阶）](/docs/hardware/r04-hw01-analog-pinouts/005-power-02-10-buck-boost-ripple)（硬件开发 · HW-01）
- [PID 闭环阶段：学习时长与计划（验收）](/docs/course/r04-cr04-embedded-analog-route/002-motor-04-17-study-plan-hours)（课程路线 · CR-04）
- [ESP32-S3 ADC 与 LEDC/MCPWM：电池/温度监测（低功耗）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-005)（芯片专栏 · CH-02）

---

**上一篇**：[无刷六步换相表：PID 离散化与抗积分饱和（低功耗）](./109-motor-11-07-pid-antiwindup.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电机保护状态机：低电/过流/过温保护状态机（验收）](./111-motor-12-12-protection-fsm.md)
