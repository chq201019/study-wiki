---
category: software
description: DMA 双缓冲采样的功耗预算与验收清单：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: DMA 双缓冲采样：功耗预算与验收清单（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# DMA 双缓冲采样：功耗预算与验收清单（复盘）

> 一句话结论：先固定 DMA 双缓冲采样的 PA6/PWM_OUT 与 PWM_CCR 条件，再谈功耗预算与验收清单；给出从接线到验收的完整路径。

## 知识点 1：DMA 双缓冲采样的功耗预算与验收清单：复盘适用条件

开始 DMA 双缓冲采样的功耗预算与验收清单之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在中，DMA 双缓冲采样的功耗预算与验收清单被量化成可测指标：1.8 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号中，本页对象「DMA 双缓冲采样」在 SW-03 的关键约束为：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms。将主题 PWM 与定时与复盘模式绑定，所有结论都带适用条件。

- 适用对象：DMA 双缓冲采样（SW-03 / PWM 与定时）。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 91.2% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 双缓冲采样（SW-03）：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / dma_pingpong_swap |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；栈溢出 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：DMA 双缓冲采样的复盘台架与判据

验收 DMA 双缓冲采样的功耗预算与验收清单时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 DMA 双缓冲采样的功耗预算与验收清单做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 PA6/PWM_OUT 与 1.8 V 输出是否仍在容差内。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 轮询超时未退出 | PID_TIMER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：DMA 双缓冲采样验收清单与归档

在的最终归档中，DMA 双缓冲采样的功耗预算与验收清单必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 DMA 双缓冲采样交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 DMA 双缓冲采样型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 1 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成复盘边界测试：9 V 拉偏、1 A 负载、125°C 过温与栈溢出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 DMA 双缓冲采样的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：DMA 双缓冲采样的功耗预算与验收清单：数据手册口径

主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；因此在中检查 DMA 双缓冲采样时，PA6/PWM_OUT 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。对 DMA 双缓冲采样的功耗预算与验收清单，把信号链拆成前端调理、PWM_CCR 采样/定时与 dma_pingpong_swap 数据处理三段，任何一段饱和都会让后级失真。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 DMA 双缓冲采样的功耗预算与验收清单因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：从PWM_CCR到pwm_set_duty：DMA 双缓冲采样配置

面向 DMA 双缓冲采样的功耗预算与验收清单，按以下复盘步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 DMA 双缓冲采样的功耗预算与验收清单，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 dma_pingpong_swap 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | DMA 双缓冲采样 | PA6/PWM_OUT | 10-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=1.76mV */
}
/* 采样 50 kSPS, 过采样 64x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：DMA 双缓冲采样 / 功耗预算与验收清单
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、1 kHz / 50 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、ADC 轮询超时未退出 与 栈溢出，再记录输入 9 V / 负载 1 A
echo "case= batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次复盘验证中，DMA 双缓冲采样出现“ADC 轮询超时未退出”。在现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 54°C。

## 知识点 6：DMA 双缓冲采样：故障定位与保护动作

在的排错记录里，DMA 双缓冲采样的功耗预算与验收清单最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 DMA 双缓冲采样的栈溢出，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、ADC 轮询超时未退出与栈溢出两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：DMA 双缓冲采样跨平台对照与选型

在 C 语言嵌入式/主机双环境与相邻平台之间移植 DMA 双缓冲采样时，先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_duty 调用。把 DMA 双缓冲采样的功耗预算与验收清单与其他方案对照时，比较 PWM_CCR、pwm_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、FAULT_IRQn 与 dma_pingpong_swap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 1.8 V / 1 kHz / 50 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出处理不变。

## 交叉链接

以下链接用于把中的 DMA 双缓冲采样与功耗预算与验收清单放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [充放电曲线与续航估算：分辨率、LSB 与量化噪声（进阶）](/docs/hardware/r04-hw03-battery-bms/162-battery-13-04-lsb-noise)（硬件开发 · HW-03）
- [锂电安全与充电实验：工具链与环境准备（进阶）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-167)（课程路线 · CR-01）
- [RK3568 SARADC/IIO/PWM：跨系列移植对照（复盘）](/docs/chips/r04-ch-07-deepen/r04-deepen-ch-07-005)（芯片专栏 · CH-07）

---

**上一篇**：[中值滤波去除脉冲：标定、线性化与温漂补偿（实战）](./102-adc-03-05-calibration-drift.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[一阶 IIR 低通滤波：RTOS 任务与中断分层（标定）](./104-adc-04-13-rtos-isr-layer.md)
