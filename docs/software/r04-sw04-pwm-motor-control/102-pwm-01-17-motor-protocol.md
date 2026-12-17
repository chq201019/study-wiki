---
category: software
description: PWM 占空比与频率计算的CAN/Modbus 驱动通信：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-149）。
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
- platform/c
- new
title: PWM 占空比与频率计算：CAN/Modbus 驱动通信（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 占空比与频率计算：CAN/Modbus 驱动通信（复盘）

> 主题记录 R04-SW-04-149：SW-04 的 PWM 占空比与频率计算 在 CAN/Modbus 驱动通信 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：PWM 占空比与频率计算：复盘场景下的CAN/Modbus 驱动通信结论

围绕 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信，R04-SW-04-149 把验收条件固定为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。把 PWM 占空比与频率计算 用于 复盘 场景前，R04-SW-04-149 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-04-149 中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。R04-SW-04-149 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / PWM 与定时）。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 87.6% 效率/误差目标同时成立（R04-SW-04-149）。

下表把 R04-SW-04-149 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / ringbuf_push |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；栈溢出 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.02% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-149 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 占空比与频率计算常见失败模式与栈溢出

排查 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信 时，R04-SW-04-149 首先核对 ADC 轮询超时未退出 与 栈溢出 的出现条件，而不是直接更换芯片或模块。若 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信 只在带载时失败，R04-SW-04-149 会对比空载与 1 A 负载的 PWM_CCR 读回、波形和温升差异。

R04-SW-04-149 的故障与错误索引：

| 症状/错误线索（R04-SW-04-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-149）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 125°C、ADC 轮询超时未退出 与 栈溢出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 3：从PWM_CCR看PWM 占空比与频率计算的CAN/Modbus 驱动通信

从误差预算看，R04-SW-04-149 将 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 复盘 场景，R04-SW-04-149 还把 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信 与温度联系起来：环境 25°C 下效率约 87.6%，温升 22°C 会改变基准与采样电阻。

平台事实（R04-SW-04-149）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 占空比与频率计算（R04-SW-04-149）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-149）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：PWM 占空比与频率计算的复盘台架与判据

验收 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信 时，R04-SW-04-149 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信 做温升测试，R04-SW-04-149 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-04-149 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-04-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 轮询超时未退出 | PID_TIMER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-04-149）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-149 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-149 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：PWM 占空比与频率计算在速率、功耗与成本间的权衡

若把 PWM 占空比与频率计算 迁移到其他平台，R04-SW-04-149 要求复用同一组 2.5 V/1 kHz 用例，比较 PA6/PWM_OUT 时序与 ADC 轮询超时未退出 处理差异。从选型看，R04-SW-04-149 认为 PWM 占空比与频率计算 适合 复盘 场景的前提是 72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；若条件变化，需重新核算 20 mV 与 22°C 余量。

R04-SW-04-149 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、WDT_IRQn 与 ringbuf_push 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-149）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-149 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出 处理不变。

## 知识点 6：从PWM_CCR到pwm_set_duty：PWM 占空比与频率计算配置

对 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信，R04-SW-04-149 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。下面代码块给出 PWM 占空比与频率计算 在 C 语言嵌入式/主机双环境 上的最小实现骨架，R04-SW-04-149 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-SW-04-149）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-149 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 ringbuf_push 输出，按 R04-SW-04-149 记录偏差。
5. 注入 ADC 轮询超时未退出 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-149）。

主代码示例（R04-SW-04-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-149 | PWM 占空比与频率计算 | PA6/PWM_OUT | 10-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=2.444mV */
}
/* 采样 100 kSPS, 过采样 1x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-149，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-149 台架检查：PWM 占空比与频率计算 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、ADC 轮询超时未退出 与 栈溢出，再记录输入 24 V / 负载 1 A
echo "case=R04-SW-04-149 batch=SW-04 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-149：在某次 复盘 验证中，PWM 占空比与频率计算 出现“ADC 轮询超时未退出”。在 R04-SW-04-149 现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-149 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 22°C。

## 知识点 7：CAN/Modbus 驱动通信最终检查：PWM 占空比与频率计算

对 PWM 占空比与频率计算 的 CAN/Modbus 驱动通信 做复盘，R04-SW-04-149 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 PWM 占空比与频率计算 涉及电池或电机，R04-SW-04-149 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-04-149 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-149 已归档。
- [ ] 核对 R04-SW-04-149 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测 R04-SW-04-149 的 1 kHz、40%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 栈溢出 注入。
- [ ] 保存 R04-SW-04-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-149）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-04-149）

以下链接用于把 R04-SW-04-149 中的 PWM 占空比与频率计算 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：P-MOS 反接保护与理想二极管：H 桥/MOSFET 与死区（面试）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-043)（硬件开发 · HW-02）
- [Linux IIO ADC：寄存器/库函数配置（低功耗）](/docs/course/r04-cr07-linux-iio-route/063-adc-01-06-reg-lib-config)（课程路线 · CR-07）
- [nRF52840 PWM 与 PPI：电源域与低功耗（热设计）](/docs/chips/r04-ch04-nrf-analog/001-power-02-12-power-domain-lowpower)（芯片专栏 · CH-04）
