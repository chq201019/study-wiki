---
category: course
description: 实战路线·摄像头不识别/花屏的功放与底噪/爆音测量实验：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-059）。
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
- topic/camera
- camera
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/dvp
- dvp
- topic/lens
- lens
- platform/bench
- new
title: 实战路线·摄像头不识别/花屏：功放与底噪/爆音测量实验（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实战路线·摄像头不识别/花屏：功放与底噪/爆音测量实验（对照）

> 结论（R08-CR-09-059）：实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验 先把 tb_lightbox 复位值与 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 对齐，不一致先修硬件/配置再改软件。

R08-CR-09-059 索引：course-amp-noise-lab；功放与底噪/爆音测量实验；对照；实战路线·摄像头不识别/花屏；tb_lightbox；tb_scope_bw；measure_latency；decode_dvp；CH2/VSYNC；ext_trig；trigger_missed；99df54c6ae42；校验 4f903d057cd6598b9947431c；指纹 39b996b91ce259b2d2cc17d0。 0x4f903d057cd6598b9947431c 0x39b996b91ce259b2d2cc17d0 0x99df54c6ae42 0x4f903d057cd699df54。

## 知识点 1：R08-CR-09-059：实战路线·摄像头不识别/花屏与功放与底噪/爆音测量实验的边界

对 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验，R08-CR-09-059，先验 1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，满足 ±2% 容差。R08-CR-09-059 处理 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验 时，核对 measure_latency 返回，关注 190 mA。

- 记录号：R08-CR-09-059；对象：实战路线·摄像头不识别/花屏（CR-09 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；案例 7。
- 目标模式：对照；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/VSYNC 波形、tb_lightbox 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-CR-09-059）。

- R08-CR-09-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·摄像头不识别/花屏（CR-09）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；案例 7 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | tb_lightbox 与 tb_scope_bw；接口调用 measure_latency / decode_dvp |
| F4 引脚/通道 | CH2/VSYNC；中断/事件 ext_trig |
| F5 异常与边界 | trigger_missed；probe_ground_loop |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-059 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：功放与底噪/爆音测量实验最终检查：实战路线·摄像头不识别/花屏（R08-CR-09-059）

对 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验，R08-CR-09-059，归档 CSV 与寄存器转储，归档 tb_lightbox 转储。R08-CR-09-059 确认跨栏目链接、来源与 2026-12-17 版本一致。

- R08-CR-09-059 交付前逐项勾选：
- [ ] 确认 实战路线·摄像头不识别/花屏 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-059 已归档。
- [ ] 核对 R08-CR-09-059 的 CH2/VSYNC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tb_lightbox 与 tb_scope_bw，确认 measure_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-059 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、probe_ground_loop 注入。
- [ ] 保存 R08-CR-09-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-059 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-059）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·摄像头不识别/花屏 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实战路线·摄像头不识别/花屏接线、配置与代码（R08-CR-09-059）

对 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验，R08-CR-09-059，检查 3.3 V 与极性，保留 measure_latency/decode_dvp 调用。R08-CR-09-059 针对 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验，先调用 measure_latency 初始化，一次只改一变量。

- 可复现步骤（R08-CR-09-059）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-059 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/VSYNC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_lightbox、tb_scope_bw，调用 measure_latency 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 CH2/VSYNC 波形或日志与 decode_dvp 输出，按 R08-CR-09-059 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 trigger_missed 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-059）。

- 主代码示例（R08-CR-09-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-059 | 实战路线·摄像头不识别/花屏 | 功放与底噪/爆音测量实验 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_lightbox reg2=tb_scope_bw pin=CH2/VSYNC irq=ext_trig
set -uo pipefail
# 触发/采集：measure_latency / decode_dvp；错误：trigger_missed / probe_ground_loop
echo "case=R08-CR-09-059 bench value=5760 pin=CH2/VSYNC timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-059", "metric", "1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm")
print("errors", "trigger_missed", "probe_ground_loop")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-059 台架/跟踪检查：实战路线·摄像头不识别/花屏 / 功放与底噪/爆音测量实验
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；tb_lightbox 读回与写入一致，CH2/VSYNC 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 probe_ground_loop，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CR-09-059 batch=CR-09 topic=camera pin=CH2/VSYNC irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 排障 R08-CR-09-059：实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验 出现 trigger_missed，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；保存 tb_scope_bw 状态与 CH2/VSYNC 波形后排除外围，确认 measure_latency 返回值被忽略，补错误检查后通过。

## 知识点 4：实战路线·摄像头不识别/花屏的对照台架与判据（R08-CR-09-059）

检查 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验：R08-CR-09-059，用第二台仪表复测，复测 190 mA。实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验 在 R08-CR-09-059 里，连续记录 100 次，绑定 decode_dvp 输出。

- R08-CR-09-059 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-09-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 抓 CH2/VSYNC 与 ext_trig |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | trigger_missed | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-09-059 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/VSYNC 与 tb_scope_bw。

## 知识点 5：从ext_trig查实战路线·摄像头不识别/花屏的功放与底噪/爆音测量实验异常（R08-CR-09-059）

遇到 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验 时，R08-CR-09-059，记录恢复时间，恢复约 1 s。围绕 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验，R08-CR-09-059，核对 measure_latency 返回码，恢复约 1 s。

- R08-CR-09-059 的故障与错误索引：

| 症状/错误线索（R08-CR-09-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | CH2/VSYNC 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 tb_lightbox，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| trigger_missed | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 ext_trig 与 measure_latency 返回值、抓 CH2/VSYNC 波形 | 修正地址/上拉/设备树 |
| probe_ground_loop | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-09-059 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 trigger_missed / probe_ground_loop，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-059）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 probe_ground_loop；修复前后写回复盘表。

## 知识点 6：实战路线·摄像头不识别/花屏的对照版本差异与兼容（R08-CR-09-059）

对 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验，R08-CR-09-059，核对 tb_lightbox 位域差异，按 1600×1200@15 fps/DVP/62.21 MHz 回归。R08-CR-09-059 针对 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，对照 decode_dvp 能力。

- R08-CR-09-059 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_latency + CH2/VSYNC | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_lightbox、ext_trig 与 decode_dvp 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-059 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 measure_latency 与 trigger_missed。

- 兼容提醒（R08-CR-09-059）：核对 CH2/VSYNC 复用、tb_lightbox/tb_scope_bw 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 7：功放与底噪/爆音测量实验背后的tb_lightbox与1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED（R08-CR-09-059）

检查 实战路线·摄像头不识别/花屏 的 功放与底噪/爆音测量实验：R08-CR-09-059，核对 ESP32-CAM 常用 约束，保留 2% 余量。R08-CR-09-059 要求 measure_latency 与 decode_dvp 协作，否则 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 会偏离预期。

- 平台事实（R08-CR-09-059）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 补充事实（R08-CR-09-059）：MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。
- 对象与接口（R08-CR-09-059）：实战路线·摄像头不识别/花屏 须同时核对 CH2/VSYNC、tb_lightbox 与 tb_scope_bw 的读回条件。
- 公式展开（R08-CR-09-059）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CR-09-059 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-09-059 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-059） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | tb_scope_bw、tb_la_sample_rate、tb_test_chart、tb_lightbox |
| 接口调用 | capture_mipi_lane、decode_dvp、measure_fps、measure_latency |
| 引脚/通道 | CH1/PCLK、CH2/VSYNC、CH3/HREF、CH4/D0 |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | MIPI CSI-2 测量用高速示波器抓 D-PHY 差分眼图/时序，逻辑分析仪用于 DVP 的 PCLK/VSYNC/HREF/D0–D7；帧率用帧计数 GPIO 或高速相机测。；摄像头图像质量用标准灯箱与 24 色卡/分辨率卡测量，记录照度（lux）、色温、镜头焦距与增益/曝光设置，避免只报分辨率。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 实战路线·摄像头不识别/花屏 数据手册为准 |

- R08-CR-09-059 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-059） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R08-CR-09-059）

> 以下链接把 R08-CR-09-059 中的 实战路线·摄像头不识别/花屏 与 功放与底噪/爆音测量实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：故障根因与复位恢复（清单）](/docs/hardware/r08-hw04-camera-hardware/105-camera-07-18-hw-fault-rootcause)（硬件开发 · HW-04）
- [Linux V4L2 → GStreamer WebRTC 推流：上位机/Qt/Web 预览与日志（移植）](/docs/software/r08-sw08-rtos-network-multimedia/021-camera-08-16-sw-host-gui-preview)（软件编程 · SW-08）
- [STM32H7B3I-DK LVDS 屏：GPU/DMA2D/2D 图形加速（移植）](/docs/chips/r08-ch01-stm32-media/073-display-06-04-chip-gpu-dma2d)（芯片专栏 · CH-01）
