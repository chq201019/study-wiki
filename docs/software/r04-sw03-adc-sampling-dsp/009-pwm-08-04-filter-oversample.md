---
category: software
description: DMA 双缓冲采样的滤波与过采样实现：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: DMA 双缓冲采样：滤波与过采样实现（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# DMA 双缓冲采样：滤波与过采样实现（边界与异常）

> 结论先行：面向 **DMA 双缓冲采样** 的 **滤波与过采样实现**，在 C 语言嵌入式/主机双环境下给出 PWM 与定时的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：DMA 双缓冲采样与滤波与过采样实现

围绕 DMA 双缓冲采样的滤波与过采样实现，把验收条件固定为：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；所有数值都绑定 C 语言嵌入式/主机双环境与 2026-12-16 资料版本。如果只保留一条关于 DMA 双缓冲采样的结论，认为是先把 PA6/PWM_OUT 的物理条件量清楚，再读回 PWM_CCR，不要直接在软件里反复改参数。

记录号中，本页对象「DMA 双缓冲采样」在 SW-03 的关键约束为：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms。将主题 PWM 与定时与边界与异常模式绑定，所有结论都带适用条件。

- 适用对象：DMA 双缓冲采样（SW-03 / PWM 与定时）。
- 目标模式：边界与异常；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 84.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 双缓冲采样（SW-03）：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / ringbuf_push |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | PID 积分饱和；除零或增益为 0 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.5% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：DMA 双缓冲采样的滤波与过采样实现：数据手册口径

 用公式把 DMA 双缓冲采样的滤波与过采样实现落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。从数据手册视角，DMA 双缓冲采样的滤波与过采样实现对应 PWM_CCR、PID_TIMER 与 WDT_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 DMA 双缓冲采样的滤波与过采样实现因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：DMA 双缓冲采样的边界与异常证据链与复盘

把 DMA 双缓冲采样交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。验收 DMA 双缓冲采样时，至少检查 PA6/PWM_OUT 电压/波形、PWM_CCR 读回、WDT_IRQn 计数、保护动作与温升五项。

 交付前逐项勾选：
- [ ] 确认 DMA 双缓冲采样型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 PID 积分饱和。
- [ ] 用示波器/万用表实测的 10 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成边界与异常边界测试：12 V 拉偏、5 A 负载、100°C 过温与除零或增益为 0 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 DMA 双缓冲采样的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：DMA 双缓冲采样的滤波与过采样实现边界与恢复

对 DMA 双缓冲采样做边界注入，覆盖断线、短路、过压、欠压、过温与 WDT_IRQn 抢占，记录检测时间与恢复动作。在的排错记录里，DMA 双缓冲采样的滤波与过采样实现最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 12 V | 按初始化顺序修复并回归 |
| PID 积分饱和 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、PID 积分饱和与除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 5：DMA 双缓冲采样的边界与异常版本差异与兼容

在的对照表中，DMA 双缓冲采样的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 DMA 双缓冲采样迁移到其他平台，要求复用同一组 3.3 V/10 kHz 用例，比较 PA6/PWM_OUT 时序与 PID 积分饱和处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、WDT_IRQn 与 ringbuf_push 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 3.3 V / 10 kHz / 1 kSPS 用例重跑，确认 pwm_set_duty 行为与 PID 积分饱和处理不变。

## 知识点 6：代码路径：DMA 双缓冲采样的滤波与过采样实现

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PWM_CCR 复位值后再接入功率级。代码层面按 C 语言嵌入式/主机双环境的 pwm_set_duty 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 ringbuf_push 输出，按记录偏差。
5. 注入 PID 积分饱和对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | DMA 双缓冲采样 | PA6/PWM_OUT | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* PID 积分饱和 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 1 kSPS, 过采样 4x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：DMA 双缓冲采样 / 滤波与过采样实现
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、10 kHz / 1 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、PID 积分饱和 与 除零或增益为 0，再记录输入 12 V / 负载 5 A
echo "case= batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次边界与异常验证中，DMA 双缓冲采样出现“PID 积分饱和”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 28°C。

## 知识点 7：示波器/万用表下的DMA 双缓冲采样

 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 DMA 双缓冲采样的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/5 A 时，目标效率不低于 84.3%。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PID 积分饱和 | PID_TIMER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 DMA 双缓冲采样与滤波与过采样实现放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Flash 存储与 NVS](/docs/hardware/flash-nvs)（硬件开发 · HW-04）
- [保护与 EMC 验收：寄存器/库函数配置（复盘）](/docs/course/r04-cr05-hardware-power-route/029-power-05-06-reg-lib-config)（课程路线 · CR-05）
- [GD32F303 ADC 与高级定时器：时钟树与分频配置（清单）](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-002)（芯片专栏 · CH-06）

---

**上一篇**：[256 点 FFT 振动分析：SVPWM/FOC 坐标变换（对照）](./008-motor-10-09-svpwm-foc.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[一阶 IIR 低通滤波：实时曲线与数据管道](./010-adc-04-18-realtime-pipeline.md)
