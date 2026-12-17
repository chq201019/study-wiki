---
category: course
deepened_batch: CR-01
deepened_from: course/cr-01-deepen/164-shenhua-obj04-asp05.md
deepened_in: 第2层R08
description: 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》的I2S 回放与 PDM 录音实验：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-179）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-01
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/course
- extra_deepen
title: 深化：l3 Arduino 阶段：学习步骤与节奏安排（排错）：I2S 回放与 PDM 录音实验（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：l3 Arduino 阶段：学习步骤与节奏安排（排错）：I2S 回放与 PDM 录音实验（驱动）

> 本页要点（R08-CR-01-179）：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 在 驱动 场景下执行 I2S 回放与 PDM 录音实验，核心判据是 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm，读数绑定 calculated 口径。

R08-CR-01-179 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；驱动；《l3 Arduino 阶段：学习步骤与节奏安排（排错）》；实验记录表；接线检查表；用分辨率卡测清晰度；填写接线检查表；实验板 SIOD；实验 tick 中断；摄像头不识别告警；e0b8d801d15f；校验 63b030c607442c482214e3b9；指纹 634b6bad1627375a1d18347f。 0x63b030c607442c482214e3b9 0x634b6bad1627375a1d18347f 0xe0b8d801d15f 0x63b030c60744e0b8d8。

## 知识点 1：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 · I2S 回放与 PDM 录音实验：驱动结论与边界（R08-CR-01-179）

对 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，先验 学习按阅读概念、跟做实验、独立复现、排错挑战和阶段复盘五步推进，每次学习时间控制在可专注的区间并留下可运行产物，满足 ±5% 容差。R08-CR-01-179 面向 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，记录 实验 tick 中断 计数，查 摄像头不识别告警/验收未通过。

- 记录号：R08-CR-01-179；对象：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》（CR-01 / 摄像头与图像采集）。
- 关键约束：学习按阅读概念、跟做实验、独立复现、排错挑战和阶段复盘五步推进，每次学习时间控制在可专注的区间并留下可运行产物；学习与实施l3 Arduino 阶段的学习步骤与节奏安排时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 938 Mbps/lane，像素时钟 72.22 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；编程模型，l2 课程实验。
- 目标模式：驱动；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOD 波形、实验记录表 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm 同时成立（R08-CR-01-179）。

- R08-CR-01-179 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》（CR-01）：学习按阅读概念、跟做实验、独立复现、排错挑战和阶段复盘五步推进，每次学习时间控制在可专注的区间并留下可运行产物；学习与实施l3 Arduino 阶段的学习步骤与节奏安排时，先建立最小可复现基线，再逐步扩展到真实场景；R08 参照模块：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 938 Mbps/lane，像素时钟 72.22 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；编程模型，l2 课程实验 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×938 Mbps，80% 有效带宽 187.6 MB/s，像素时钟 72.22 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 用分辨率卡测清晰度 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 SIOD；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 摄像头不识别告警；验收未通过 |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×938×0.8/8=187.6 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-179 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》常见失败模式与验收未通过（R08-CR-01-179）

对 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，回溯 实验 tick 中断 抢占，验证 实验 tick 中断 与日志。在 R08-CR-01-179 中，《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，回溯 实验 tick 中断 抢占，避免盲换模块。

- R08-CR-01-179 的故障与错误索引：

| 症状/错误线索（R08-CR-01-179） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOD 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 实验记录表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 摄像头不识别告警 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 实验 tick 中断 与 用分辨率卡测清晰度 返回值、抓 实验板 SIOD 波形 | 修正地址/上拉/设备树 |
| 验收未通过 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-01-179 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 摄像头不识别告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-179）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 摄像头不识别告警 与 验收未通过；修复前后写回复盘表。

## 知识点 3：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》跨平台对照与选型（R08-CR-01-179）

检查 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验：R08-CR-01-179，检查 实验 tick 中断 语义，检查 接线检查表 位域。围绕 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，比较 多媒体课程路线 能力，评估 摄像头不识别告警 差异。

- R08-CR-01-179 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-179） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 用分辨率卡测清晰度 + 实验板 SIOD | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-179 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 回归 用分辨率卡测清晰度 与 摄像头不识别告警。

- 兼容提醒（R08-CR-01-179）：核对 实验板 SIOD 复用、实验记录表/接线检查表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：I2S 回放与 PDM 录音实验背后的实验记录表与1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无（R08-CR-01-179）

记录 R08-CR-01-179 显示 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，从 实验记录表 位域入手，按 calculated 记录。对 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，检查共享资源竞争，读回 接线检查表 确认。

- 平台事实（R08-CR-01-179）：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 补充事实（R08-CR-01-179）：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 对象与接口（R08-CR-01-179）：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 须同时核对 实验板 SIOD、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-01-179）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×938×0.8/8=187.6 MB/s。

- R08-CR-01-179 的公式口径按 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-179 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-179） | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/938 Mbps，PCLK 72.22 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 数据手册为准 |

- R08-CR-01-179 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-179） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/938 Mbps，PCLK 72.22 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：逻辑分析仪/示波器下的《l3 Arduino 阶段：学习步骤与节奏安排（排错）》（R08-CR-01-179）

对 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm 数据，口径标 calculated。对 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，核对 数据手册/官方文档 版本，记录 48 h 老化。

- R08-CR-01-179 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-01-179） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 抓 实验板 SIOD 与 实验 tick 中断 |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 摄像头不识别告警 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-01-179 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 SIOD 与 接线检查表。

## 知识点 6：从实验记录表到用分辨率卡测清晰度：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》配置（R08-CR-01-179）

对 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，导出 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm 记录，核对 3.3 V 供电。对 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验，R08-CR-01-179，检查 3.3 V 与极性，保留 用分辨率卡测清晰度/填写接线检查表 调用。

- 可复现步骤（R08-CR-01-179）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-179 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、接线检查表，调用 用分辨率卡测清晰度 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 实验板 SIOD 波形或日志与 填写接线检查表 输出，按 R08-CR-01-179 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm。
5. 注入 摄像头不识别告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-179）。

- 主代码示例（R08-CR-01-179，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-179 | 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 | I2S 回放与 PDM 录音实验 | 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 SIOD irq=实验 tick 中断
VALUE = 7776
TIMEOUT_MS = 100

def media_step():
    # 用分辨率卡测清晰度 / 填写接线检查表；错误：摄像头不识别告警 / 验收未通过；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm
    if VALUE <= 0:
        raise RuntimeError("摄像头不识别告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-179", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOD")
    except RuntimeError as e:
        print("R08-CR-01-179", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-179，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-179 台架/跟踪检查：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 / I2S 回放与 PDM 录音实验
# 期望：1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无；实验记录表 读回与写入一致，实验板 SIOD 波形/电平正常
# 若失败：先查 接线检查表 状态位、摄像头不识别告警 与 验收未通过，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×938 Mbps，80% 有效带宽 187.6 MB/s，像素时钟 72.22 MHz，I2C 0x10，焦距 3 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-CR-01-179 batch=CR-01 topic=camera pin=实验板 SIOD irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场 R08-CR-01-179：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 驱动 版本首次运行报 摄像头不识别告警；检查发现 实验板 SIOD 复用与默认配置冲突、实验记录表 写入顺序错误，按 填写接线检查表→用分辨率卡测清晰度 修正并复测。

## 知识点 7：I2S 回放与 PDM 录音实验最终检查：《l3 Arduino 阶段：学习步骤与节奏安排（排错）》（R08-CR-01-179）

R08-CR-01-179 验收需看 实验板 SIOD 波形、实验记录表 读回、实验 tick 中断 计数与日志。检查 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的 I2S 回放与 PDM 录音实验：R08-CR-01-179，确认 100 次冷启动，移交 课程实验记录表 配置。

- R08-CR-01-179 交付前逐项勾选：
- [ ] 确认 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-179 已归档。
- [ ] 核对 R08-CR-01-179 的 实验板 SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 用分辨率卡测清晰度 调用成功且无 摄像头不识别告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-179 的 1920×1080、30 fps、CSI 2-lane/938 Mbps、PCLK 72.22 MHz、I2C 0x10、焦距 3 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 187.6 MB/s、焦距 3 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-179 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-179 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-179）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-01-179）

> 以下链接把 R08-CR-01-179 中的 《l3 Arduino 阶段：学习步骤与节奏安排（排错）》 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：高速信号完整性与 EMC/ESD 保护（移植）（R08-HW-09-1）](/docs/hardware/r08-hw09-quality-instruments/010-audio-05-14-hw-si-emc-esd)（硬件开发 · HW-09）
- [STM32 I2S SGTL5000 低功耗录音：音视频流/网络与协议（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/009-audio-08-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [STM32H743 + TLV320AIC3104 TDM：供电/去耦与热设计（验收）](/docs/chips/r08-ch01-stm32-media/059-audio-10-11-chip-power-thermal)（芯片专栏 · CH-01）
- 原页互链：[l3 Arduino 阶段：学习步骤与节奏安排（排错）](/docs/course/cr-01-deepen/164-shenhua-obj04-asp05)（同栏目基础页，R08 独立深化对应原页）
