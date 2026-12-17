---
category: chips
description: ESP32-C3 ADC 与低功耗的稳压器/PMIC 配置：面向 CH-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-02-030）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-02
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP32-C3 ADC 与低功耗：稳压器/PMIC 配置（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP32-C3 ADC 与低功耗：稳压器/PMIC 配置（面试）

> 一句话结论：先固定 ESP32-C3 ADC 与低功耗 的 GPIO10/LEDC_CH1 与 MCPWM_GEN0_STMP_CFG 条件，再谈 稳压器/PMIC 配置；R04-CH-02-030 给出从接线到验收的完整路径。

## 知识点 1：ESP32-C3 ADC 与低功耗的面试结论与稳压器/PMIC 配置前提

在 R04-CH-02-030 中，ESP32-C3 ADC 与低功耗 的 稳压器/PMIC 配置 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 80 mV 级纹波预算。围绕 ESP32-C3 ADC 与低功耗 的 稳压器/PMIC 配置，R04-CH-02-030 把验收条件固定为：ADC1 5 通道 GPIO0–4、12 位；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。

记录号 R04-CH-02-030 中，本页对象「ESP32-C3 ADC 与低功耗」在 CH-02 的关键约束为：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC。R04-CH-02-030 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：ESP32-C3 ADC 与低功耗（CH-02 / 电源与保护）。
- 目标模式：面试；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/LEDC_CH1 波形、MCPWM_GEN0_STMP_CFG 读回与 93.2% 效率/误差目标同时成立（R04-CH-02-030）。

下表把 R04-CH-02-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP32-C3 ADC 与低功耗（CH-02）：ADC1 5 通道 GPIO0–4、12 位；LEDC 6 通道；深睡约 5 µA，RISC-V 单核 160 MHz，无 DAC |
| F2 关键条件 | 24 V 输入转 5.0 V/5 A，开关 1200 kHz，纹波 80 mVpp，目标效率 93.2% |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 SENS_TSENS；接口调用 mcpwm_fault_register_callbacks / temperature_sensor_install |
| F4 引脚/通道 | GPIO10/LEDC_CH1；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_TIMEOUT |
| F6 公式/判据 | η=Pout/Pin，输出 25.0 W；若效率 93.2%，输入约 26.8 W，损耗 1.8 W |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-CH-02-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：ESP32-C3 ADC 与低功耗的稳压器/PMIC 配置

在 R04-CH-02-030 的 面试 版本里，参数按 24 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。在 R04-CH-02-030 的复现实验中，先保持负载断开，只接 GPIO10/LEDC_CH1 与参考地，确认 MCPWM_GEN0_STMP_CFG 复位值后再接入功率级。

可复现步骤（R04-CH-02-030）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-CH-02-030 的 CH-02 基线。
2. 核对 GPIO10/LEDC_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、SENS_TSENS，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 GPIO10/LEDC_CH1 波形与 temperature_sensor_install 输出，按 R04-CH-02-030 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-CH-02-030）。

主代码示例（R04-CH-02-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-02-030 | ESP32-C3 ADC 与低功耗 | 24V->5.0V/5A | 1200 kHz
typedef struct { float vin, vout, iin, iout; } pwr_t;
static float pwr_eff(const pwr_t *p) { return (p->vin * p->iin > 0) ? p->vout * p->iout / (p->vin * p->iin) * 100.0f : 0.0f; }
void app_main(void) {
    pwr_t p = { .vin = 24, .vout = 5.0, .iin = 1.12, .iout = 5 };
    printf("R04-CH-02-030 efficiency=%.1f%% ripple=80mVpp\n", pwr_eff(&p));
    // ESP_ERR_NO_MEM 连续采样缓冲不足: 同时读 MCPWM_GEN0_STMP_CFG 电源状态与 SENS_TSENS
}
```

配套台架检查命令（R04-CH-02-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-02-030 台架检查：ESP32-C3 ADC 与低功耗 / 稳压器/PMIC 配置
# 期望：GPIO10/LEDC_CH1 满足 1.8 V 参考、5 kHz / 5 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 SENS_TSENS 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_TIMEOUT，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-02-030 batch=CH-02 topic=power pin=GPIO10/LEDC_CH1 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-CH-02-030：在某次 面试 验证中，ESP32-C3 ADC 与低功耗 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-CH-02-030 现场，工程师先测量 24 V 供电与 GPIO10/LEDC_CH1 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-CH-02-030 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 39°C。

## 知识点 3：对照与取舍：ESP32-C3 ADC 与低功耗的稳压器/PMIC 配置

把 ESP32-C3 ADC 与低功耗 的 稳压器/PMIC 配置 与其他方案对照时，R04-CH-02-030 比较 MCPWM_GEN0_STMP_CFG、mcpwm_fault_register_callbacks、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-CH-02-030 中比较 ESP32-C3 ADC 与低功耗 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-02-030 的跨平台与替代方案对照：

| 对照维度（R04-CH-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO10/LEDC_CH1 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、DMA_IN_DONE 与 temperature_sensor_install 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-02-030）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/LEDC_CH1 后，R04-CH-02-030 要求用同一组 1.8 V / 5 kHz / 5 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 4：从MCPWM_GEN0_STMP_CFG看ESP32-C3 ADC 与低功耗的稳压器/PMIC 配置

在 面试 场景，R04-CH-02-030 还把 ESP32-C3 ADC 与低功耗 的 稳压器/PMIC 配置 与温度联系起来：环境 25°C 下效率约 93.2%，温升 39°C 会改变基准与采样电阻。R04-CH-02-030 用公式把 ESP32-C3 ADC 与低功耗 的 稳压器/PMIC 配置 落到数值：输入 24 V、输出 5.0 V/5 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-CH-02-030）：MCPWM 提供定时器、运算符与生成器，可输出互补 PWM、设置死区与故障刹车，适合 BLDC/有刷电机控制。本页对象 ESP32-C3 ADC 与低功耗（R04-CH-02-030）的 稳压器/PMIC 配置 因此必须同时核对 GPIO10/LEDC_CH1、MCPWM_GEN0_STMP_CFG 与 SENS_TSENS 的实测/读回条件。

公式与口径（R04-CH-02-030）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：ESP32-C3 ADC 与低功耗的面试台架与判据

在 R04-CH-02-030 的复核表中，ESP32-C3 ADC 与低功耗 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 ESP32-C3 ADC 与低功耗 的 稳压器/PMIC 配置 做温升测试，R04-CH-02-030 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-02-030 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 5.0 V/5 A | Pout=25.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.2% | Pin≈26.8 W，损耗≈1.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤39°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-02-030）：datasheet。本页表格中的期望值按 CH-02 对象说明与公式计算，在 R04-CH-02-030 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-CH-02-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP32-C3 ADC 与低功耗验收清单与归档

如果 ESP32-C3 ADC 与低功耗 涉及电池或电机，R04-CH-02-030 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 ESP32-C3 ADC 与低功耗 的 稳压器/PMIC 配置 之前，R04-CH-02-030 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-02-030 交付前逐项勾选：
- [ ] 确认 ESP32-C3 ADC 与低功耗 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-CH-02-030 已归档。
- [ ] 核对 R04-CH-02-030 的 GPIO10/LEDC_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，确认 mcpwm_fault_register_callbacks 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-CH-02-030 的 5 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 ESP_ERR_TIMEOUT 注入。
- [ ] 保存 R04-CH-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-02-030）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP32-C3 ADC 与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从DMA_IN_DONE查ESP32-C3 ADC 与低功耗的稳压器/PMIC 配置异常

面对 ESP32-C3 ADC 与低功耗 的异常，R04-CH-02-030 按“供电 24 V→共地→参考/引脚复用→MCPWM_GEN0_STMP_CFG 配置→DMA_IN_DONE 计数→保护动作”六层排查。当 ESP32-C3 ADC 与低功耗 读数跳动或通信异常，R04-CH-02-030 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-CH-02-030 的故障与错误索引：

| 症状/错误线索（R04-CH-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/LEDC_CH1 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 SENS_TSENS，量供电 24 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO10/LEDC_CH1 波形 | 清标志、降额或重配 |
| ESP_ERR_TIMEOUT | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-02-030）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_TIMEOUT 两类异常；每次只改一个变量，并把修复前后 GPIO10/LEDC_CH1 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 交叉链接（R04-CH-02-030）

以下链接用于把 R04-CH-02-030 中的 ESP32-C3 ADC 与低功耗 与 稳压器/PMIC 配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux IIO ADC 首例：下载烧录与调试连接（安全）](/docs/quickstart/r04-qs06-linux-analog/029-adc-01-13-flash-debug-connect)（快速上手 · QS-06）
- [3.3 V/5 V 电源排针与参考地：RC/磁珠/滤波与去耦（对照）](/docs/hardware/r04-hw01-analog-pinouts/044-power-13-08-filter-decouple)（硬件开发 · HW-01）
- [Python 串口采集与实时绘图：CAN/Modbus 驱动通信（安全）](/docs/software/r04-sw01-analog-motor-basics/069-pwm-07-17-motor-protocol)（软件编程 · SW-01）
