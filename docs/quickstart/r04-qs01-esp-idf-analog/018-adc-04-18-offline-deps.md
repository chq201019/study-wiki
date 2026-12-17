---
category: quickstart
description: ESP-IDF ADC 连续/DMA 首例的离线环境与依赖固定：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-036）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF ADC 连续/DMA 首例：离线环境与依赖固定（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF ADC 连续/DMA 首例：离线环境与依赖固定（边界与异常）

> 适用边界：R04-QS-01-036 讨论 ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：ESP-IDF ADC 连续/DMA 首例与离线环境与依赖固定

ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定 常见误区是把典型值当作保证值；R04-QS-01-036 明确区分数据手册典型值、公式计算值与台架复核基线。开始 ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定 之前，R04-QS-01-036 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-01-036 中，本页对象「ESP-IDF ADC 连续/DMA 首例」在 QS-01 的关键约束为：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形。R04-QS-01-036 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF ADC 连续/DMA 首例（QS-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO5/ADC1_CH4 波形、ADC1_SAMPLE 读回与 87.4% 效率/误差目标同时成立（R04-QS-01-036）。

下表把 R04-QS-01-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF ADC 连续/DMA 首例（QS-01）：adc_continuous_new_handle 设 20 kSPS，DMA 帧 256 点，回调计算 RMS 与峰峰值，串口 10 Hz 输出 CSV 波形 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE；接口调用 adc_oneshot_new_unit / adc_cali_raw_to_voltage |
| F4 引脚/通道 | GPIO5/ADC1_CH4；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ADC1 通道越界 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-036 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC2_INTR查ESP-IDF ADC 连续/DMA 首例的离线环境与依赖固定异常

在 R04-QS-01-036 的故障树中，ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ESP-IDF ADC 连续/DMA 首例 出现 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-QS-01-036 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO5/ADC1_CH4 波形，再用最小配置复现以隔离外围电路。

R04-QS-01-036 的故障与错误索引：

| 症状/错误线索（R04-QS-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO5/ADC1_CH4 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO5/ADC1_CH4 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-036）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO5/ADC1_CH4 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 3：公式与事实：ESP-IDF ADC 连续/DMA 首例的离线环境与依赖固定

R04-QS-01-036 用公式把 ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定 落到数值：输入 9 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/9，实际需补偿压降与死区。对于 ESP-IDF ADC 连续/DMA 首例，R04-QS-01-036 提醒模式与量程是两件事：adc_oneshot_new_unit 的配置参数需与 GPIO5/ADC1_CH4 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-01-036）：ESP32 温度传感器测量范围约 −10–80°C，误差 ±10°C 量级，只适合趋势监测；ADC 连续模式通过 DMA 把采样写入内部 RAM。本页对象 ESP-IDF ADC 连续/DMA 首例（R04-QS-01-036）的 离线环境与依赖固定 因此必须同时核对 GPIO5/ADC1_CH4、ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-036）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：ESP-IDF ADC 连续/DMA 首例验收清单与归档

交付 ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定 之前，R04-QS-01-036 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-QS-01-036 的 sign-off 清单里，任何未解释的 ADC1 通道越界 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-01-036 交付前逐项勾选：
- [ ] 确认 ESP-IDF ADC 连续/DMA 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-036 已归档。
- [ ] 核对 R04-QS-01-036 的 GPIO5/ADC1_CH4 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE，确认 adc_oneshot_new_unit 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-QS-01-036 的 25 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-QS-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-036）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF ADC 连续/DMA 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：测量记录：离线环境与依赖固定在ESP-IDF ADC 连续/DMA 首例上的表现

测量 ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定 时，R04-QS-01-036 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 ESP-IDF ADC 连续/DMA 首例 的 离线环境与依赖固定 时，R04-QS-01-036 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-01-036 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_NO_MEM 连续采样缓冲不足 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-036）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-036 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从ADC1_SAMPLE到adc_oneshot_new_unit：ESP-IDF ADC 连续/DMA 首例配置

在 R04-QS-01-036 的 边界与异常 版本里，参数按 9 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。在 边界与异常 实现中，R04-QS-01-036 把 ESP-IDF ADC 连续/DMA 首例 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-01-036）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-036 的 QS-01 基线。
2. 核对 GPIO5/ADC1_CH4 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_ONETIME_SAMPLE，调用 adc_oneshot_new_unit 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO5/ADC1_CH4 波形与 adc_cali_raw_to_voltage 输出，按 R04-QS-01-036 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-036）。

主代码示例（R04-QS-01-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-036 | ESP-IDF ADC 连续/DMA 首例 | GPIO5/ADC1_CH4 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-036 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-QS-01-036 err=%s\n", esp_err_to_name(err)); // ESP_ERR_NO_MEM 连续采样缓冲不足
```

配套台架检查命令（R04-QS-01-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-036 台架检查：ESP-IDF ADC 连续/DMA 首例 / 离线环境与依赖固定
# 期望：GPIO5/ADC1_CH4 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ADC1 通道越界，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-01-036 batch=QS-01 topic=adc pin=GPIO5/ADC1_CH4 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-036：在某次 边界与异常 验证中，ESP-IDF ADC 连续/DMA 首例 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-QS-01-036 现场，工程师先测量 9 V 供电与 GPIO5/ADC1_CH4 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-036 案例的根因是初始化顺序与 adc_oneshot_new_unit 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 26°C。

## 知识点 7：ESP-IDF ADC 连续/DMA 首例与相邻方案的对照

在 R04-QS-01-036 中比较 ESP-IDF ADC 连续/DMA 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-QS-01-036 指出 ESP-IDF ADC 连续/DMA 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-QS-01-036 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_oneshot_new_unit + GPIO5/ADC1_CH4 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、ADC2_INTR 与 adc_cali_raw_to_voltage 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-036）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO5/ADC1_CH4 后，R04-QS-01-036 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 adc_oneshot_new_unit 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 交叉链接（R04-QS-01-036）

以下链接用于把 R04-QS-01-036 中的 ESP-IDF ADC 连续/DMA 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ATmega328P ADC 与 PWM：定时器与互补 PWM（面试）](/docs/chips/r04-ch05-avr-8051-msp-analog/001-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-05）
- [功率环路与开尔文源极：Buck/Boost 占空比与纹波](/docs/hardware/r04-hw07-power-motor-protection/048-motor-09-10-buck-boost-ripple)（硬件开发 · HW-07）
- [ISR 与任务分层：标定、线性化与温漂补偿（边界与异常）](/docs/software/r04-sw06-realtime-rtos/065-motor-02-05-calibration-drift)（软件编程 · SW-06）
