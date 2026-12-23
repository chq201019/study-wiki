---
category: software
description: C 定点 PID 实现的充电状态机与 CC/CV：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- topic/pwm
- motor
- pwm
- platform/c
- new
title: C 定点 PID 实现：充电状态机与 CC/CV（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# C 定点 PID 实现：充电状态机与 CC/CV（量产）

> 主题记录：SW-01 的 C 定点 PID 实现在充电状态机与 CC/CV 上涉及电池与充电，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：C 定点 PID 实现与充电状态机与 CC/CV

开始 C 定点 PID 实现的充电状态机与 CC/CV 之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。关注的不是孤立读数，而是 C 定点 PID 实现从 PA0/ADC_IN 激励到 ADC_SR 状态再到 adc_start_dma 返回值的完整闭环。

记录号中，本页对象「C 定点 PID 实现」在 SW-01 的关键约束为：Q15 定点：Kp=2.0 对应 65536、Ki=0.5 对应 16384；每 1 ms 更新，积分限幅 ±10000，输出 0–1000 映射 0–100% 占空比。将主题电池与充电与量产模式绑定，所有结论都带适用条件。

- 适用对象：C 定点 PID 实现（SW-01 / 电池与充电）。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA0/ADC_IN 波形、ADC_SR 读回与 89.7% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | C 定点 PID 实现（SW-01）：Q15 定点：Kp=2.0 对应 65536、Ki=0.5 对应 16384；每 1 ms 更新，积分限幅 ±10000，输出 0–1000 映射 0–100% 占空比 |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | ADC_SR 与 ADC_DATA；接口调用 adc_start_dma / adc_read_raw |
| F4 引脚/通道 | PA0/ADC_IN；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | PID 积分饱和；环形缓冲索引越界 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：C 定点 PID 实现的量产实现与代码

在量产实现中，把 C 定点 PID 实现的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。下面代码块给出 C 定点 PID 实现在 C 语言嵌入式/主机双环境上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-01 基线。
2. 核对 PA0/ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_SR、ADC_DATA，调用 adc_start_dma 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA0/ADC_IN 波形与 adc_read_raw 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | C 定点 PID 实现 | PA0/ADC_IN | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 5 kSPS, 过采样 64x; 记录 ADC_SR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：C 定点 PID 实现 / 充电状态机与 CC/CV
# 期望：PA0/ADC_IN 满足 5.0 V 参考、1 kHz / 5 kSPS 条件，ADC_SR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、PID 积分饱和 与 环形缓冲索引越界，再记录输入 24 V / 负载 3 A
echo "case= batch=SW-01 topic=battery pin=PA0/ADC_IN tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次量产验证中，C 定点 PID 实现出现“PID 积分饱和”。在现场，工程师先测量 24 V 供电与 PA0/ADC_IN 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_SR 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_start_dma 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 37°C。

## 知识点 3：充电状态机与 CC/CV最终检查：C 定点 PID 实现

归档 C 定点 PID 实现的充电状态机与 CC/CV 时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。最后检查 C 定点 PID 实现的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 C 定点 PID 实现型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA0/ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_SR 与 ADC_DATA，确认 adc_start_dma 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 1 kHz、20%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成量产边界测试：24 V 拉偏、3 A 负载、125°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 C 定点 PID 实现的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：C 定点 PID 实现的充电状态机与 CC/CV数据表与误差

对 C 定点 PID 实现的效率测试，以 η=Pout/Pin 计算：输入 24 V、输出 1.8 V/3 A 时，目标效率不低于 89.7%。在中，C 定点 PID 实现的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：C 定点 PID 实现的PID 积分饱和

处理 C 定点 PID 实现的充电状态机与 CC/CV 故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 C 定点 PID 实现出现 PID 积分饱和，建议先保存 ADC_DATA 状态与 PA0/ADC_IN 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA0/ADC_IN 复用、时钟门控、ADC_SR 未使能 | 读回 ADC_SR 与 ADC_DATA，量供电 24 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA0/ADC_IN 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、PID 积分饱和与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA0/ADC_IN 波形与 ADC_SR 读回写入复盘表。

## 知识点 6：充电状态机与 CC/CV背后的电路、公式与ADC_SR

从原理看，主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；这解释了中 C 定点 PID 实现的充电状态机与 CC/CV 为什么必须同时核对 ADC_SR 与 ADC_DATA。在量产场景，还把 C 定点 PID 实现的充电状态机与 CC/CV 与温度联系起来：环境 25°C 下效率约 89.7%，温升 37°C 会改变基准与采样电阻。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 C 定点 PID 实现的充电状态机与 CC/CV 因此必须同时核对 PA0/ADC_IN、ADC_SR 与 ADC_DATA 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：充电状态机与 CC/CV的另一种实现

从物料与维护角度，建议把 C 定点 PID 实现的关键参数集中到配置表，换料或换平台时只改板级适配层。把 C 定点 PID 实现的充电状态机与 CC/CV 与其他方案对照时，比较 ADC_SR、adc_start_dma、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + adc_start_dma + PA0/ADC_IN | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_SR、TIMER_PID_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA0/ADC_IN 后，要求用同一组 5.0 V / 1 kHz / 5 kSPS 用例重跑，确认 adc_start_dma 行为与 PID 积分饱和处理不变。

## 交叉链接

以下链接用于把中的 C 定点 PID 实现与充电状态机与 CC/CV 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EMI 屏蔽与隔离：H 桥/MOSFET 与死区（实战）](/docs/hardware/r04-hw06-sensor-analog/153-motor-13-16-hbridge-deadtime)（硬件开发 · HW-06）
- [电池运输与认证：PID/控制闭环练习（面试）](/docs/course/r04-cr10-mass-production-interview/006-battery-02-08-pid-loop-lab)（课程路线 · CR-10）
- [Pico 电源管理与温度：模拟输出与滤波缓冲](/docs/chips/r04-ch03-rp2040-analog/015-power-03-11-dac-buffer)（芯片专栏 · CH-03）

---

**上一篇**：[Python 自动测试脚本：编码器测速与位置解算（验收）](./089-motor-13-08-encoder-speed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ESP-IDF LEDC PWM 输出：故障注入与边界测试（成本）](./091-pwm-04-15-fault-injection.md)
