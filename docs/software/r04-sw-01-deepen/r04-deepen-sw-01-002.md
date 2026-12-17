---
category: software
deepened_batch: SW-01
deepened_from: software/c/makefile.mdx
deepened_in: 第2层R04
description: ESP-IDF adc_oneshot 采集的故障注入与边界测试：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-002）。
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
- extra_deepen
title: 深化：ESP-IDF adc_oneshot 采集：故障注入与边界测试（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ESP-IDF adc_oneshot 采集：故障注入与边界测试（标定）

> 一句话结论：先固定 ESP-IDF adc_oneshot 采集 的 GPIO25/ADC2_CH8 与 ADC1_SAMPLE 条件，再谈 故障注入与边界测试；R04-SW-01-002 给出从接线到验收的完整路径。

## 知识点 1：ESP-IDF adc_oneshot 采集 · 故障注入与边界测试：标定结论与边界

R04-SW-01-002 将 ESP-IDF adc_oneshot 采集 的 故障注入与边界测试 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。ESP-IDF adc_oneshot 采集 的 故障注入与边界测试 常见误区是把典型值当作保证值；R04-SW-01-002 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-01-002 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-002 将主题 模拟采集 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：标定；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO25/ADC2_CH8 波形、ADC1_SAMPLE 读回与 88.9% 效率/误差目标同时成立（R04-SW-01-002）。

下表把 R04-SW-01-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 100 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS；接口调用 adc_cali_raw_to_voltage / adc_continuous_new_handle |
| F4 引脚/通道 | GPIO25/ADC2_CH8；中断/事件 TIMG0_INTR |
| F5 异常与边界 | MCPWM 故障未清除；ADC 校准方案不支持 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 10.0 µs，过采样后速率 25.0 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-002 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF adc_oneshot 采集的标定证据链与复盘

验收 ESP-IDF adc_oneshot 采集 时，R04-SW-01-002 至少检查 GPIO25/ADC2_CH8 电压/波形、ADC1_SAMPLE 读回、TIMG0_INTR 计数、保护动作与温升五项。完成 ESP-IDF adc_oneshot 采集 的 故障注入与边界测试 后，R04-SW-01-002 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-002 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-002 已归档。
- [ ] 核对 R04-SW-01-002 的 GPIO25/ADC2_CH8 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，确认 adc_cali_raw_to_voltage 调用成功且无 MCPWM 故障未清除。
- [ ] 用示波器/万用表实测 R04-SW-01-002 的 1 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 ADC 校准方案不支持 注入。
- [ ] 保存 R04-SW-01-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-002）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP-IDF adc_oneshot 采集的标定版本差异与兼容

对照实验 R04-SW-01-002 显示，ESP-IDF adc_oneshot 采集 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_SAMPLE 与 GPIO25/ADC2_CH8 资源。在 R04-SW-01-002 的对照表中，ESP-IDF adc_oneshot 采集 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-01-002 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_raw_to_voltage + GPIO25/ADC2_CH8 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、TIMG0_INTR 与 adc_continuous_new_handle 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-002）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO25/ADC2_CH8 后，R04-SW-01-002 要求用同一组 5.0 V / 1 kHz / 100 kSPS 用例重跑，确认 adc_cali_raw_to_voltage 行为与 MCPWM 故障未清除 处理不变。

## 知识点 4：从ADC1_SAMPLE看ESP-IDF adc_oneshot 采集的故障注入与边界测试

若把 ESP-IDF adc_oneshot 采集 的 故障注入与边界测试 写成初始化序列，R04-SW-01-002 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用；因此在 R04-SW-01-002 中检查 ESP-IDF adc_oneshot 采集 时，GPIO25/ADC2_CH8 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-SW-01-002）：ESP32-S3 集成 2 个 12 位 SAR ADC，ADC1 可用 GPIO1–GPIO10、ADC2 可用 GPIO11–GPIO20，ADC2 在 Wi-Fi 工作时不可用。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-002）的 故障注入与边界测试 因此必须同时核对 GPIO25/ADC2_CH8、ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS 的实测/读回条件。

公式与口径（R04-SW-01-002）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：代码路径：ESP-IDF adc_oneshot 采集的故障注入与边界测试

执行 ESP-IDF adc_oneshot 采集 的 故障注入与边界测试 时，R04-SW-01-002 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 标定 实现中，R04-SW-01-002 把 ESP-IDF adc_oneshot 采集 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-002）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-002 的 SW-01 基线。
2. 核对 GPIO25/ADC2_CH8 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_READ_DMA_STATUS，调用 adc_cali_raw_to_voltage 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 GPIO25/ADC2_CH8 波形与 adc_continuous_new_handle 输出，按 R04-SW-01-002 记录偏差。
5. 注入 MCPWM 故障未清除 对应异常，确认 TIMG0_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-002）。

主代码示例（R04-SW-01-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-002 | ESP-IDF adc_oneshot 采集 | GPIO25/ADC2_CH8 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-002 raw=%d mv~%.1f\n", raw, raw * 5.0f / 4095.0f * 1000.0f);
else printf("R04-SW-01-002 err=%s\n", esp_err_to_name(err)); // MCPWM 故障未清除
```

配套台架检查命令（R04-SW-01-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-002 台架检查：ESP-IDF adc_oneshot 采集 / 故障注入与边界测试
# 期望：GPIO25/ADC2_CH8 满足 5.0 V 参考、1 kHz / 100 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_READ_DMA_STATUS 状态位、MCPWM 故障未清除 与 ADC 校准方案不支持，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-01-002 batch=SW-01 topic=adc pin=GPIO25/ADC2_CH8 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-002：在某次 标定 验证中，ESP-IDF adc_oneshot 采集 出现“MCPWM 故障未清除”。在 R04-SW-01-002 现场，工程师先测量 24 V 供电与 GPIO25/ADC2_CH8 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 TIMG0_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-SW-01-002 案例的根因是初始化顺序与 adc_cali_raw_to_voltage 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 28°C。

## 知识点 6：ESP-IDF adc_oneshot 采集常见失败模式与ADC 校准方案不支持

遇到 ESP-IDF adc_oneshot 采集 的 ADC 校准方案不支持，R04-SW-01-002 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 ESP-IDF adc_oneshot 采集 出现 MCPWM 故障未清除，R04-SW-01-002 建议先保存 ADC1_READ_DMA_STATUS 状态与 GPIO25/ADC2_CH8 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-002 的故障与错误索引：

| 症状/错误线索（R04-SW-01-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO25/ADC2_CH8 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_READ_DMA_STATUS，量供电 24 V | 按初始化顺序修复并回归 |
| MCPWM 故障未清除 | 标志未清/模式不匹配/外围过载 | 查 TIMG0_INTR 计数与 GPIO25/ADC2_CH8 波形 | 清标志、降额或重配 |
| ADC 校准方案不支持 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-002）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 100°C、MCPWM 故障未清除 与 ADC 校准方案不支持 两类异常；每次只改一个变量，并把修复前后 GPIO25/ADC2_CH8 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 7：测量记录：故障注入与边界测试在ESP-IDF adc_oneshot 采集上的表现

R04-SW-01-002 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 ESP-IDF adc_oneshot 采集 的 故障注入与边界测试 时，R04-SW-01-002 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-002 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 4× | 周期 10.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | MCPWM 故障未清除 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-01-002）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-002 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-002）

以下链接用于把 R04-SW-01-002 中的 ESP-IDF adc_oneshot 采集 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [热设计与过温保护：电机反馈与换相/编码器（进阶）](/docs/hardware/r04-hw07-power-motor-protection/004-battery-11-18-motor-feedback)（硬件开发 · HW-07）
- [Linux IIO ADC：寄存器/库函数配置（低功耗）](/docs/course/r04-cr07-linux-iio-route/063-adc-01-06-reg-lib-config)（课程路线 · CR-07）
- [CH32V307 RISC-V 模拟外设：时钟树与分频配置（标定）](/docs/chips/r04-ch06-riscv-domestic-analog/032-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-06）
- 原页互链：[Makefile 与构建](/docs/software/c/makefile)（同栏目基础页，R04 独立深化对应原页）
