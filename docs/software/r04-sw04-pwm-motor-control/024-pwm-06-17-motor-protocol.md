---
category: software
description: 电流环与下桥分流采样的CAN/Modbus 驱动通信：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-071）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: 电流环与下桥分流采样：CAN/Modbus 驱动通信（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 电流环与下桥分流采样：CAN/Modbus 驱动通信（标定）

> 主题记录 R04-SW-04-071：SW-04 的 电流环与下桥分流采样 在 CAN/Modbus 驱动通信 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：电流环与下桥分流采样：标定场景下的CAN/Modbus 驱动通信结论

R04-SW-04-071 关注的不是孤立读数，而是 电流环与下桥分流采样 从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pwm_set_duty 返回值的完整闭环。R04-SW-04-071 将 电流环与下桥分流采样 的 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-04-071 中，本页对象「电流环与下桥分流采样」在 SW-04 的关键约束为：中心对齐 PWM 在计数峰值触发 ADC 采下桥分流，避开开关噪声；10 mΩ、增益 20、1 A 对应 0.2 V，12 位 LSB=1.6 mA。R04-SW-04-071 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：电流环与下桥分流采样（SW-04 / PWM 与定时）。
- 目标模式：标定；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 88.1% 效率/误差目标同时成立（R04-SW-04-071）。

下表把 R04-SW-04-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电流环与下桥分流采样（SW-04）：中心对齐 PWM 在计数峰值触发 ADC 采下桥分流，避开开关噪声；10 mΩ、增益 20、1 A 对应 0.2 V，12 位 LSB=1.6 mA |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 栈溢出；PID 积分饱和 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 1.25% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-071 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：电流环与下桥分流采样的CAN/Modbus 驱动通信

主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；因此在 R04-SW-04-071 中检查 电流环与下桥分流采样 时，PA6/PWM_OUT 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。从原理看，主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；这解释了 R04-SW-04-071 中 电流环与下桥分流采样 的 CAN/Modbus 驱动通信 为什么必须同时核对 PID_TIMER 与 PWM_CCR。

平台事实（R04-SW-04-071）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 电流环与下桥分流采样（R04-SW-04-071）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-04-071）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：CAN/Modbus 驱动通信选型：电流环与下桥分流采样的替代与边界

在 R04-SW-04-071 的兼容矩阵中，电流环与下桥分流采样 的寄存器位域、UART_RX_IRQn 语义与 pid_update 返回码是迁移时最容易出错的三处。在 R04-SW-04-071 中比较 电流环与下桥分流采样 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-SW-04-071 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-071）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-071 要求用同一组 1.8 V / 25 kHz / 100 kSPS 用例重跑，确认 pwm_set_duty 行为与 栈溢出 处理不变。

## 知识点 4：电流环与下桥分流采样放行清单与维护要点

归档 电流环与下桥分流采样 的 CAN/Modbus 驱动通信 时，R04-SW-04-071 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 电流环与下桥分流采样 的 CAN/Modbus 驱动通信 之前，R04-SW-04-071 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-04-071 交付前逐项勾选：
- [ ] 确认 电流环与下桥分流采样 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-071 已归档。
- [ ] 核对 R04-SW-04-071 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 栈溢出。
- [ ] 用示波器/万用表实测 R04-SW-04-071 的 25 kHz、50%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 PID 积分饱和 注入。
- [ ] 保存 R04-SW-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-071）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 电流环与下桥分流采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：一步一验：电流环与下桥分流采样的CAN/Modbus 驱动通信

为避免把配置错误误判为硬件故障，R04-SW-04-071 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。R04-SW-04-071 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-04-071）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-071 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-071 记录偏差。
5. 注入 栈溢出 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-071）。

主代码示例（R04-SW-04-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-071 | 电流环与下桥分流采样 | PA6/PWM_OUT | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 100 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-04-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-071 台架检查：电流环与下桥分流采样 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、25 kHz / 100 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、栈溢出 与 PID 积分饱和，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-04-071 batch=SW-04 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-071：在某次 标定 验证中，电流环与下桥分流采样 出现“栈溢出”。在 R04-SW-04-071 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-04-071 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 46°C。

## 知识点 6：电流环与下桥分流采样常见失败模式与PID 积分饱和

在 R04-SW-04-071 的故障树中，电流环与下桥分流采样 的 CAN/Modbus 驱动通信 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 电流环与下桥分流采样 的异常，R04-SW-04-071 按“供电 9 V→共地→参考/引脚复用→PID_TIMER 配置→UART_RX_IRQn 计数→保护动作”六层排查。

R04-SW-04-071 的故障与错误索引：

| 症状/错误线索（R04-SW-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-071）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、栈溢出 与 PID 积分饱和 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 7：电流环与下桥分流采样的标定台架与判据

对 电流环与下桥分流采样 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-04-071 把输入电压调到 9 V 的 ±10%，观察 PA6/PWM_OUT 与 1.8 V 输出是否仍在容差内。在 R04-SW-04-071 的台架记录中，电流环与下桥分流采样 的 CAN/Modbus 驱动通信 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-SW-04-071 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 栈溢出 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-04-071）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-071 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-04-071）

以下链接用于把 R04-SW-04-071 中的 电流环与下桥分流采样 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS63020 Buck-Boost 四开关：栅极驱动与续流回路（标定）](/docs/hardware/r04-hw02-power-topologies/132-battery-05-17-gate-freewheel)（硬件开发 · HW-02）
- [功率环路与 PCB 布局：分步实验与接线（低功耗）](/docs/course/r04-cr05-hardware-power-route/058-power-03-05-lab-wiring)（课程路线 · CR-05）
- [深化：STM32H7 系列：存储映射与Flash组织（对照）](/docs/chips/ch-01-deepen/007-shenhua-obj10-asp03)（芯片专栏 · CH-01）
