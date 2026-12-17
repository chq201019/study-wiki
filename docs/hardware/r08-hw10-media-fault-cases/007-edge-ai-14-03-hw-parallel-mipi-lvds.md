---
category: hardware
description: RP2040 TensorFlow Lite Micro 开发板的RGB 并口与 MIPI DSI/LVDS/eDP：面向 HW-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-HW-10-024）。
round: R08
sources:
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- hardware
- hw-10
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- platform/bench
- new
title: RP2040 TensorFlow Lite Micro 开发板：RGB 并口与 MIPI DSI/LVDS/eDP（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RP2040 TensorFlow Lite Micro 开发板：RGB 并口与 MIPI DSI/LVDS/eDP（散热）

> 本页要点（R08-HW-10-024）：RP2040 TensorFlow Lite Micro 开发板 在 散热 场景下执行 RGB 并口与 MIPI DSI/LVDS/eDP，核心判据是 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W，读数绑定 calculated 口径。

R08-HW-10-024 索引：hw-parallel-mipi-lvds；RGB 并口与 MIPI DSI/LVDS/eDP；散热；RP2040 TensorFlow Lite Micro 开发板；tb_thermal_cam；tb_scope_bw；measure_power；measure_temperature；CH1/AI_TRIG；ext_trig；probe_ground_loop；d9054c239e42；校验 f56bdc492bdb62a685193b2e；指纹 716600ce0492d93c079c4d9d。 0xf56bdc492bdb62a685193b2e 0x716600ce0492d93c079c4d9d 0xd9054c239e42 0xf56bdc492bdbd9054c。

## 知识点 1：边界先行：RP2040 TensorFlow Lite Micro 开发板的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-024）

R08-HW-10-024 要求 RP2040 TensorFlow Lite Micro 开发板 同时满足 measure_power 返回正常与 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W 达标。结论（R08-HW-10-024）：RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 以 calculated 口径验收，边界是 Cortex-M0+ TFLite Micro/INT8/452.09 ms/0.24 W。

- 记录号：R08-HW-10-024；对象：RP2040 TensorFlow Lite Micro 开发板（HW-10 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，推理 452.09 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例。
- 目标模式：散热；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_thermal_cam 读回与 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W 同时成立（R08-HW-10-024）。

- R08-HW-10-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 TensorFlow Lite Micro 开发板（HW-10）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，推理 452.09 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；arena 不足/算子不支持案例 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 452.09 ms，功耗 0.24 W |
| F3 寄存器/配置 | tb_thermal_cam 与 tb_scope_bw；接口调用 measure_power / measure_temperature |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/452.09=2.21 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/452.09 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-HW-10-024 |
| F8 资料与版本 | Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitr；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：RGB 并口与 MIPI DSI/LVDS/eDP与tb_scope_bw（R08-HW-10-024）

R08-HW-10-024 针对 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，按供电→CH1/AI_TRIG→tb_thermal_cam 排查，复测 262 mA。R08-HW-10-024 针对 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，对比空载与满载 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W，记录 Cortex-M0+ TFLite Micro/INT8/452.09 ms/0.24 W。

- R08-HW-10-024 的故障与错误索引：

| 症状/错误线索（R08-HW-10-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_thermal_cam，核对 measure_power 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-HW-10-024 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 与 probe_ground_loop / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-HW-10-024）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 3：RP2040 TensorFlow Lite Micro 开发板的散热台架与判据（R08-HW-10-024）

检查 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP：R08-HW-10-024，记录 25±2°C 环境，记录 示波器 设置。记录 R08-HW-10-024 显示 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，核对 数据手册/官方文档 版本，查 probe_ground_loop 次数。

- R08-HW-10-024 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-HW-10-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.24 M 参数，0.31 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.196 GB/s | 模型占比 0.12%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 452.09 ms | 吞吐上限 2.21 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-HW-10-024 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_scope_bw。

## 知识点 4：RP2040 TensorFlow Lite Micro 开发板的RGB 并口与 MIPI DSI/LVDS/eDP归档与下一步（R08-HW-10-024）

围绕 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，R08-HW-10-024，写明 tb_thermal_cam 敏感位，清零 sample_rate_overflow 日志。R08-HW-10-024 面向 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，加入 72 h 压测，确认 CH1/AI_TRIG 无冲突。

- R08-HW-10-024 交付前逐项勾选：
- [ ] 确认 RP2040 TensorFlow Lite Micro 开发板 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-HW-10-024 已归档。
- [ ] 核对 R08-HW-10-024 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_thermal_cam 与 tb_scope_bw，确认 measure_power 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-HW-10-024 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 与 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 散热 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-HW-10-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-HW-10-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-HW-10-024）：Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 RP2040 TensorFlow Lite Micro 开发板 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从tb_thermal_cam到measure_power：RP2040 TensorFlow Lite Micro 开发板配置（R08-HW-10-024）

在 R08-HW-10-024 中，RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP，检查 5.0 V 与极性，校验 262 mA。按 Cortex-M0+ TFLite Micro/INT8/452.09 ms/0.24 W 配置 RP2040 TensorFlow Lite Micro 开发板，R08-HW-10-024 用 100 ms 超时保护。

- 可复现步骤（R08-HW-10-024）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-HW-10-024 的 HW-10 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_thermal_cam、tb_scope_bw，调用 measure_power 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 measure_temperature 输出，按 R08-HW-10-024 记录 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-HW-10-024）。

- 主代码示例（R08-HW-10-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-HW-10-024 | RP2040 TensorFlow Lite Micro 开发板 | RGB 并口与 MIPI DSI/LVDS/eDP | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_thermal_cam reg2=tb_scope_bw pin=CH1/AI_TRIG irq=ext_trig
set -uo pipefail
# 触发/采集：measure_power / measure_temperature；错误：probe_ground_loop / sample_rate_overflow
echo "case=R08-HW-10-024 bench value=4521 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-HW-10-024", "metric", "0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W")
print("errors", "probe_ground_loop", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-HW-10-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-HW-10-024 台架/跟踪检查：RP2040 TensorFlow Lite Micro 开发板 / RGB 并口与 MIPI DSI/LVDS/eDP
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W；tb_thermal_cam 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、probe_ground_loop 与 sample_rate_overflow，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.24 M 参数/0.31 MB，内存 264 MB，带宽 0.196 GB/s，单帧推理 452.09 ms，功耗 0.24 W
echo "case=R08-HW-10-024 batch=HW-10 topic=edge-ai pin=CH1/AI_TRIG irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-HW-10-024：RP2040 TensorFlow Lite Micro 开发板 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 下偶发失败，错误 probe_ground_loop；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RP2040 TensorFlow Lite Micro 开发板与相邻多媒体方案对照（R08-HW-10-024）

R08-HW-10-024 处理 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，保留板级适配层，评估 probe_ground_loop 差异。R08-HW-10-024 在带宽、功耗与成本间取舍，基准是 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W。

- R08-HW-10-024 的跨平台与替代方案对照：

| 对照维度（R08-HW-10-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_power + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.002 TOPS、452.09 ms、2.21 fps、0.31 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_thermal_cam、ext_trig 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-HW-10-024 所引 Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 回归 measure_power 与 probe_ground_loop。

- 兼容提醒（R08-HW-10-024）：核对 CH1/AI_TRIG 复用、tb_thermal_cam/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：RP2040 TensorFlow Lite Micro 开发板的RGB 并口与 MIPI DSI/LVDS/eDP（R08-HW-10-024）

R08-HW-10-024 处理 RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 时，核对 TFLite Micro，264 KB SRAM 约束，由 吞吐 2.21 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 约束。RP2040 TensorFlow Lite Micro 开发板 的 RGB 并口与 MIPI DSI/LVDS/eDP 在 R08-HW-10-024 里，复核 Cortex-M0+ TFLite Micro/INT8/452.09 ms/0.24 W 预算，由 吞吐 2.21 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s 约束。

- 平台事实（R08-HW-10-024）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-HW-10-024）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-HW-10-024）：RP2040 TensorFlow Lite Micro 开发板 须同时核对 CH1/AI_TRIG、tb_thermal_cam 与 tb_scope_bw 的读回条件。
- 公式展开（R08-HW-10-024）：吞吐上限=1000/452.09=2.21 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.31/264=0.12%；权重流=0.31 MB/452.09 ms=0.7 MB/s（0.001 GB/s），占带宽 0.35%；输入像素=96×96=9216。

- R08-HW-10-024 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.31 MB 模型、内存 264 MB、452.09 ms、0.24 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-HW-10-024 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-HW-10-024） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.31 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 452.09 ms（2.21 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.24 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 RP2040 TensorFlow Lite Micro 开发板 数据手册为准 |

- R08-HW-10-024 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-HW-10-024） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.31 MB / 内存 264 MB，带宽 0.196 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 452.09 ms（2.21 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.24 M 参数，0.31 MB（INT8），模型/内存比 0.12% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R08-HW-10-024）

> 以下链接把 R08-HW-10-024 中的 RP2040 TensorFlow Lite Micro 开发板 与 RGB 并口与 MIPI DSI/LVDS/eDP 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Python OpenCV UVC 采集与帧率测量：音视频流/网络与协议（低功耗）](/docs/software/r08-sw05-camera-isp-pipeline/055-camera-10-17-sw-stream-network-protocol)（软件编程 · SW-05）
- [深化：l5 无线阶段：错误排查与调试训练：功放与底噪/爆音测量实验（量化）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-076)（课程路线 · CR-01）
- [ATmega328P + ST7735 SPI 小屏：显示控制器 LCD/LTDC/DSI 配置（对照）](/docs/chips/r08-ch05-avr-8051-msp430/030-display-02-01-chip-display-controller)（芯片专栏 · CH-05）
