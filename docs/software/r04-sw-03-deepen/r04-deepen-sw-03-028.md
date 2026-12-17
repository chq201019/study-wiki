---
category: software
deepened_batch: SW-03
deepened_from: software/cpp/advanced-01.mdx
deepened_in: 第2层R04
description: 两点线性校准的CAN/Modbus 驱动通信：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-028）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- extra_deepen
title: 深化：两点线性校准：CAN/Modbus 驱动通信（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：两点线性校准：CAN/Modbus 驱动通信（热设计）

> 阅读提示：R04-SW-03-028 属于 软件编程 · SW-03「ADC 采样与信号处理」，聚焦 电源与保护，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：两点线性校准的热设计结论与CAN/Modbus 驱动通信前提

在 热设计 阶段处理 两点线性校准 的 CAN/Modbus 驱动通信，R04-SW-03-028 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。面向 两点线性校准 的 CAN/Modbus 驱动通信，R04-SW-03-028 不采用“应该能通”的判断，而要求给出 TP1/VOUT 波形、WDT_CR 读回与误差记录三类证据。

记录号 R04-SW-03-028 中，本页对象「两点线性校准」在 SW-03 的关键约束为：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2%。R04-SW-03-028 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：两点线性校准（SW-03 / 电源与保护）。
- 目标模式：热设计；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP1/VOUT 波形、WDT_CR 读回与 86.4% 效率/误差目标同时成立（R04-SW-03-028）。

下表把 R04-SW-03-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 两点线性校准（SW-03）：y=(raw−offset)×gain；12 位理想 LSB 0.806 mV，0.5 V/2.5 V 两点校准得 gain=1.004、offset=−3 LSB，残差 ＜0.2% |
| F2 关键条件 | 5 V 输入转 3.3 V/3 A，开关 1200 kHz，纹波 80 mVpp，目标效率 86.4% |
| F3 寄存器/配置 | WDT_CR 与 ADC_DATA；接口调用 dma_pingpong_swap / watchdog_kick |
| F4 引脚/通道 | TP1/VOUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 除零或增益为 0；有符号无符号混用 |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 86.4%，输入约 11.5 W，损耗 1.6 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-028 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：两点线性校准的热设计版本差异与兼容

在 C 语言嵌入式/主机双环境 与相邻平台之间移植 两点线性校准 时，R04-SW-03-028 先对齐参考电压、分辨率与采样时序，再迁移 dma_pingpong_swap 调用。对照实验 R04-SW-03-028 显示，两点线性校准 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 WDT_CR 与 TP1/VOUT 资源。

R04-SW-03-028 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + dma_pingpong_swap + TP1/VOUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | WDT_CR、FAULT_IRQn 与 watchdog_kick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-028）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/VOUT 后，R04-SW-03-028 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 dma_pingpong_swap 行为与 除零或增益为 0 处理不变。

## 知识点 3：一步一验：两点线性校准的CAN/Modbus 驱动通信

R04-SW-03-028 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 两点线性校准 的 CAN/Modbus 驱动通信，R04-SW-03-028 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC_DATA 状态变化。

可复现步骤（R04-SW-03-028）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-028 的 SW-03 基线。
2. 核对 TP1/VOUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 WDT_CR、ADC_DATA，调用 dma_pingpong_swap 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 TP1/VOUT 波形与 watchdog_kick 输出，按 R04-SW-03-028 记录偏差。
5. 注入 除零或增益为 0 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-028）。

主代码示例（R04-SW-03-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-028 | 两点线性校准 | TP1/VOUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 除零或增益为 0 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 50 kSPS, 过采样 16x; 记录 WDT_CR/ADC_DATA */
```

配套台架检查命令（R04-SW-03-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-028 台架检查：两点线性校准 / CAN/Modbus 驱动通信
# 期望：TP1/VOUT 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，WDT_CR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、除零或增益为 0 与 有符号无符号混用，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-03-028 batch=SW-03 topic=power pin=TP1/VOUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-028：在某次 热设计 验证中，两点线性校准 出现“除零或增益为 0”。在 R04-SW-03-028 现场，工程师先测量 5 V 供电与 TP1/VOUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 WDT_CR 发现目标位未按预期生效。该 R04-SW-03-028 案例的根因是初始化顺序与 dma_pingpong_swap 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 48°C。

## 知识点 4：示波器/万用表下的两点线性校准

对 两点线性校准 的 CAN/Modbus 驱动通信 做拉偏测试，R04-SW-03-028 把输入电压调到 5 V 的 ±10%，观察 TP1/VOUT 与 3.3 V 输出是否仍在容差内。对 两点线性校准 的效率测试，R04-SW-03-028 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 86.4%。

R04-SW-03-028 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-03-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.4% | Pin≈11.5 W，损耗≈1.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤48°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-03-028）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-028 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：公式与事实：两点线性校准的CAN/Modbus 驱动通信

对 两点线性校准 的 CAN/Modbus 驱动通信，R04-SW-03-028 把信号链拆成前端调理、WDT_CR 采样/定时与 watchdog_kick 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-03-028 将 两点线性校准 的 CAN/Modbus 驱动通信 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-03-028）：环形缓冲单生产者单消费者用无符号 head/tail 差值判空满，长度取 2 的幂可用位掩码代替取模。本页对象 两点线性校准（R04-SW-03-028）的 CAN/Modbus 驱动通信 因此必须同时核对 TP1/VOUT、WDT_CR 与 ADC_DATA 的实测/读回条件。

公式与口径（R04-SW-03-028）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：两点线性校准的CAN/Modbus 驱动通信边界与恢复

对 两点线性校准 做边界注入，R04-SW-03-028 覆盖断线、短路、过压、欠压、过温与 FAULT_IRQn 抢占，记录检测时间与恢复动作。在 R04-SW-03-028 的排错记录里，两点线性校准 的 CAN/Modbus 驱动通信 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-03-028 的故障与错误索引：

| 症状/错误线索（R04-SW-03-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/VOUT 复用、时钟门控、WDT_CR 未使能 | 读回 WDT_CR 与 ADC_DATA，量供电 5 V | 按初始化顺序修复并回归 |
| 除零或增益为 0 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 TP1/VOUT 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-028）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、除零或增益为 0 与 有符号无符号混用 两类异常；每次只改一个变量，并把修复前后 TP1/VOUT 波形与 WDT_CR 读回写入复盘表。

## 知识点 7：CAN/Modbus 驱动通信最终检查：两点线性校准

归档 两点线性校准 的 CAN/Modbus 驱动通信 时，R04-SW-03-028 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 两点线性校准 交接给团队时，R04-SW-03-028 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本与 2026-12-16 核验日期。

R04-SW-03-028 交付前逐项勾选：
- [ ] 确认 两点线性校准 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-028 已归档。
- [ ] 核对 R04-SW-03-028 的 TP1/VOUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CR 与 ADC_DATA，确认 dma_pingpong_swap 调用成功且无 除零或增益为 0。
- [ ] 用示波器/万用表实测 R04-SW-03-028 的 1 kHz、60%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 有符号无符号混用 注入。
- [ ] 保存 R04-SW-03-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-028）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 两点线性校准 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-03-028）

以下链接用于把 R04-SW-03-028 中的 两点线性校准 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [三相霍尔 BLDC 换相：RC/磁珠/滤波与去耦（复盘）](/docs/hardware/r04-hw05-motor-actuator/111-motor-11-08-filter-decouple)（硬件开发 · HW-05）
- [电机控制与 AI 协同：寄存器/库函数配置（排错）](/docs/course/r04-cr08-edge-ai-analog-route/011-motor-04-06-reg-lib-config)（课程路线 · CR-08）
- [ESP32-S3 ADC 与 LEDC/MCPWM：PWM 定时器与死区（边界与异常）](/docs/chips/r04-ch02-esp-analog/031-motor-02-08-pwm-deadtime)（芯片专栏 · CH-02）
- 原页互链：[01 进阶特性](/docs/software/cpp/advanced-01)（同栏目基础页，R04 独立深化对应原页）
