---
category: software
description: ADC 线性五点测试的SVPWM/FOC 坐标变换：面向 SW-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- software
- sw-07
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- new
title: ADC 线性五点测试：SVPWM/FOC 坐标变换（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ADC 线性五点测试：SVPWM/FOC 坐标变换（进阶）

> 先看结论：ADC 线性五点测试在进阶场景下做 SVPWM/FOC 坐标变换，关键不是单次读数，而是 PWM_CCR、PA6/PWM_OUT 与 WDT_IRQn 三者同时可复现。

## 知识点 1：ADC 线性五点测试：进阶场景下的SVPWM/FOC 坐标变换结论

面向 ADC 线性五点测试的 SVPWM/FOC 坐标变换，不采用“应该能通”的判断，而要求给出 PA6/PWM_OUT 波形、PWM_CCR 读回与误差记录三类证据。ADC 线性五点测试的 SVPWM/FOC 坐标变换常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。

记录号中，本页对象「ADC 线性五点测试」在 SW-07 的关键约束为：输入 0.25/0.5/1.0/2.0/3.0 V，每点记录 1000 次均值，最小二乘拟合算 INL；12 位 LSB=0.806 mV，要求 INL＜±2 LSB。将主题电机与执行器与进阶模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性五点测试（SW-07 / 电机与执行器）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 86.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性五点测试（SW-07）：输入 0.25/0.5/1.0/2.0/3.0 V，每点记录 1000 次均值，最小二乘拟合算 INL；12 位 LSB=0.806 mV，要求 INL＜±2 LSB |
| F2 关键条件 | 母线 12 V、600 rpm、电流 5 A、编码器 100 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 除零或增益为 0；有符号无符号混用 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ADC 线性五点测试接线、配置与代码

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PWM_CCR 复位值后再接入功率级。下面代码块给出 ADC 线性五点测试在 C 语言嵌入式/主机双环境上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-07 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入除零或增益为 0 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | ADC 线性五点测试 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 50 kSPS, 过采样 64x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：ADC 线性五点测试 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、除零或增益为 0 与 有符号无符号混用，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-07 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次进阶验证中，ADC 线性五点测试出现“除零或增益为 0”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 20°C。

## 知识点 3：ADC 线性五点测试的进阶证据链与复盘

在的最终归档中，ADC 线性五点测试的 SVPWM/FOC 坐标变换必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。归档 ADC 线性五点测试的 SVPWM/FOC 坐标变换时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

 交付前逐项勾选：
- [ ] 确认 ADC 线性五点测试型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无除零或增益为 0。
- [ ] 用示波器/万用表实测的 1 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成进阶边界测试：12 V 拉偏、1 A 负载、100°C 过温与有符号无符号混用注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性五点测试的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：测量记录：SVPWM/FOC 坐标变换在ADC 线性五点测试上的表现

在的复核表中，ADC 线性五点测试的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在中，ADC 线性五点测试的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：datasheet。本页表格中的期望值按 SW-07 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：ADC 线性五点测试的SVPWM/FOC 坐标变换边界与恢复

若 ADC 线性五点测试的 SVPWM/FOC 坐标变换只在带载时失败，会对比空载与 1 A 负载的 PWM_CCR 读回、波形和温升差异。处理 ADC 线性五点测试的 SVPWM/FOC 坐标变换故障时，要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 12 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、除零或增益为 0 与有符号无符号混用两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 6：ADC 线性五点测试的SVPWM/FOC 坐标变换：数据手册口径

对于 ADC 线性五点测试，提醒模式与量程是两件事：pwm_set_duty 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。对 ADC 线性五点测试的 SVPWM/FOC 坐标变换，把信号链拆成前端调理、PWM_CCR 采样/定时与 pid_update 数据处理三段，任何一段饱和都会让后级失真。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 ADC 线性五点测试的 SVPWM/FOC 坐标变换因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：SVPWM/FOC 坐标变换的另一种实现

在的进阶取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在的兼容矩阵中，ADC 线性五点测试的寄存器位域、WDT_IRQn 语义与 pid_update 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、WDT_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 pwm_set_duty 行为与除零或增益为 0 处理不变。

## 交叉链接

以下链接用于把中的 ADC 线性五点测试与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [机壳风道与散热开孔：电量计与均衡策略（实战）](/docs/hardware/r04-hw09-thermal-mechanical/079-battery-10-15-fuel-gauge-balance)（硬件开发 · HW-09）
- [PID 闭环阶段：学习时长与计划（验收）](/docs/course/r04-cr04-embedded-analog-route/002-motor-04-17-study-plan-hours)（课程路线 · CR-04）
- [Pico 电源管理与温度：定时器与互补 PWM（成本）](/docs/chips/r04-ch03-rp2040-analog/005-power-03-09-advanced-timer-hrtim)（芯片专栏 · CH-03）

---

**上一篇**：[过流/欠压阈值扫描：低电/过流/过温保护状态机（标定）](./126-motor-08-12-protection-fsm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PyVISA 自动化标定脚本：编码器测速与位置解算（对照）](./128-motor-07-08-encoder-speed.md)
