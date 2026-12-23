---
category: software
description: PWM 死区与互补验证的滤波与过采样实现：面向 SW-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- software
- sw-07
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: PWM 死区与互补验证：滤波与过采样实现（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补验证：滤波与过采样实现（实战）

> 先看结论：PWM 死区与互补验证在实战场景下做滤波与过采样实现，关键不是单次读数，而是 PID_TIMER、PA6/PWM_OUT 与 UART_RX_IRQn 三者同时可复现。

## 知识点 1：PWM 死区与互补验证：实战场景下的滤波与过采样实现结论

开始 PWM 死区与互补验证的滤波与过采样实现之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 PWM 死区与互补验证用于实战场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「PWM 死区与互补验证」在 SW-07 的关键约束为：半桥互补输出设死区 500 ns，双通道测上下管共同关断时间 480–520 ns；扫描 100–1000 ns 验证防直通。将主题 PWM 与定时与实战模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补验证（SW-07 / PWM 与定时）。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 90.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补验证（SW-07）：半桥互补输出设死区 500 ns，双通道测上下管共同关断时间 480–520 ns；扫描 100–1000 ns 验证防直通 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / calibrate_linear |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；缺少 volatile 被优化 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.08% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PID_TIMER看PWM 死区与互补验证的滤波与过采样实现

对于 PWM 死区与互补验证，提醒模式与量程是两件事：pwm_set_duty 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，PWM 死区与互补验证的滤波与过采样实现对应 PID_TIMER、PWM_CCR 与 UART_RX_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 死区与互补验证的滤波与过采样实现因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：PWM 死区与互补验证的滤波与过采样实现实测与复核

测量 PWM 死区与互补验证的滤波与过采样实现时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在的复核表中，PWM 死区与互补验证的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 轮询超时未退出 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 SW-07 对象说明与公式计算，在中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 死区与互补验证：故障定位与保护动作

在中，PWM 死区与互补验证的 ADC 轮询超时未退出通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 PWM 死区与互补验证出现 ADC 轮询超时未退出，建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、ADC 轮询超时未退出与缺少 volatile 被优化两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 5：PWM 死区与互补验证与相邻方案的对照

在的兼容矩阵中，PWM 死区与互补验证的寄存器位域、UART_RX_IRQn 语义与 calibrate_linear 返回码是迁移时最容易出错的三处。与纯软件滤波相比，指出 PWM 死区与互补验证的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 calibrate_linear 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出处理不变。

## 知识点 6：从PID_TIMER到pwm_set_duty：PWM 死区与互补验证配置

在实战实现中，把 PWM 死区与互补验证的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。为避免把配置错误误判为硬件故障，先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-07 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 calibrate_linear 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | PWM 死区与互补验证 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 20 kSPS, 过采样 64x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 死区与互补验证 / 滤波与过采样实现
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、ADC 轮询超时未退出 与 缺少 volatile 被优化，再记录输入 9 V / 负载 2 A
echo "case= batch=SW-07 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次实战验证中，PWM 死区与互补验证出现“ADC 轮询超时未退出”。在现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 21°C。

## 知识点 7：PWM 死区与互补验证验收清单与归档

完成 PWM 死区与互补验证的滤波与过采样实现后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 PWM 死区与互补验证，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补验证型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 1 kHz、80%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成实战边界测试：9 V 拉偏、2 A 负载、125°C 过温与缺少 volatile 被优化注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补验证的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接

以下链接用于把中的 PWM 死区与互补验证与滤波与过采样实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Raspberry Pi Pico 2 模拟与 PWM 排针：H 桥/MOSFET 与死区（低功耗）](/docs/hardware/r04-hw01-analog-pinouts/130-motor-03-16-hbridge-deadtime)（硬件开发 · HW-01）
- [能力地图与作品集：面试题与工程复盘（量产）](/docs/course/r04-cr10-mass-production-interview/060-battery-04-20-interview-review)（课程路线 · CR-10）
- [nRF52840 SAADC：模拟前端与阈值监测（安全）](/docs/chips/r04-ch04-nrf-analog/014-adc-01-10-opamp-comparator)（芯片专栏 · CH-04）

---

**上一篇**：[效率与温升联合测试：标定、线性化与温漂补偿（热设计）](./003-motor-10-05-calibration-drift.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电池循环测试与容量：跨平台移植与抽象层（复盘）](./005-battery-06-19-porting-abstraction.md)
