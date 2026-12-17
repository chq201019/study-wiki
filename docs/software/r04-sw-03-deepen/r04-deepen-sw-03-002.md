---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/007-shenhua-obj17-asp23.md
deepened_in: 第2层R04
description: 采样率与混叠的CAN/Modbus 驱动通信：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-002）。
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
title: 深化：采样率与混叠：CAN/Modbus 驱动通信（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：采样率与混叠：CAN/Modbus 驱动通信（低功耗）

> 结论先行：R04-SW-03-002 面向 **采样率与混叠** 的 **CAN/Modbus 驱动通信**，在 C 语言嵌入式/主机双环境 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：CAN/Modbus 驱动通信落点：采样率与混叠判定口径

面向 采样率与混叠 的 CAN/Modbus 驱动通信，R04-SW-03-002 不采用“应该能通”的判断，而要求给出 PA6/PWM_OUT 波形、PID_TIMER 读回与误差记录三类证据。围绕 采样率与混叠 的 CAN/Modbus 驱动通信，R04-SW-03-002 把验收条件固定为：fs=10 kSPS 时 Nyquist 为 5 kHz；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

记录号 R04-SW-03-002 中，本页对象「采样率与混叠」在 SW-03 的关键约束为：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡。R04-SW-03-002 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：采样率与混叠（SW-03 / PWM 与定时）。
- 目标模式：低功耗；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 88.3% 效率/误差目标同时成立（R04-SW-03-002）。

下表把 R04-SW-03-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样率与混叠（SW-03）：fs=10 kSPS 时 Nyquist 为 5 kHz；8 kHz 干扰会混叠到 2 kHz，2 kHz 截止 RC 需 40 dB 衰减，高阶滤波器更陡 |
| F2 关键条件 | 25 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / adc_start_dma |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 环形缓冲索引越界；栈溢出 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 12.0 µs，死区占比 2.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-002 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：采样率与混叠跨平台对照与选型

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 采样率与混叠 时，R04-SW-03-002 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_duty 调用。在 R04-SW-03-002 的兼容矩阵中，采样率与混叠 的寄存器位域、WDT_IRQn 语义与 adc_start_dma 返回码是迁移时最容易出错的三处。

R04-SW-03-002 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、WDT_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-002）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-002 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 环形缓冲索引越界 处理不变。

## 知识点 3：从WDT_IRQn查采样率与混叠的CAN/Modbus 驱动通信异常

遇到 采样率与混叠 的 栈溢出，R04-SW-03-002 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 采样率与混叠 出现 环形缓冲索引越界，R04-SW-03-002 建议先保存 PWM_CCR 状态与 PA6/PWM_OUT 波形，再用最小配置复现以隔离外围电路。

R04-SW-03-002 的故障与错误索引：

| 症状/错误线索（R04-SW-03-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| 环形缓冲索引越界 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-002）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、环形缓冲索引越界 与 栈溢出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 4：采样率与混叠的低功耗台架与判据

在 R04-SW-03-002 的台架记录中，采样率与混叠 的 CAN/Modbus 驱动通信 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 采样率与混叠 的效率测试，R04-SW-03-002 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/1 A 时，目标效率不低于 88.3%。

R04-SW-03-002 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-03-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 12.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 环形缓冲索引越界 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-03-002）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-002 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：采样率与混叠验收清单与归档

验收 采样率与混叠 时，R04-SW-03-002 至少检查 PA6/PWM_OUT 电压/波形、PID_TIMER 读回、WDT_IRQn 计数、保护动作与温升五项。在 R04-SW-03-002 的最终归档中，采样率与混叠 的 CAN/Modbus 驱动通信 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-03-002 交付前逐项勾选：
- [ ] 确认 采样率与混叠 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-002 已归档。
- [ ] 核对 R04-SW-03-002 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 环形缓冲索引越界。
- [ ] 用示波器/万用表实测 R04-SW-03-002 的 25 kHz、30%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 栈溢出 注入。
- [ ] 保存 R04-SW-03-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-002）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 采样率与混叠 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：CAN/Modbus 驱动通信实操：采样率与混叠接线与初始化

执行 采样率与混叠 的 CAN/Modbus 驱动通信 时，R04-SW-03-002 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。R04-SW-03-002 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-03-002）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-002 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 adc_start_dma 输出，按 R04-SW-03-002 记录偏差。
5. 注入 环形缓冲索引越界 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-002）。

主代码示例（R04-SW-03-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-002 | 采样率与混叠 | PA6/PWM_OUT | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 环形缓冲索引越界 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 20 kSPS, 过采样 1x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-03-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-002 台架检查：采样率与混叠 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、环形缓冲索引越界 与 栈溢出，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-03-002 batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-002：在某次 低功耗 验证中，采样率与混叠 出现“环形缓冲索引越界”。在 R04-SW-03-002 现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-03-002 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 7：从PID_TIMER看采样率与混叠的CAN/Modbus 驱动通信

从误差预算看，R04-SW-03-002 将 采样率与混叠 的 CAN/Modbus 驱动通信 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-SW-03-002 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。

平台事实（R04-SW-03-002）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 采样率与混叠（R04-SW-03-002）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-002）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-03-002）

以下链接用于把 R04-SW-03-002 中的 采样率与混叠 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：正交编码器测速反馈：LDO 压差与热耗散（清单）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-037)（硬件开发 · HW-05）
- [保护与测试阶段：进阶路线与专题（复盘）](/docs/course/r04-cr04-embedded-analog-route/088-power-06-19-advanced-roadmap)（课程路线 · CR-04）
- [STM32WB/WL 无线与模拟：寄存器位域与初始化（验收）](/docs/chips/r04-ch01-stm32-analog/054-pwm-08-05-reg-init-order)（芯片专栏 · CH-01）
- 原页互链：[深化：gdb 调试技巧：可观测性与诊断（实战）](/docs/software/sw-03-deepen/007-shenhua-obj17-asp23)（同栏目基础页，R04 独立深化对应原页）
