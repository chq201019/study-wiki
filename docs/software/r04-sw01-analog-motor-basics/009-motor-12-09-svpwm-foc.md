---
category: software
description: 分流电流采样与 RMS的SVPWM/FOC 坐标变换：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- new
title: 分流电流采样与 RMS：SVPWM/FOC 坐标变换（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 分流电流采样与 RMS：SVPWM/FOC 坐标变换（安全）

> 阅读提示：属于软件编程 · SW-01「C/C++/Python 模拟与电机编程入门」，聚焦电机与执行器，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：分流电流采样与 RMS的安全结论与SVPWM/FOC 坐标变换前提

分流电流采样与 RMS 的 SVPWM/FOC 坐标变换常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在的安全记录里，分流电流采样与 RMS 的 SVPWM/FOC 坐标变换先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「分流电流采样与 RMS」在 SW-01 的关键约束为：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms。将主题电机与执行器与安全模式绑定，所有结论都带适用条件。

- 适用对象：分流电流采样与 RMS（SW-01 / 电机与执行器）。
- 目标模式：安全；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 92.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 分流电流采样与 RMS（SW-01）：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms |
| F2 关键条件 | 母线 5 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；除零或增益为 0 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：分流电流采样与 RMS故障树与SVPWM/FOC 坐标变换错误码

在的排错记录里，分流电流采样与 RMS 的 SVPWM/FOC 坐标变换最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查分流电流采样与 RMS 的 SVPWM/FOC 坐标变换时，首先核对环形缓冲索引越界与除零或增益为 0 的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、环形缓冲索引越界与除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 3：可复现步骤：分流电流采样与 RMS的SVPWM/FOC 坐标变换

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PID_TIMER 复位值后再接入功率级。接线前在中用万用表确认 5 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pid_update 初始化。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-01 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按记录偏差。
5. 注入环形缓冲索引越界对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 分流电流采样与 RMS | PA6/PWM_OUT | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 100 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：分流电流采样与 RMS / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、环形缓冲索引越界 与 除零或增益为 0，再记录输入 5 V / 负载 1 A
echo "case= batch=SW-01 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次安全验证中，分流电流采样与 RMS 出现“环形缓冲索引越界”。在现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 28°C。

## 知识点 4：分流电流采样与 RMS的SVPWM/FOC 坐标变换：数据手册口径

对于分流电流采样与 RMS，提醒模式与量程是两件事：pid_update 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。对分流电流采样与 RMS 的 SVPWM/FOC 坐标变换，把信号链拆成前端调理、PID_TIMER 采样/定时与 pwm_set_duty 数据处理三段，任何一段饱和都会让后级失真。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象分流电流采样与 RMS的 SVPWM/FOC 坐标变换因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：移植视角：SVPWM/FOC 坐标变换的另一种实现

在的对照表中，分流电流采样与 RMS 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 C 语言嵌入式/主机双环境与相邻平台之间移植分流电流采样与 RMS 时，先对齐参考电压、分辨率与采样时序，再迁移 pid_update 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、FAULT_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 pid_update 行为与环形缓冲索引越界处理不变。

## 知识点 6：测量记录：SVPWM/FOC 坐标变换在分流电流采样与 RMS上的表现

在的安全实测卡里，分流电流采样与 RMS 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 28°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：SVPWM/FOC 坐标变换最终检查：分流电流采样与 RMS

如果分流电流采样与 RMS 涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。把分流电流采样与 RMS 交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认分流电流采样与 RMS 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无环形缓冲索引越界。
- [ ] 用示波器/万用表实测的 10 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成安全边界测试：5 V 拉偏、1 A 负载、125°C 过温与除零或增益为 0 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向分流电流采样与 RMS 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的分流电流采样与 RMS 与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMC1200 隔离放大器：栅极驱动与续流回路（实战）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-030)（硬件开发 · HW-06）
- [L1 电源与分压基础：项目里程碑与作品（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-111)（课程路线 · CR-01）
- [ESP32 ADC1/ADC2 与 DAC：ADC 校准与偏移（实战）](/docs/chips/r04-ch02-esp-analog/004-adc-01-15-adc-calibration-offset)（芯片专栏 · CH-02）

---

**上一篇**：[分流电流采样与 RMS：编码器测速与位置解算（低功耗）](./008-motor-12-08-encoder-speed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Python 自动测试脚本：采样触发、定时器与 DMA（验收）](./010-pwm-13-03-timer-dma.md)
