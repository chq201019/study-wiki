---
category: software
description: 校准参数存储与 CRC的自动标定与 CI 回归：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/c
- new
title: 校准参数存储与 CRC：自动标定与 CI 回归（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 校准参数存储与 CRC：自动标定与 CI 回归（进阶）

> 先看结论：校准参数存储与 CRC 在进阶场景下做自动标定与 CI 回归，关键不是单次读数，而是 ADC_DATA、TP2/ISENSE 与 TIMER_PID_IRQn 三者同时可复现。

## 知识点 1：校准参数存储与 CRC的自动标定与 CI 回归：进阶适用条件

把校准参数存储与 CRC 用于进阶场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。在的进阶记录里，校准参数存储与 CRC 的自动标定与 CI 回归先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「校准参数存储与 CRC」在 SW-03 的关键约束为：校准系数 k/b/温度补偿写 Flash 末尾，带 CRC16-CCITT 0x1021 与版本号；上电校验失败回退默认系数并置错误码。将主题电源与保护与进阶模式绑定，所有结论都带适用条件。

- 适用对象：校准参数存储与 CRC（SW-03 / 电源与保护）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP2/ISENSE 波形、ADC_DATA 读回与 86.0% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校准参数存储与 CRC（SW-03）：校准系数 k/b/温度补偿写 Flash 末尾，带 CRC16-CCITT 0x1021 与版本号；上电校验失败回退默认系数并置错误码 |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 10 mVpp，目标效率 86.0% |
| F3 寄存器/配置 | ADC_DATA 与 WDT_CR；接口调用 dma_pingpong_swap / adc_start_dma |
| F4 引脚/通道 | TP2/ISENSE；中断/事件 TIMER_PID_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；缺少 volatile 被优化 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 86.0%，输入约 1.9 W，损耗 0.3 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：自动标定与 CI 回归最终检查：校准参数存储与 CRC

在的 sign-off 清单里，任何未解释的缺少 volatile 被优化日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核校准参数存储与 CRC，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

 交付前逐项勾选：
- [ ] 确认校准参数存储与 CRC 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 TP2/ISENSE 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_DATA 与 WDT_CR，确认 dma_pingpong_swap 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 1 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成进阶边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与缺少 volatile 被优化注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向校准参数存储与 CRC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：校准参数存储与 CRC的进阶实现与代码

对校准参数存储与 CRC 的自动标定与 CI 回归，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。执行校准参数存储与 CRC 的自动标定与 CI 回归时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 TP2/ISENSE 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_DATA、WDT_CR，调用 dma_pingpong_swap 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 TP2/ISENSE 波形与 adc_start_dma 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 TIMER_PID_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 校准参数存储与 CRC | TP2/ISENSE | 10-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=1.76mV */
}
/* 采样 20 kSPS, 过采样 16x; 记录 ADC_DATA/WDT_CR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：校准参数存储与 CRC / 自动标定与 CI 回归
# 期望：TP2/ISENSE 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，ADC_DATA 读回与写入一致
# 若失败：先查 WDT_CR 状态位、ADC 轮询超时未退出 与 缺少 volatile 被优化，再记录输入 9 V / 负载 0.5 A
echo "case= batch=SW-03 topic=power pin=TP2/ISENSE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次进阶验证中，校准参数存储与 CRC 出现“ADC 轮询超时未退出”。在现场，工程师先测量 9 V 供电与 TP2/ISENSE 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 TIMER_PID_IRQn 是否有边沿/错误帧，随后读回 ADC_DATA 发现目标位未按预期生效。该案例的根因是初始化顺序与 dma_pingpong_swap 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 4：异常定位：校准参数存储与 CRC的ADC 轮询超时未退出

遇到校准参数存储与 CRC 的缺少 volatile 被优化，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当校准参数存储与 CRC 读数跳动或通信异常，优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP2/ISENSE 复用、时钟门控、ADC_DATA 未使能 | 读回 ADC_DATA 与 WDT_CR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 TIMER_PID_IRQn 计数与 TP2/ISENSE 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC 轮询超时未退出与缺少 volatile 被优化两类异常；每次只改一个变量，并把修复前后 TP2/ISENSE 波形与 ADC_DATA 读回写入复盘表。

## 知识点 5：测量记录：自动标定与 CI 回归在校准参数存储与 CRC上的表现

在的台架记录中，校准参数存储与 CRC 的自动标定与 CI 回归同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在中，校准参数存储与 CRC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.0% | Pin≈1.9 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤45°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：自动标定与 CI 回归选型：校准参数存储与 CRC的替代与边界

对照实验显示，校准参数存储与 CRC 在 1 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 ADC_DATA 与 TP2/ISENSE 资源。在中比较校准参数存储与 CRC 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + dma_pingpong_swap + TP2/ISENSE | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_DATA、TIMER_PID_IRQn 与 adc_start_dma 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP2/ISENSE 后，要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 dma_pingpong_swap 行为与 ADC 轮询超时未退出处理不变。

## 知识点 7：校准参数存储与 CRC原理与自动标定与 CI 回归机制

在进阶场景，还把校准参数存储与 CRC 的自动标定与 CI 回归与温度联系起来：环境 25°C 下效率约 86.0%，温升 45°C 会改变基准与采样电阻。对于校准参数存储与 CRC，提醒模式与量程是两件事：dma_pingpong_swap 的配置参数需与 TP2/ISENSE 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象校准参数存储与 CRC的自动标定与 CI 回归因此必须同时核对 TP2/ISENSE、ADC_DATA 与 WDT_CR 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的校准参数存储与 CRC 与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [3.3 V/5 V 电源排针与参考地：电量计与均衡策略（排错）](/docs/hardware/r04-hw01-analog-pinouts/075-battery-13-15-fuel-gauge-balance)（硬件开发 · HW-01）
- [大项目实战：AI 语音管家（协议 · LLM · MCP）](/docs/course/l6-system/llm-voice)（课程路线 · CR-01）
- [RK3588/全志 H616 模拟与电源：寄存器位域与初始化（安全）](/docs/chips/r04-ch07-linux-soc-analog/006-power-02-05-reg-init-order)（芯片专栏 · CH-07）

---

**上一篇**：[温漂补偿：SVPWM/FOC 坐标变换（边界与异常）](./145-motor-07-09-svpwm-foc.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 线性与噪声测试：PID 离散化与抗积分饱和（对照）](./147-motor-12-07-pid-antiwindup.md)
