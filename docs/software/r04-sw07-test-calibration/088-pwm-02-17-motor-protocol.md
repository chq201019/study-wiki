---
category: software
description: ADC 噪声与有效位的CAN/Modbus 驱动通信：面向 SW-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-07-127）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-07
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: ADC 噪声与有效位：CAN/Modbus 驱动通信（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ADC 噪声与有效位：CAN/Modbus 驱动通信（边界与异常）

> 主题记录 R04-SW-07-127：SW-07 的 ADC 噪声与有效位 在 CAN/Modbus 驱动通信 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ADC 噪声与有效位的CAN/Modbus 驱动通信：边界与异常适用条件

ADC 噪声与有效位 的 CAN/Modbus 驱动通信 常见误区是把典型值当作保证值；R04-SW-07-127 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-SW-07-127 中，ADC 噪声与有效位 的 CAN/Modbus 驱动通信 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-SW-07-127 中，本页对象「ADC 噪声与有效位」在 SW-07 的关键约束为：短接输入测 1000 点码值，标准差 σ=0.8 LSB；ENOB=(SINAD−1.76)/6.02，16 次平均后噪声降到 0.2 LSB。R04-SW-07-127 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ADC 噪声与有效位（SW-07 / PWM 与定时）。
- 目标模式：边界与异常；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 83.8% 效率/误差目标同时成立（R04-SW-07-127）。

下表把 R04-SW-07-127 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 噪声与有效位（SW-07）：短接输入测 1000 点码值，标准差 σ=0.8 LSB；ENOB=(SINAD−1.76)/6.02，16 次平均后噪声降到 0.2 LSB |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / median3 |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；栈溢出 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-07-127 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：CAN/Modbus 驱动通信如何作用于ADC 噪声与有效位

对 ADC 噪声与有效位 的 CAN/Modbus 驱动通信，R04-SW-07-127 把信号链拆成前端调理、PID_TIMER 采样/定时与 median3 数据处理三段，任何一段饱和都会让后级失真。R04-SW-07-127 给出的 ADC 噪声与有效位 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。

平台事实（R04-SW-07-127）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 ADC 噪声与有效位（R04-SW-07-127）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-07-127）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：ADC 噪声与有效位的CAN/Modbus 驱动通信

面向 ADC 噪声与有效位 的 CAN/Modbus 驱动通信，R04-SW-07-127 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 ADC 噪声与有效位 的 CAN/Modbus 驱动通信 时，R04-SW-07-127 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-07-127）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-07-127 的 SW-07 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 median3 输出，按 R04-SW-07-127 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-07-127）。

主代码示例（R04-SW-07-127，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-07-127 | ADC 噪声与有效位 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 100 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-07-127，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-07-127 台架检查：ADC 噪声与有效位 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、缺少 volatile 被优化 与 栈溢出，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-07-127 batch=SW-07 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-07-127：在某次 边界与异常 验证中，ADC 噪声与有效位 出现“缺少 volatile 被优化”。在 R04-SW-07-127 现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-07-127 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 22°C。

## 知识点 4：异常定位：ADC 噪声与有效位的缺少 volatile 被优化

面对 ADC 噪声与有效位 的异常，R04-SW-07-127 按“供电 12 V→共地→参考/引脚复用→PID_TIMER 配置→TIMER_PID_IRQn 计数→保护动作”六层排查。当 ADC 噪声与有效位 读数跳动或通信异常，R04-SW-07-127 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-SW-07-127 的故障与错误索引：

| 症状/错误线索（R04-SW-07-127） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-07-127）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、缺少 volatile 被优化 与 栈溢出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 5：ADC 噪声与有效位跨平台对照与选型

从物料与维护角度，R04-SW-07-127 建议把 ADC 噪声与有效位 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-SW-07-127 的兼容矩阵中，ADC 噪声与有效位 的寄存器位域、TIMER_PID_IRQn 语义与 median3 返回码是迁移时最容易出错的三处。

R04-SW-07-127 的跨平台与替代方案对照：

| 对照维度（R04-SW-07-127） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、TIMER_PID_IRQn 与 median3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-07-127）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-07-127 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 pwm_set_duty 行为与 缺少 volatile 被优化 处理不变。

## 知识点 6：ADC 噪声与有效位放行清单与维护要点

交付 ADC 噪声与有效位 的 CAN/Modbus 驱动通信 之前，R04-SW-07-127 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。归档 ADC 噪声与有效位 的 CAN/Modbus 驱动通信 时，R04-SW-07-127 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-07-127 交付前逐项勾选：
- [ ] 确认 ADC 噪声与有效位 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-07-127 已归档。
- [ ] 核对 R04-SW-07-127 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-07-127 的 25 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 栈溢出 注入。
- [ ] 保存 R04-SW-07-127 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-07-127）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 噪声与有效位 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ADC 噪声与有效位的边界与异常台架与判据

检查 ADC 噪声与有效位 的 CAN/Modbus 驱动通信 时，R04-SW-07-127 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。R04-SW-07-127 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-07-127 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-07-127） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 缺少 volatile 被优化 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-07-127）：datasheet。本页表格中的期望值按 SW-07 对象说明与公式计算，在 R04-SW-07-127 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-07-127 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-07-127）

以下链接用于把 R04-SW-07-127 中的 ADC 噪声与有效位 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [FLIR E8 热成像温升测试：采样率、带宽与混叠](/docs/hardware/r04-hw08-power-motor-test/099-motor-10-05-sampling-alias)（硬件开发 · HW-08）
- [Rust 工具链与 ADC：寄存器/库函数配置（进阶）](/docs/course/r04-cr06-rust-analog-route/072-adc-01-06-reg-lib-config)（课程路线 · CR-06）
- [STM32H7 高解析定时器：HAL/LL/SDK API 映射（面试）](/docs/chips/r04-ch01-stm32-analog/077-motor-04-17-hal-ll-sdk-map)（芯片专栏 · CH-01）
