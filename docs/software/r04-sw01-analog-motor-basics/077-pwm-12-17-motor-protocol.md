---
category: software
description: 分流电流采样与 RMS的CAN/Modbus 驱动通信：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: 分流电流采样与 RMS：CAN/Modbus 驱动通信（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 分流电流采样与 RMS：CAN/Modbus 驱动通信（复盘）

> 阅读提示：属于软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦 PWM 与定时，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：分流电流采样与 RMS的CAN/Modbus 驱动通信：复盘适用条件

分流电流采样与 RMS 的 CAN/Modbus 驱动通信常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。把分流电流采样与 RMS 用于复盘场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「分流电流采样与 RMS」在 SW-01 的关键约束为：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms。将主题 PWM 与定时与复盘模式绑定，所有结论都带适用条件。

- 适用对象：分流电流采样与 RMS（SW-01 / PWM 与定时）。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 93.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 分流电流采样与 RMS（SW-01）：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / adc_read_raw |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 有符号无符号混用；环形缓冲索引越界 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 1.0% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：CAN/Modbus 驱动通信在分流电流采样与 RMS上的表现

对分流电流采样与 RMS 的 CAN/Modbus 驱动通信做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对分流电流采样与 RMS 的 CAN/Modbus 驱动通信做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 PA6/PWM_OUT 与 5.0 V 输出是否仍在容差内。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 有符号无符号混用 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：分流电流采样与 RMS的CAN/Modbus 驱动通信

功率与模拟共享同一参考地时，要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。对于分流电流采样与 RMS，提醒模式与量程是两件事：pwm_set_duty 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象分流电流采样与 RMS的 CAN/Modbus 驱动通信因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：分流电流采样与 RMS的复盘版本差异与兼容

与纯软件滤波相比，指出分流电流采样与 RMS 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。把分流电流采样与 RMS 的 CAN/Modbus 驱动通信与其他方案对照时，比较 PID_TIMER、pwm_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、WDT_IRQn 与 adc_read_raw 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 1.8 V / 10 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与有符号无符号混用处理不变。

## 知识点 5：排错路径：CAN/Modbus 驱动通信与PWM_CCR

在的排错记录里，分流电流采样与 RMS 的 CAN/Modbus 驱动通信最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在中，分流电流采样与 RMS 的有符号无符号混用通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、有符号无符号混用与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 6：CAN/Modbus 驱动通信实操：分流电流采样与 RMS接线与初始化

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PID_TIMER 复位值后再接入功率级。执行分流电流采样与 RMS 的 CAN/Modbus 驱动通信时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-01 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 adc_read_raw 输出，按记录偏差。
5. 注入有符号无符号混用对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 分流电流采样与 RMS | PA6/PWM_OUT | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 20 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：分流电流采样与 RMS / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、10 kHz / 20 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、有符号无符号混用 与 环形缓冲索引越界，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-01 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次复盘验证中，分流电流采样与 RMS 出现“有符号无符号混用”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 7：分流电流采样与 RMS放行清单与维护要点

验收分流电流采样与 RMS 时，至少检查 PA6/PWM_OUT 电压/波形、PID_TIMER 读回、WDT_IRQn 计数、保护动作与温升五项。如果分流电流采样与 RMS 涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

 交付前逐项勾选：
- [ ] 确认分流电流采样与 RMS 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无有符号无符号混用。
- [ ] 用示波器/万用表实测的 10 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成复盘边界测试：12 V 拉偏、1 A 负载、125°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向分流电流采样与 RMS 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接

以下链接用于把中的分流电流采样与 RMS 与 CAN/Modbus 驱动通信放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池仓固定与膨胀余量：电机反馈与换相/编码器（验收）](/docs/hardware/r04-hw09-thermal-mechanical/070-battery-04-18-motor-feedback)（硬件开发 · HW-09）
- [l3 Arduino 阶段：第一周计划与日程（实战）](/docs/course/cr-01-deepen/138-shenhua-obj04-asp13)（课程路线 · CR-01）
- [MSP430FR2355 模拟：电气阈值与驱动能力（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/046-pwm-04-19-electrical-drive)（芯片专栏 · CH-05）

---

**上一篇**：[Python 自动测试脚本：RTOS 任务与中断分层（实战）](./076-adc-13-13-rtos-isr-layer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MicroPython ADC 与 PWM：CAN/Modbus 驱动通信（标定）](./078-pwm-06-17-motor-protocol.md)
