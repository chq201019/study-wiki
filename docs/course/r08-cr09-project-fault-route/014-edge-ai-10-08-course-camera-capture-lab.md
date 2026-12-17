---
category: course
description: 实战路线·推理慢/过热降频的DVP/MIPI 摄像头采集实验：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-014）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/linux
- linux
- platform/bench
- new
title: 实战路线·推理慢/过热降频：DVP/MIPI 摄像头采集实验（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·推理慢/过热降频：DVP/MIPI 摄像头采集实验（高速）

> 工程提醒：R08-CR-09-014 要求同时留存固件/SDK 版本、RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-CR-09-014 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；高速；实战路线·推理慢/过热降频；tb_scope_bw；tb_thermal_cam；export_csv；measure_inference_latency；CH4/DDR；CH1_rising；sample_rate_overflow；54042f6dde07；校验 17b8eb9eddefb149c54ba825；指纹 8983db62b91fabc5c74bc06e。 0x17b8eb9eddefb149c54ba825 0x8983db62b91fabc5c74bc06e 0x54042f6dde07 0x17b8eb9eddef54042f。

## 知识点 1：DVP/MIPI 摄像头采集实验落点：实战路线·推理慢/过热降频判定口径（R08-CR-09-014）

实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验 在 R08-CR-09-014 中量化成 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W，并绑定 RK3588 NPU/INT8/12.3 ms/5.74 W。R08-CR-09-014 面向 实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验，记录 CH1_rising 计数，查 sample_rate_overflow/trigger_missed。

- 记录号：R08-CR-09-014；对象：实战路线·推理慢/过热降频（CR-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 5.852 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.41 M 参数/7.54 MB，内存 4096 MB，带宽 25.924 GB/s，推理 12.3 ms，功耗 5.74 W；RKNN Toolkit2，三核异构；案例 10。
- 目标模式：高速；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH4/DDR 波形、tb_scope_bw 读回与 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W 同时成立（R08-CR-09-014）。

- R08-CR-09-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·推理慢/过热降频（CR-09）：RK3588 NPU 5.852 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.41 M 参数/7.54 MB，内存 4096 MB，带宽 25.924 GB/s，推理 12.3 ms，功耗 5.74 W；RKNN Toolkit2，三核异构；案例 10 |
| F2 关键条件 | RK3588 NPU，5.852 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.41 M 参数/7.54 MB，内存 4096 MB，带宽 25.924 GB/s，单帧推理 12.3 ms，功耗 5.74 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_thermal_cam；接口调用 export_csv / measure_inference_latency |
| F4 引脚/通道 | CH4/DDR；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/12.3=81.30 fps；能效=5.852/5.74=1.020 TOPS/W；模型/内存=7.54/4096=0.18%；权重流=7.54 MB/12.3 ms=613.0 MB/s（0.613 GB/s），占带宽 2.36%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-014 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：实战路线·推理慢/过热降频的DVP/MIPI 摄像头采集实验（R08-CR-09-014）

实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验 在 R08-CR-09-014 里，按 RK3588 NPU/INT8/12.3 ms/5.74 W 写 tb_scope_bw，失败进 sample_rate_overflow 分支。实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验 在 R08-CR-09-014 里，写 tb_thermal_cam 后立即校验，校验 1692 mA。

- 可复现步骤（R08-CR-09-014）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-014 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH4/DDR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_thermal_cam，调用 export_csv 并立即读回。
4. 以 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 条件触发数据流/采集/推理测试，保存 CH4/DDR 波形或日志与 measure_inference_latency 输出，按 R08-CR-09-014 记录 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-014）。

- 主代码示例（R08-CR-09-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-014 | 实战路线·推理慢/过热降频 | DVP/MIPI 摄像头采集实验 | RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_thermal_cam pin=CH4/DDR irq=CH1_rising
set -uo pipefail
# 触发/采集：export_csv / measure_inference_latency；错误：sample_rate_overflow / trigger_missed
echo "case=R08-CR-09-014 bench value=123 pin=CH4/DDR timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-014", "metric", "5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-014 台架/跟踪检查：实战路线·推理慢/过热降频 / DVP/MIPI 摄像头采集实验
# 期望：RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W；tb_scope_bw 读回与写入一致，CH4/DDR 波形/电平正常
# 若失败：先查 tb_thermal_cam 状态位、sample_rate_overflow 与 trigger_missed，再记录 RK3588 NPU，5.852 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.41 M 参数/7.54 MB，内存 4096 MB，带宽 25.924 GB/s，单帧推理 12.3 ms，功耗 5.74 W
echo "case=R08-CR-09-014 batch=CR-09 topic=edge-ai pin=CH4/DDR irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 现场 R08-CR-09-014：实战路线·推理慢/过热降频 的 高速 版本首次运行报 sample_rate_overflow；检查发现 CH4/DDR 复用与默认配置冲突、tb_scope_bw 写入顺序错误，按 measure_inference_latency→export_csv 修正并复测。

## 知识点 3：实战路线·推理慢/过热降频故障树与DVP/MIPI 摄像头采集实验错误码（R08-CR-09-014）

R08-CR-09-014 对比空载与满载下的 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W，定位 tb_thermal_cam 差异。检查 实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验：R08-CR-09-014，先查 sample_rate_overflow 与 trigger_missed，查 export_csv 返回码。

- R08-CR-09-014 的故障与错误索引：

| 症状/错误线索（R08-CR-09-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH4/DDR 存储/时钟异常 | 读回 tb_scope_bw，核对 export_csv 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| sample_rate_overflow | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH1_rising 与内存统计、抓 CH4/DDR 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-09-014 的边界测试覆盖 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-014）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 4：DVP/MIPI 摄像头采集实验背后的tb_scope_bw与RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W（R08-CR-09-014）

对 实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验，R08-CR-09-014，计算 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W 余量，与 AI 推理性能用 GPIO 标记推理 一致。按 R08-CR-09-014 的复核，实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验，计算 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W 余量，关注 trigger_missed 边界。

- 平台事实（R08-CR-09-014）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-CR-09-014）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-CR-09-014）：实战路线·推理慢/过热降频 须同时核对 CH4/DDR、tb_scope_bw 与 tb_thermal_cam 的读回条件。
- 公式展开（R08-CR-09-014）：吞吐上限=1000/12.3=81.30 fps；能效=5.852/5.74=1.020 TOPS/W；模型/内存=7.54/4096=0.18%；权重流=7.54 MB/12.3 ms=613.0 MB/s（0.613 GB/s），占带宽 2.36%；输入像素=640×640=409600。

- R08-CR-09-014 的公式口径按 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-014 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-014） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 5.852 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.54 MB / 内存 4096 MB，带宽 25.924 GB/s，权重流 613.0 MB/s；延迟与功耗 单帧 12.3 ms（81.30 fps），5.74 W，能效 1.020 TOPS/W；参数规模 7.41 M 参数，7.54 MB（INT8），模型/内存比 0.18% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1692 mA；具体资源以 实战路线·推理慢/过热降频 数据手册为准 |

- R08-CR-09-014 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-014） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 5.852 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.54 MB / 内存 4096 MB，带宽 25.924 GB/s，权重流 613.0 MB/s |
| 延迟与功耗 | 单帧 12.3 ms（81.30 fps），5.74 W，能效 1.020 TOPS/W |
| 参数规模 | 7.41 M 参数，7.54 MB（INT8），模型/内存比 0.18% |
| 环境/验收 | 供电 5 V ±5%、峰值 1692 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 5：实战路线·推理慢/过热降频验收清单与归档（R08-CR-09-014）

R08-CR-09-014 针对 实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验，保存 sample_rate_overflow 失败现场，核对 measure_inference_latency 输出。就 实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-09-014，写明 tb_scope_bw 敏感位，附 sample_rate_overflow 失败现场。

- R08-CR-09-014 交付前逐项勾选：
- [ ] 确认 实战路线·推理慢/过热降频 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-014 已归档。
- [ ] 核对 R08-CR-09-014 的 CH4/DDR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_thermal_cam，确认 export_csv 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-014 的 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 与 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-CR-09-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-014 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-014）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·推理慢/过热降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：DVP/MIPI 摄像头采集实验选型：实战路线·推理慢/过热降频的替代与边界（R08-CR-09-014）

R08-CR-09-014 面向 实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验，对照帧缓冲/采样率/模型，复测 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W。R08-CR-09-014 保留最小回退路径，便于处理 sample_rate_overflow 与 trigger_missed。

- R08-CR-09-014 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + export_csv + CH4/DDR | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_inference_latency 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-014 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 回归 export_csv 与 sample_rate_overflow。

- 兼容提醒（R08-CR-09-014）：核对 CH4/DDR 复用、tb_scope_bw/tb_thermal_cam 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的实战路线·推理慢/过热降频（R08-CR-09-014）

在 R08-CR-09-014 中先校准时基与触发电平，再测 5.852 TOPS、12.3 ms、81.30 fps、7.54 MB、5.74 W、1.020 TOPS/W。R08-CR-09-014 针对 实战路线·推理慢/过热降频 的 DVP/MIPI 摄像头采集实验，对 5.0 V 做 ±1% 拉偏，口径标 calculated。

- R08-CR-09-014 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-09-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.41 M 参数，7.54 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.924 GB/s | 模型占比 0.18%，权重流 613.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.3 ms | 吞吐上限 81.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 5.852 TOPS，5.74 W | 能效 1.020 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | sample_rate_overflow | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-09-014 的数值口径为 calculated，在 RK3588 NPU 5.852 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.54 MB 模型、内存 4096 MB、12.3 ms、5.74 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH4/DDR 与 tb_thermal_cam。

## 交叉链接（R08-CR-09-014）

> 以下链接把 R08-CR-09-014 中的 实战路线·推理慢/过热降频 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 I2S 功放接口：图像/音频/帧率/延迟质量测量（移植）](/docs/hardware/r08-hw01-media-board-intro/005-audio-05-16-hw-quality-measurement)（硬件开发 · HW-01）
- [深化：文件锁：错误处理与日志（对照）：安全/鲁棒性与异常恢复（首例）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-045)（软件编程 · SW-04）
- [STM32U575 + PDM 数字麦克风：DMA 通道与双核任务分配（压测）](/docs/chips/r08-ch01-stm32-media/076-audio-11-09-chip-dma-dualcore)（芯片专栏 · CH-01）
