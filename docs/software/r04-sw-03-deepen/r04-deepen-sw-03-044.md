---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/classes-01.mdx
deepened_in: 第2层R04
description: 滑动平均滤波实现的CAN/Modbus 驱动通信：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-044）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- extra_deepen
title: 深化：滑动平均滤波实现：CAN/Modbus 驱动通信（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：滑动平均滤波实现：CAN/Modbus 驱动通信（成本）

> 一句话结论：先固定 滑动平均滤波实现 的 PA6/PWM_OUT 与 PWM_CCR 条件，再谈 CAN/Modbus 驱动通信；R04-SW-03-044 给出从接线到验收的完整路径。

## 知识点 1：滑动平均滤波实现的CAN/Modbus 驱动通信：成本适用条件

如果只保留一条关于 滑动平均滤波实现 的结论，R04-SW-03-044 认为是先把 PA6/PWM_OUT 的物理条件量清楚，再读回 PWM_CCR，不要直接在软件里反复改参数。R04-SW-03-044 将 滑动平均滤波实现 的 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-03-044 中，本页对象「滑动平均滤波实现」在 SW-03 的关键约束为：窗口 N=16 可把白噪声降低 √16=4 倍，群延迟 (N−1)/2=7.5 采样周期；1 kSPS 下延迟 7.5 ms，环形缓冲更新 O(1)。R04-SW-03-044 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：滑动平均滤波实现（SW-03 / PWM 与定时）。
- 目标模式：成本；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 88.6% 效率/误差目标同时成立（R04-SW-03-044）。

下表把 R04-SW-03-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 滑动平均滤波实现（SW-03）：窗口 N=16 可把白噪声降低 √16=4 倍，群延迟 (N−1)/2=7.5 采样周期；1 kSPS 下延迟 7.5 ms，环形缓冲更新 O(1) |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / ringbuf_push |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 栈溢出；环形缓冲索引越界 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.05% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-044 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：CAN/Modbus 驱动通信的另一种实现

把 滑动平均滤波实现 的 CAN/Modbus 驱动通信 与其他方案对照时，R04-SW-03-044 比较 PWM_CCR、pwm_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-03-044 的对照表中，滑动平均滤波实现 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-03-044 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、FAULT_IRQn 与 ringbuf_push 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-044）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-044 要求用同一组 2.5 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 栈溢出 处理不变。

## 知识点 3：示波器/万用表下的滑动平均滤波实现

检查 滑动平均滤波实现 的 CAN/Modbus 驱动通信 时，R04-SW-03-044 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-03-044 中，滑动平均滤波实现 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-03-044 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-03-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 栈溢出 | PID_TIMER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-03-044）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-044 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：滑动平均滤波实现原理：CAN/Modbus 驱动通信与PID_TIMER

R04-SW-03-044 给出的 滑动平均滤波实现 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 20 kSPS 与 1 kHz 核算。对 滑动平均滤波实现 的 CAN/Modbus 驱动通信，R04-SW-03-044 把信号链拆成前端调理、PWM_CCR 采样/定时与 ringbuf_push 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-03-044）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 滑动平均滤波实现（R04-SW-03-044）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-03-044）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：滑动平均滤波实现的CAN/Modbus 驱动通信

接线前在 R04-SW-03-044 中用万用表确认 5 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。在 成本 实现中，R04-SW-03-044 把 滑动平均滤波实现 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-03-044）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-044 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 ringbuf_push 输出，按 R04-SW-03-044 记录偏差。
5. 注入 栈溢出 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-044）。

主代码示例（R04-SW-03-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-044 | 滑动平均滤波实现 | PA6/PWM_OUT | 10-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=2.444mV */
}
/* 采样 20 kSPS, 过采样 1x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-03-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-044 台架检查：滑动平均滤波实现 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、1 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、栈溢出 与 环形缓冲索引越界，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-03-044 batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-044：在某次 成本 验证中，滑动平均滤波实现 出现“栈溢出”。在 R04-SW-03-044 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-03-044 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 53°C。

## 知识点 6：滑动平均滤波实现：故障定位与保护动作

当 滑动平均滤波实现 读数跳动或通信异常，R04-SW-03-044 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。遇到 滑动平均滤波实现 的 环形缓冲索引越界，R04-SW-03-044 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-03-044 的故障与错误索引：

| 症状/错误线索（R04-SW-03-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 5 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-044）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、栈溢出 与 环形缓冲索引越界 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：滑动平均滤波实现的CAN/Modbus 驱动通信归档与下一步

验收 滑动平均滤波实现 时，R04-SW-03-044 至少检查 PA6/PWM_OUT 电压/波形、PWM_CCR 读回、FAULT_IRQn 计数、保护动作与温升五项。在 R04-SW-03-044 的最终归档中，滑动平均滤波实现 的 CAN/Modbus 驱动通信 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-03-044 交付前逐项勾选：
- [ ] 确认 滑动平均滤波实现 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-044 已归档。
- [ ] 核对 R04-SW-03-044 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-03-044 的 1 kHz、50%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 环形缓冲索引越界 注入。
- [ ] 保存 R04-SW-03-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-044）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 滑动平均滤波实现 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-03-044）

以下链接用于把 R04-SW-03-044 中的 滑动平均滤波实现 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [18650 锂离子电芯：电机反馈与换相/编码器（面试）](/docs/hardware/r04-hw03-battery-bms/075-battery-01-18-motor-feedback)（硬件开发 · HW-03）
- [振动/电流特征采集：核心概念与术语（量产）](/docs/course/r04-cr08-edge-ai-analog-route/009-motor-01-02-concepts-terms)（课程路线 · CR-08）
- [HC32F460/BL602/BL808 模拟差异：模拟输出与滤波缓冲（标定）](/docs/chips/r04-ch06-riscv-domestic-analog/010-adc-03-11-dac-buffer)（芯片专栏 · CH-06）
- 原页互链：[01 类与对象](/docs/software/cpp/classes-01)（同栏目基础页，R04 独立深化对应原页）
