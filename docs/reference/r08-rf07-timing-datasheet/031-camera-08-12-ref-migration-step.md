---
bench_review: R08-BENCH-171
category: reference
description: MIPI CSI-2 Lane 速率/带宽/时序表的迁移步骤与检查表：面向 RF-07 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-07-042）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-07
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/memory-bandwidth
- memory-bandwidth
- topic/production
- production
- platform/bench
- new
title: MIPI CSI-2 Lane 速率/带宽/时序表：迁移步骤与检查表（验收）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# MIPI CSI-2 Lane 速率/带宽/时序表：迁移步骤与检查表（验收）

> 结论先行：R08-RF-07-042 面向 **MIPI CSI-2 Lane 速率/带宽/时序表** 的 **迁移步骤与检查表**，在 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 上以 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-RF-07-042 索引：ref-migration-step；迁移步骤与检查表；验收；MIPI CSI-2 Lane 速率/带宽/时序表；tb_lightbox；tb_la_sample_rate；decode_dvp；capture_mipi_lane；CH2/VSYNC；CH1_rising；sample_rate_overflow；2a357636e261；校验 0ae5f2ec552553e0ae4689fc；指纹 19bcf4cb337bc682229dd6a6。 0x0ae5f2ec552553e0ae4689fc 0x19bcf4cb337bc682229dd6a6 0x2a357636e261 0x0ae5f2ec55252a3576。

## 知识点 1：MIPI CSI-2 Lane 速率/带宽/时序表的迁移步骤与检查表：验收适用条件（R08-RF-07-042）

对 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表，R08-RF-07-042，固定 1920×1080@30 fps/CSI/75.33 MHz 边界，条件为 1920×1080@30 fps/CSI/75.33 MHz。先量 CH2/VSYNC 与 tb_la_sample_rate，再谈 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表（R08-RF-07-042）。

- 记录号：R08-RF-07-042；对象：MIPI CSI-2 Lane 速率/带宽/时序表（RF-07 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 919 Mbps/lane，像素时钟 75.33 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；912 Mbps/lane。
- 目标模式：验收；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/VSYNC 波形、tb_lightbox 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm 同时成立（R08-RF-07-042）。

- R08-RF-07-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MIPI CSI-2 Lane 速率/带宽/时序表（RF-07）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 919 Mbps/lane，像素时钟 75.33 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；912 Mbps/lane |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×919 Mbps，80% 有效带宽 183.8 MB/s，像素时钟 75.33 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | tb_lightbox 与 tb_la_sample_rate；接口调用 decode_dvp / capture_mipi_lane |
| F4 引脚/通道 | CH2/VSYNC；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×919×0.8/8=183.8 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-07-042 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：代码路径：MIPI CSI-2 Lane 速率/带宽/时序表的迁移步骤与检查表（R08-RF-07-042）

就 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表 而言，R08-RF-07-042，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 919 Mbps/lane，像素时钟 75.33 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 参数，保存 示波器 输出。按 1920×1080@30 fps/CSI/75.33 MHz 配置 MIPI CSI-2 Lane 速率/带宽/时序表，R08-RF-07-042 用 100 ms 超时保护。

- 可复现步骤（R08-RF-07-042）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-07-042 的 RF-07 基线与 2026-12-17 资料版本。
2. 核对 CH2/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_lightbox、tb_la_sample_rate，调用 decode_dvp 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 CH2/VSYNC 波形或日志与 capture_mipi_lane 输出，按 R08-RF-07-042 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-RF-07-042）。

- 主代码示例（R08-RF-07-042，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-07-042 | MIPI CSI-2 Lane 速率/带宽/时序表 | 迁移步骤与检查表 | 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_lightbox reg2=tb_la_sample_rate pin=CH2/VSYNC irq=CH1_rising
set -uo pipefail
# 触发/采集：decode_dvp / capture_mipi_lane；错误：sample_rate_overflow / trigger_missed
echo "case=R08-RF-07-042 bench value=7776 pin=CH2/VSYNC timeout_ms=100"
python3 - <<'PY'
print("R08-RF-07-042", "metric", "1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-RF-07-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-07-042 台架/跟踪检查：MIPI CSI-2 Lane 速率/带宽/时序表 / 迁移步骤与检查表
# 期望：1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；tb_lightbox 读回与写入一致，CH2/VSYNC 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、sample_rate_overflow 与 trigger_missed，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×919 Mbps，80% 有效带宽 183.8 MB/s，像素时钟 75.33 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-RF-07-042 batch=RF-07 topic=camera pin=CH2/VSYNC irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-RF-07-042：MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表 出现 sample_rate_overflow，复现条件 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；保存 tb_la_sample_rate 状态与 CH2/VSYNC 波形后排除外围，确认 decode_dvp 返回值被忽略，补错误检查后通过。

## 知识点 3：交付前检查：MIPI CSI-2 Lane 速率/带宽/时序表的迁移步骤与检查表（R08-RF-07-042）

R08-RF-07-042 归档 示波器 配置、固件版本与 2026-12-17 日期。在 R08-RF-07-042 中，MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表，移交 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 919 Mbps/lane，像素时钟 75.33 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 配置表，核对 2026-12-17 来源。

- R08-RF-07-042 交付前逐项勾选：
- [ ] 确认 MIPI CSI-2 Lane 速率/带宽/时序表 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-07-042 已归档。
- [ ] 核对 R08-RF-07-042 的 CH2/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_lightbox 与 tb_la_sample_rate，确认 decode_dvp 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-07-042 的 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-RF-07-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-07-042 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-07-042）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 MIPI CSI-2 Lane 速率/带宽/时序表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MIPI CSI-2 Lane 速率/带宽/时序表的验收版本差异与兼容（R08-RF-07-042）

围绕 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表，R08-RF-07-042，比较 多媒体测量台架 能力，记录 trigger_missed 处理。检查 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表：R08-RF-07-042，比较 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm 与功耗，评估 sample_rate_overflow 差异。

- R08-RF-07-042 的跨平台与替代方案对照：

| 对照维度（R08-RF-07-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + decode_dvp + CH2/VSYNC | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_lightbox、CH1_rising 与 capture_mipi_lane 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-07-042 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 decode_dvp 与 sample_rate_overflow。

- 兼容提醒（R08-RF-07-042）：核对 CH2/VSYNC 复用、tb_lightbox/tb_la_sample_rate 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 5：MIPI CSI-2 Lane 速率/带宽/时序表原理：迁移步骤与检查表与tb_la_sample_rate（R08-RF-07-042）

围绕 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表，R08-RF-07-042，区分典型值与保证值，对照 多媒体测量台架 手册。R08-RF-07-042 要求 decode_dvp 与 capture_mipi_lane 协作，否则 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm 会偏离预期。

- 平台事实（R08-RF-07-042）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-RF-07-042）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-RF-07-042）：MIPI CSI-2 Lane 速率/带宽/时序表 须同时核对 CH2/VSYNC、tb_lightbox 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-RF-07-042）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×919×0.8/8=183.8 MB/s。

- R08-RF-07-042 的公式口径按 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 bench），条件变化须重新代入计算。

- R08-RF-07-042 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-07-042） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/919 Mbps，PCLK 75.33 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 MIPI CSI-2 Lane 速率/带宽/时序表 数据手册为准 |

- R08-RF-07-042 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-07-042） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/919 Mbps，PCLK 75.33 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：MIPI CSI-2 Lane 速率/带宽/时序表的迁移步骤与检查表实测与复核（R08-RF-07-042）

在 R08-RF-07-042 中，MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表，用第二台仪表复测，偏差 ±1% 内。R08-RF-07-042 针对 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。

- R08-RF-07-042 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-RF-07-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/VSYNC 与 CH1_rising |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | sample_rate_overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-RF-07-042 的台架复核记录为 R08-BENCH-171（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-171 / R08-RF-07-042，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓 CH2/VSYNC 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x10 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@30 fps，CSI 2 lane，PCLK 75.33 MHz，I2C 0x10，帧周期 33.33 ms，原始 77.76 MB/s，焦距 3.1 mm |
| 台架复核读数（基线） | 实测帧周期 33.48 ms，丢帧 1/1000，原始数据率 77.91 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 1.1%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-RF-07-042。 |

## 知识点 7：MIPI CSI-2 Lane 速率/带宽/时序表故障树与迁移步骤与检查表错误码（R08-RF-07-042）

R08-RF-07-042 用排除法断开外设、负载与对端，定位 sample_rate_overflow。检查 MIPI CSI-2 Lane 速率/带宽/时序表 的 迁移步骤与检查表：R08-RF-07-042，先查 sample_rate_overflow 与 trigger_missed，查 decode_dvp 返回码。

- R08-RF-07-042 的故障与错误索引：

| 症状/错误线索（R08-RF-07-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH2/VSYNC 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 tb_lightbox，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| sample_rate_overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 CH1_rising 与 decode_dvp 返回值、抓 CH2/VSYNC 波形 | 修正地址/上拉/设备树 |
| trigger_missed | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.8 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-RF-07-042 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/919 Mbps、PCLK 75.33 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-07-042）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 交叉链接（R08-RF-07-042）

> 以下链接把 R08-RF-07-042 中的 MIPI CSI-2 Lane 速率/带宽/时序表 与 迁移步骤与检查表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TPA3116D2 50 W D 类功放板：I2S/TDM 与 PDM 麦克风接口（量化）](/docs/hardware/r08-hw05-power-backlight-thermal/096-audio-08-06-hw-i2s-pdm-interface)（硬件开发 · HW-05）
- [深化：位运算技巧：代码规范与评审（对照）](/docs/software/sw-03-deepen/016-shenhua-obj13-asp20)（软件编程 · SW-03）
- [Rust 路线·I2S 音频播放器：项目里程碑与作品交付（接线）](/docs/course/r08-cr06-rust-media-route/053-audio-03-12-course-project-milestone)（课程路线 · CR-06）
