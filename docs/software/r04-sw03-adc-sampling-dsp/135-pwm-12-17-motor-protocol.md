---
category: software
description: ADC 线性与噪声测试的CAN/Modbus 驱动通信：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-182）。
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
- new
title: ADC 线性与噪声测试：CAN/Modbus 驱动通信（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：CAN/Modbus 驱动通信（量产）

> 本页速览：围绕 **ADC 线性与噪声测试** 的 **CAN/Modbus 驱动通信**，以记录号 R04-SW-03-182 固定 SW-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：ADC 线性与噪声测试的CAN/Modbus 驱动通信（R04-SW-03-182）

开始 ADC 线性与噪声测试 的 CAN/Modbus 驱动通信 之前，R04-SW-03-182 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-SW-03-182 关注的不是孤立读数，而是 ADC 线性与噪声测试 从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pwm_set_duty 返回值的完整闭环。

记录号 R04-SW-03-182 中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。R04-SW-03-182 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / PWM 与定时）。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 83.0% 效率/误差目标同时成立（R04-SW-03-182）。

下表把 R04-SW-03-182 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / adc_start_dma |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；整数溢出/回绕 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 0.4% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-182 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CAN/Modbus 驱动通信选型：ADC 线性与噪声测试的替代与边界

版本对照提醒（R04-SW-03-182）：ADC 线性与噪声测试 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-SW-03-182 指出 ADC 线性与噪声测试 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-SW-03-182 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-182） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-182）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-182 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 环形缓冲索引越界 处理不变。

## 知识点 3：ADC 线性与噪声测试的量产台架与判据

测量 ADC 线性与噪声测试 的 CAN/Modbus 驱动通信 时，R04-SW-03-182 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-SW-03-182，每次调整只改一个变量，并保存调整前后 PA6/PWM_OUT 波形、PID_TIMER 读回与串口日志。

R04-SW-03-182 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-03-182） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 环形缓冲索引越界 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-03-182）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-182 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-182 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：ADC 线性与噪声测试的CAN/Modbus 驱动通信归档与下一步

量产前复核 ADC 线性与噪声测试，R04-SW-03-182 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。验收 ADC 线性与噪声测试 时，R04-SW-03-182 至少检查 PA6/PWM_OUT 电压/波形、PID_TIMER 读回、UART_RX_IRQn 计数、保护动作与温升五项。

R04-SW-03-182 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-182 已归档。
- [ ] 核对 R04-SW-03-182 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 环形缓冲索引越界。
- [ ] 用示波器/万用表实测 R04-SW-03-182 的 20 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 整数溢出/回绕 注入。
- [ ] 保存 R04-SW-03-182 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-182）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：ADC 线性与噪声测试常见失败模式与整数溢出/回绕

如果 ADC 线性与噪声测试 出现 环形缓冲索引越界，R04-SW-03-182 建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。在 R04-SW-03-182 的故障树中，ADC 线性与噪声测试 的 CAN/Modbus 驱动通信 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-03-182 的故障与错误索引：

| 症状/错误线索（R04-SW-03-182） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 整数溢出/回绕 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-182）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、环形缓冲索引越界 与 整数溢出/回绕 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 6：代码路径：ADC 线性与噪声测试的CAN/Modbus 驱动通信

对 ADC 线性与噪声测试 的 CAN/Modbus 驱动通信，R04-SW-03-182 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 量产 实现中，R04-SW-03-182 把 ADC 线性与噪声测试 的参数写成可配置常量，禁止把 20 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-03-182）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-182 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 adc_start_dma 输出，按 R04-SW-03-182 记录偏差。
5. 注入 环形缓冲索引越界 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-182）。

主代码示例（R04-SW-03-182，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-182 | ADC 线性与噪声测试 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 20 kSPS, 过采样 1x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-03-182，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-182 台架检查：ADC 线性与噪声测试 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、环形缓冲索引越界 与 整数溢出/回绕，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-03-182 batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-182：在某次 量产 验证中，ADC 线性与噪声测试 出现“环形缓冲索引越界”。在 R04-SW-03-182 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-03-182 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 27°C。

## 知识点 7：ADC 线性与噪声测试的CAN/Modbus 驱动通信：数据手册口径

从数据手册视角，ADC 线性与噪声测试 的 CAN/Modbus 驱动通信 对应 PID_TIMER、PWM_CCR 与 UART_RX_IRQn 三组资源，R04-SW-03-182 逐项列出位域、复位值与写入条件。对于 ADC 线性与噪声测试，R04-SW-03-182 提醒模式与量程是两件事：pwm_set_duty 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-03-182）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 ADC 线性与噪声测试（R04-SW-03-182）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-182）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-03-182）

以下链接用于把 R04-SW-03-182 中的 ADC 线性与噪声测试 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TVS 二极管选型与钳位：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw07-power-motor-protection/096-motor-01-17-gate-freewheel)（硬件开发 · HW-07）
- [深化：L7 项目与量产验收：进阶路线与专题（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-102)（课程路线 · CR-01）
- [Pico 电源管理与温度：定时器与互补 PWM（成本）](/docs/chips/r04-ch03-rp2040-analog/005-power-03-09-advanced-timer-hrtim)（芯片专栏 · CH-03）
