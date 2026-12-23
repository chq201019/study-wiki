---
category: software
description: 校准参数存储与 CRC的PWM 占空比与死区配置：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/pwm
- pwm
- platform/c
- new
title: 校准参数存储与 CRC：PWM 占空比与死区配置（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 校准参数存储与 CRC：PWM 占空比与死区配置（进阶）

> 阅读提示：属于软件编程 · SW-03「ADC 采样与信号处理」，聚焦电源与保护，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：PWM 占空比与死区配置落点：校准参数存储与 CRC判定口径

在进阶阶段处理校准参数存储与 CRC 的 PWM 占空比与死区配置，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。将校准参数存储与 CRC 的 PWM 占空比与死区配置放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号中，本页对象「校准参数存储与 CRC」在 SW-03 的关键约束为：校准系数 k/b/温度补偿写 Flash 末尾，带 CRC16-CCITT 0x1021 与版本号；上电校验失败回退默认系数并置错误码。将主题电源与保护与进阶模式绑定，所有结论都带适用条件。

- 适用对象：校准参数存储与 CRC（SW-03 / 电源与保护）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：TP2/ISENSE 波形、WDT_CR 读回与 89.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 校准参数存储与 CRC（SW-03）：校准系数 k/b/温度补偿写 Flash 末尾，带 CRC16-CCITT 0x1021 与版本号；上电校验失败回退默认系数并置错误码 |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 150 kHz，纹波 10 mVpp，目标效率 89.1% |
| F3 寄存器/配置 | WDT_CR 与 ADC_DATA；接口调用 dma_pingpong_swap / median3 |
| F4 引脚/通道 | TP2/ISENSE；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 整数溢出/回绕；环形缓冲索引越界 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 89.1%，输入约 1.9 W，损耗 0.2 W |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：PWM 占空比与死区配置在校准参数存储与 CRC上的表现

测量校准参数存储与 CRC 的 PWM 占空比与死区配置时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对校准参数存储与 CRC 的 PWM 占空比与死区配置做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 TP2/ISENSE 与 3.3 V 输出是否仍在容差内。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.1% | Pin≈1.9 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PWM 占空比与死区配置选型：校准参数存储与 CRC的替代与边界

与纯软件滤波相比，指出校准参数存储与 CRC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。在的进阶取舍中，优先保证 TP2/ISENSE 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + dma_pingpong_swap + TP2/ISENSE | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | WDT_CR、ADC_DMA_IRQn 与 median3 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP2/ISENSE 后，要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 dma_pingpong_swap 行为与整数溢出/回绕处理不变。

## 知识点 4：可复现步骤：校准参数存储与 CRC的PWM 占空比与死区配置

代码层面按 C 语言嵌入式/主机双环境的 dma_pingpong_swap 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。面向校准参数存储与 CRC 的 PWM 占空比与死区配置，按以下进阶步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 TP2/ISENSE 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 WDT_CR、ADC_DATA，调用 dma_pingpong_swap 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 TP2/ISENSE 波形与 median3 输出，按记录偏差。
5. 注入整数溢出/回绕对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 校准参数存储与 CRC | TP2/ISENSE | 12-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 整数溢出/回绕 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=0.806mV */
}
/* 采样 10 kSPS, 过采样 16x; 记录 WDT_CR/ADC_DATA */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：校准参数存储与 CRC / PWM 占空比与死区配置
# 期望：TP2/ISENSE 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，WDT_CR 读回与写入一致
# 若失败：先查 ADC_DATA 状态位、整数溢出/回绕 与 环形缓冲索引越界，再记录输入 9 V / 负载 0.5 A
echo "case= batch=SW-03 topic=power pin=TP2/ISENSE tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次进阶验证中，校准参数存储与 CRC 出现“整数溢出/回绕”。在现场，工程师先测量 9 V 供电与 TP2/ISENSE 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 WDT_CR 发现目标位未按预期生效。该案例的根因是初始化顺序与 dma_pingpong_swap 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 5：交付前检查：校准参数存储与 CRC的PWM 占空比与死区配置

归档校准参数存储与 CRC 的 PWM 占空比与死区配置时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对校准参数存储与 CRC 的 PWM 占空比与死区配置做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认校准参数存储与 CRC 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 TP2/ISENSE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDT_CR 与 ADC_DATA，确认 dma_pingpong_swap 调用成功且无整数溢出/回绕。
- [ ] 用示波器/万用表实测的 25 kHz、20%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成进阶边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向校准参数存储与 CRC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：机制拆解：PWM 占空比与死区配置如何作用于校准参数存储与 CRC

在 C 语言嵌入式/主机双环境上配置校准参数存储与 CRC，先通过 dma_pingpong_swap 初始化，再读回 WDT_CR 确认时钟、参考与通道配置真正生效。对于校准参数存储与 CRC，提醒模式与量程是两件事：dma_pingpong_swap 的配置参数需与 TP2/ISENSE 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：ADC DMA 乒乓缓冲需按缓存行对齐，半传输/传输完成中断各处理一块，避免 CPU 与 DMA 同时写同一缓冲。本页对象校准参数存储与 CRC的 PWM 占空比与死区配置因此必须同时核对 TP2/ISENSE、WDT_CR 与 ADC_DATA 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：校准参数存储与 CRC故障树与PWM 占空比与死区配置错误码

在的排错记录里，校准参数存储与 CRC 的 PWM 占空比与死区配置最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。面对校准参数存储与 CRC 的异常，按“供电 9 V→共地→参考/引脚复用→WDT_CR 配置→ADC_DMA_IRQn 计数→保护动作”六层排查。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP2/ISENSE 复用、时钟门控、WDT_CR 未使能 | 读回 WDT_CR 与 ADC_DATA，量供电 9 V | 按初始化顺序修复并回归 |
| 整数溢出/回绕 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 TP2/ISENSE 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、整数溢出/回绕与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 TP2/ISENSE 波形与 WDT_CR 读回写入复盘表。

## 交叉链接

以下链接用于把中的校准参数存储与 CRC 与 PWM 占空比与死区配置放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [I2C 上拉电阻：供电设计与去耦（清单）](/docs/hardware/hw-04-deepen/032-shenhua-obj06-asp08)（硬件开发 · HW-04）
- [Linux thermal/regulator：测量仪器与台架（标定）](/docs/course/r04-cr07-linux-iio-route/019-battery-03-11-instrument-bench)（课程路线 · CR-07）
- [HC32F460/BL602/BL808 模拟差异：外设实例与通道数量（热设计）](/docs/chips/r04-ch06-riscv-domestic-analog/026-power-03-01-instances-channels)（芯片专栏 · CH-06）

---

**上一篇**：[温漂补偿：寄存器与 HAL 双实现（标定）](./006-adc-07-01-reg-hal.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[256 点 FFT 振动分析：SVPWM/FOC 坐标变换（对照）](./008-motor-10-09-svpwm-foc.md)
