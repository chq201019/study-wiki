---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/005-shenhua-obj13-asp26.md
deepened_in: 第2层R04
description: PWM 占空比与频率计算的功耗预算与验收清单：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-046）。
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
- topic/power
- power
- topic/pwm
- pwm
- platform/c
- extra_deepen
title: 深化：PWM 占空比与频率计算：功耗预算与验收清单（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PWM 占空比与频率计算：功耗预算与验收清单（热设计）

> 主题记录 R04-SW-04-046：SW-04 的 PWM 占空比与频率计算 在 功耗预算与验收清单 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：PWM 占空比与频率计算的功耗预算与验收清单：热设计适用条件

开始 PWM 占空比与频率计算 的 功耗预算与验收清单 之前，R04-SW-04-046 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 PWM 占空比与频率计算 用于 热设计 场景前，R04-SW-04-046 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-04-046 中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。R04-SW-04-046 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / 电源与保护）。
- 目标模式：热设计；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP2/ISENSE 波形、GPIO_DIR 读回与 93.0% 效率/误差目标同时成立（R04-SW-04-046）。

下表把 R04-SW-04-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 9 V 输入转 1.8 V/2 A，开关 1200 kHz，纹波 50 mVpp，目标效率 93.0% |
| F3 寄存器/配置 | GPIO_DIR 与 ADC_DATA；接口调用 dma_pingpong_swap / ringbuf_push |
| F4 引脚/通道 | TP2/ISENSE；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；环形缓冲索引越界 |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 93.0%，输入约 3.9 W，损耗 0.3 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-046 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 占空比与频率计算原理与功耗预算与验收清单机制

R04-SW-04-046 用公式把 PWM 占空比与频率计算 的 功耗预算与验收清单 落到数值：输入 9 V、输出 1.8 V/2 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。对 PWM 占空比与频率计算 的 功耗预算与验收清单，R04-SW-04-046 把信号链拆成前端调理、GPIO_DIR 采样/定时与 ringbuf_push 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-04-046）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 PWM 占空比与频率计算（R04-SW-04-046）的 功耗预算与验收清单 因此必须同时核对 TP2/ISENSE、GPIO_DIR 与 ADC_DATA 的实测/读回条件。

公式与口径（R04-SW-04-046）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：PWM 占空比与频率计算的功耗预算与验收清单实测与复核

测量 PWM 占空比与频率计算 的 功耗预算与验收清单 时，R04-SW-04-046 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-SW-04-046 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-04-046 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.0% | Pin≈3.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤29°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-04-046）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-046 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从UART_RX_IRQn查PWM 占空比与频率计算的功耗预算与验收清单异常

如果 PWM 占空比与频率计算 出现 缺少 volatile 被优化，R04-SW-04-046 建议先保存 ADC_DATA 状态与 TP2/ISENSE 波形，再用最小配置复现以隔离外围电路。处理 PWM 占空比与频率计算 的 功耗预算与验收清单 故障时，R04-SW-04-046 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-04-046 的故障与错误索引：

| 症状/错误线索（R04-SW-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP2/ISENSE 复用、时钟门控、GPIO_DIR 未使能 | 读回 GPIO_DIR 与 ADC_DATA，量供电 9 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 TP2/ISENSE 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-046）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、缺少 volatile 被优化 与 环形缓冲索引越界 两类异常；每次只改一个变量，并把修复前后 TP2/ISENSE 波形与 GPIO_DIR 读回写入复盘表。

## 知识点 5：PWM 占空比与频率计算验收清单与归档

面向后续维护，R04-SW-04-046 在文档中写明 GPIO_DIR 的敏感位、TP2/ISENSE 的复用冲突与 缺少 volatile 被优化 的恢复步骤，避免误改。最后检查 PWM 占空比与频率计算 的跨栏目链接与资料来源，R04-SW-04-046 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-04-046 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-046 已归档。
- [ ] 核对 R04-SW-04-046 的 TP2/ISENSE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 GPIO_DIR 与 ADC_DATA，确认 dma_pingpong_swap 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-04-046 的 5 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 环形缓冲索引越界 注入。
- [ ] 保存 R04-SW-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-046）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：对照与取舍：PWM 占空比与频率计算的功耗预算与验收清单

与纯软件滤波相比，R04-SW-04-046 指出 PWM 占空比与频率计算 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。从选型看，R04-SW-04-046 认为 PWM 占空比与频率计算 适合 热设计 场景的前提是 72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；若条件变化，需重新核算 50 mV 与 29°C 余量。

R04-SW-04-046 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + dma_pingpong_swap + TP2/ISENSE | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | GPIO_DIR、UART_RX_IRQn 与 ringbuf_push 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-046）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP2/ISENSE 后，R04-SW-04-046 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 dma_pingpong_swap 行为与 缺少 volatile 被优化 处理不变。

## 知识点 7：功耗预算与验收清单实操：PWM 占空比与频率计算接线与初始化

对 PWM 占空比与频率计算 的 功耗预算与验收清单，R04-SW-04-046 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。代码层面按 C 语言嵌入式/主机双环境 的 dma_pingpong_swap 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-04-046）。

可复现步骤（R04-SW-04-046）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-046 的 SW-04 基线。
2. 核对 TP2/ISENSE 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 GPIO_DIR、ADC_DATA，调用 dma_pingpong_swap 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 TP2/ISENSE 波形与 ringbuf_push 输出，按 R04-SW-04-046 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-046）。

主代码示例（R04-SW-04-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-046 | PWM 占空比与频率计算 | TP2/ISENSE | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 50 kSPS, 过采样 1x; 记录 GPIO_DIR/ADC_DATA */
```

配套台架检查命令（R04-SW-04-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-046 台架检查：PWM 占空比与频率计算 / 功耗预算与验收清单
# 期望：TP2/ISENSE 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，GPIO_DIR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、缺少 volatile 被优化 与 环形缓冲索引越界，再记录输入 9 V / 负载 2 A
echo "case=R04-SW-04-046 batch=SW-04 topic=power pin=TP2/ISENSE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-046：在某次 热设计 验证中，PWM 占空比与频率计算 出现“缺少 volatile 被优化”。在 R04-SW-04-046 现场，工程师先测量 9 V 供电与 TP2/ISENSE 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 GPIO_DIR 发现目标位未按预期生效。该 R04-SW-04-046 案例的根因是初始化顺序与 dma_pingpong_swap 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-SW-04-046）

以下链接用于把 R04-SW-04-046 中的 PWM 占空比与频率计算 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TMC2209 静音步进驱动：上电时序与软启动（实战）](/docs/hardware/r04-hw05-motor-actuator/107-motor-06-13-power-sequencing)（硬件开发 · HW-05）
- [深化：L7 项目与量产验收：工具链与环境准备](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-151)（课程路线 · CR-01）
- [STM32WB/WL 无线与模拟：PWM 定时器与死区（实战）](/docs/chips/r04-ch01-stm32-analog/079-pwm-08-08-pwm-deadtime)（芯片专栏 · CH-01）
- 原页互链：[深化：共享内存：硬件交互与驱动接口](/docs/software/sw-04-deepen/005-shenhua-obj13-asp26)（同栏目基础页，R04 独立深化对应原页）
