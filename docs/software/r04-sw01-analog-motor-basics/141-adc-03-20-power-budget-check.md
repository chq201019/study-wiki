---
category: software
description: ESP-IDF adc_oneshot 采集的功耗预算与验收清单：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-201）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：功耗预算与验收清单（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：功耗预算与验收清单（边界与异常）

> 适用边界：R04-SW-01-201 讨论 ESP-IDF adc_oneshot 采集 的 功耗预算与验收清单，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：ESP-IDF adc_oneshot 采集的功耗预算与验收清单：边界与异常适用条件

把 ESP-IDF adc_oneshot 采集 用于 边界与异常 场景前，R04-SW-01-201 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。对 ESP-IDF adc_oneshot 采集 做 功耗预算与验收清单 时，R04-SW-01-201 要求记录对象型号、ADC1_CTRL 复位值、GPIO25/ADC2_CH8 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-01-201 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-201 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：边界与异常；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_CTRL 读回与 85.2% 效率/误差目标同时成立（R04-SW-01-201）。

下表把 R04-SW-01-201 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 100 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_CTRL 与 ADC1_SAMPLE；接口调用 adc_cali_raw_to_voltage / adc_cali_create_scheme_line_fitting |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | MCPWM 故障未清除；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 10.0 µs，过采样后速率 6.25 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-201 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF adc_oneshot 采集的功耗预算与验收清单边界与恢复

遇到 ESP-IDF adc_oneshot 采集 的 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-SW-01-201 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 ESP-IDF adc_oneshot 采集 在低功耗唤醒后失效，R04-SW-01-201 检查 ADC1_CTRL 是否掉电复位、时钟是否稳定以及 GPIO25/ADC2_CH8 是否保持模拟高阻。

R04-SW-01-201 的故障与错误索引：

| 症状/错误线索（R04-SW-01-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_CTRL 未使能 | 读回 ADC1_CTRL 与 ADC1_SAMPLE，量供电 24 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-201）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_CTRL 读回写入复盘表。

## 知识点 3：ESP-IDF adc_oneshot 采集跨平台对照与选型

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF adc_oneshot 采集 时，R04-SW-01-201 先对齐参考电压、分辨率与采样时序，再迁移 adc_cali_raw_to_voltage 调用。版本对照提醒（R04-SW-01-201）：ESP-IDF adc_oneshot 采集 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-01-201 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_raw_to_voltage + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CTRL、DMA_IN_DONE 与 adc_cali_create_scheme_line_fitting 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-201）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-SW-01-201 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 adc_cali_raw_to_voltage 行为与 MCPWM 故障未清除 处理不变。

## 知识点 4：一步一验：ESP-IDF adc_oneshot 采集的功耗预算与验收清单

在 边界与异常 实现中，R04-SW-01-201 把 ESP-IDF adc_oneshot 采集 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。R04-SW-01-201 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-201）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-201 的 SW-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CTRL、ADC1_SAMPLE，调用 adc_cali_raw_to_voltage 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_cali_create_scheme_line_fitting 输出，按 R04-SW-01-201 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-201）。

主代码示例（R04-SW-01-201，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-201 | ESP-IDF adc_oneshot 采集 | GPIO25/ADC2_CH8 | ADC1_CTRL ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-201 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-SW-01-201 err=%s\n", esp_err_to_name(err)); // MCPWM 故障未清除
```

配套台架检查命令（R04-SW-01-201，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-201 台架检查：ESP-IDF adc_oneshot 采集 / 功耗预算与验收清单
# 期望：GPIO25/ADC2_CH8 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，ADC1_CTRL 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、MCPWM 故障未清除 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-01-201 batch=SW-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-201：在某次 边界与异常 验证中，ESP-IDF adc_oneshot 采集 出现“MCPWM 故障未清除”。在 R04-SW-01-201 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 ADC1_CTRL 发现目标位未按预期生效。该 R04-SW-01-201 案例的根因是初始化顺序与 adc_cali_raw_to_voltage 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 46°C。

## 知识点 5：交付前检查：ESP-IDF adc_oneshot 采集的功耗预算与验收清单

把 ESP-IDF adc_oneshot 采集 交接给团队时，R04-SW-01-201 附上接线图、物料清单、固件版本、ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。最后检查 ESP-IDF adc_oneshot 采集 的跨栏目链接与资料来源，R04-SW-01-201 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-01-201 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-201 已归档。
- [ ] 核对 R04-SW-01-201 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CTRL 与 ADC1_SAMPLE，确认 adc_cali_raw_to_voltage 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-SW-01-201 的 25 kHz、30%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-SW-01-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-201）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：公式与事实：ESP-IDF adc_oneshot 采集的功耗预算与验收清单

对于 ESP-IDF adc_oneshot 采集，R04-SW-01-201 提醒模式与量程是两件事：adc_cali_raw_to_voltage 的配置参数需与 GPIO25/ADC2_CH8 的硬件分压/增益匹配，否则满量程会被误判。在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF adc_oneshot 采集，R04-SW-01-201 先通过 adc_cali_raw_to_voltage 初始化，再读回 ADC1_CTRL 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-201）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-201）的 功耗预算与验收清单 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_CTRL 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-201）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：ESP-IDF adc_oneshot 采集的功耗预算与验收清单：期望值、容差与实测位

在 R04-SW-01-201 的 边界与异常 实测卡里，ESP-IDF adc_oneshot 采集 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP-IDF adc_oneshot 采集 的效率测试，R04-SW-01-201 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/5 A 时，目标效率不低于 85.2%。

R04-SW-01-201 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 16× | 周期 10.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | MCPWM 故障未清除 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-201）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-201 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-201 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-201）

以下链接用于把 R04-SW-01-201 中的 ESP-IDF adc_oneshot 采集 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [一次性保险丝与 I²t：功率环路布局与 EMC（边界与异常）](/docs/hardware/r04-hw07-power-motor-protection/047-battery-03-19-power-loop-emc)（硬件开发 · HW-07）
- [功率环路与 PCB 布局：面试题与工程复盘（标定）](/docs/course/r04-cr05-hardware-power-route/011-power-03-20-interview-review)（课程路线 · CR-05）
- [ESP32-C2/C5/C61/P4 模拟对比：ADC 校准与偏移（实战）](/docs/chips/r04-ch02-esp-analog/026-pwm-05-15-adc-calibration-offset)（芯片专栏 · CH-02）
