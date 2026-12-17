---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/classes.mdx
deepened_in: 第2层R04
description: 采样率与混叠的PID 离散化与抗积分饱和：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-038）。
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
- topic/motor
- motor
- topic/adc
- adc
- platform/c
- extra_deepen
title: 深化：采样率与混叠：PID 离散化与抗积分饱和
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：采样率与混叠：PID 离散化与抗积分饱和

> 先看结论：采样率与混叠 在 基础 场景下做 PID 离散化与抗积分饱和，关键不是单次读数，而是 PID_TIMER、PA6/PWM_OUT 与 WDT_IRQn 三者同时可复现（R04-SW-03-038）。

## 知识点 1：PID 离散化与抗积分饱和落点：采样率与混叠判定口径

围绕 采样率与混叠 的 PID 离散化与抗积分饱和，R04-SW-03-038 把验收条件固定为：fs=10 kSPS 时 Nyquist 为 5 kHz；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。在 R04-SW-03-038 的 基础 记录里，采样率与混叠 的 PID 离散化与抗积分饱和 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-03-038 中，本页对象「采样率与混叠」在 SW-03 的关键约束为：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡。R04-SW-03-038 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：采样率与混叠（SW-03 / 电机与执行器）。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 89.3% 效率/误差目标同时成立（R04-SW-03-038）。

下表把 R04-SW-03-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样率与混叠（SW-03）：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡 |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 3 A、编码器 200 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；环形缓冲索引越界 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-038 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PID 离散化与抗积分饱和选型：采样率与混叠的替代与边界

在 R04-SW-03-038 的对照表中，采样率与混叠 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-SW-03-038）：采样率与混叠 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-03-038 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、WDT_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-038）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-038 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 pid_update 行为与 缺少 volatile 被优化 处理不变。

## 知识点 3：代码路径：采样率与混叠的PID 离散化与抗积分饱和

在 R04-SW-03-038 的 基础 版本里，参数按 9 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-SW-03-038 中用万用表确认 9 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pid_update 初始化。

可复现步骤（R04-SW-03-038）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-038 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按 R04-SW-03-038 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-038）。

主代码示例（R04-SW-03-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-038 | 采样率与混叠 | PA6/PWM_OUT | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 10 kSPS, 过采样 4x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-03-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-038 台架检查：采样率与混叠 / PID 离散化与抗积分饱和
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、缺少 volatile 被优化 与 环形缓冲索引越界，再记录输入 9 V / 负载 1 A
echo "case=R04-SW-03-038 batch=SW-03 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-038：在某次 基础 验证中，采样率与混叠 出现“缺少 volatile 被优化”。在 R04-SW-03-038 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-03-038 案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 29°C。

## 知识点 4：采样率与混叠的PID 离散化与抗积分饱和归档与下一步

把 采样率与混叠 交接给团队时，R04-SW-03-038 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本与 2026-12-16 核验日期。对 采样率与混叠 的 PID 离散化与抗积分饱和 做复盘，R04-SW-03-038 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-03-038 交付前逐项勾选：
- [ ] 确认 采样率与混叠 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-038 已归档。
- [ ] 核对 R04-SW-03-038 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-03-038 的 25 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 环形缓冲索引越界 注入。
- [ ] 保存 R04-SW-03-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-038）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 采样率与混叠 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：排错路径：PID 离散化与抗积分饱和与PWM_CCR

面对 采样率与混叠 的异常，R04-SW-03-038 按“供电 9 V→共地→参考/引脚复用→PID_TIMER 配置→WDT_IRQn 计数→保护动作”六层排查。排查 采样率与混叠 的 PID 离散化与抗积分饱和 时，R04-SW-03-038 首先核对 缺少 volatile 被优化 与 环形缓冲索引越界 的出现条件，而不是直接更换芯片或模块。

R04-SW-03-038 的故障与错误索引：

| 症状/错误线索（R04-SW-03-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-038）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、缺少 volatile 被优化 与 环形缓冲索引越界 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 6：机制拆解：PID 离散化与抗积分饱和如何作用于采样率与混叠

对 采样率与混叠 的 PID 离散化与抗积分饱和，R04-SW-03-038 把信号链拆成前端调理、PID_TIMER 采样/定时与 pwm_set_duty 数据处理三段，任何一段饱和都会让后级失真。从数据手册视角，采样率与混叠 的 PID 离散化与抗积分饱和 对应 PID_TIMER、PWM_CCR 与 WDT_IRQn 三组资源，R04-SW-03-038 逐项列出位域、复位值与写入条件。

平台事实（R04-SW-03-038）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 采样率与混叠（R04-SW-03-038）的 PID 离散化与抗积分饱和 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-038）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：采样率与混叠的基础台架与判据

在 R04-SW-03-038 的 基础 实测卡里，采样率与混叠 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 采样率与混叠 的 PID 离散化与抗积分饱和 时，R04-SW-03-038 用电流探头测 3 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-03-038 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-03-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 29°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-03-038）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-038 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-03-038）

以下链接用于把 R04-SW-03-038 中的 采样率与混叠 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机减速比与惯量匹配：电机反馈与换相/编码器（清单）](/docs/hardware/r04-hw05-motor-actuator/060-motor-13-18-motor-feedback)（硬件开发 · HW-05）
- [Linux IIO ADC：中英术语对照（对照）](/docs/course/r04-cr07-linux-iio-route/040-adc-01-15-bilingual-terms)（课程路线 · CR-07）
- [深化：ESP32-C2/C5/C61/P4 模拟对比：定时器与互补 PWM（实战）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-013)（芯片专栏 · CH-02）
- 原页互链：[类与对象（分页版）](/docs/software/cpp/classes)（同栏目基础页，R04 独立深化对应原页）
