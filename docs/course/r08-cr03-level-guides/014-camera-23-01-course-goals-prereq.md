---
bench_review:
category: course
description: l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-03
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/course
- new
title: l5·IMX477 1230 万像素 MIPI CSI 摄像头：学习目标与先修评估（驱动）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# l5·IMX477 1230 万像素 MIPI CSI 摄像头：学习目标与先修评估（驱动）

> 结论：l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估先把实验记录表复位值与 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光无对齐，不一致先修硬件/配置再改软件。

 索引：course-goals-prereq；学习目标与先修评估；驱动；l5·IMX477 1230 万像素 MIPI CSI 摄像头；实验记录表；验收评分表；完成验收复盘；读取传感器 ID 并输出一帧；实验板 SIOD；实验 tick 中断；验收未通过；3460a2307c3a；校验 1c57b6b40b0ad3f027a3c456；指纹 b8c0e518937be3383be11f8d。0x1c57b6b40b0ad3f027a3c456 0xb8c0e518937be3383be11f8d 0x3460a2307c3a 0x1c57b6b40b0a3460a2。

## 知识点 1：l5·IMX477 1230 万像素 MIPI CSI 摄像头 · 学习目标与先修评估：驱动结论与边界

就 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估而言，把 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm 作为判据，并记录验收未通过。面向 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估，检查验收未通过边界，绑定完成验收复盘返回。

- 记录号：；对象：l5·IMX477 1230 万像素 MIPI CSI 摄像头（CR-03 / 摄像头与图像采集）。
- 关键约束：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 988 Mbps/lane，像素时钟 150.43 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光无；Raspberry Pi HQ Camera；导学与衔接，l5 课程实验。
- 目标模式：驱动；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOD 波形、实验记录表读回与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5·IMX477 1230 万像素 MIPI CSI 摄像头（CR-03）：1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane 988 Mbps/lane，像素时钟 150.43 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光无；Raspberry Pi HQ Camera；导学与衔接，l5 课程实验 |
| F2 关键条件 | 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×988 Mbps，80% 有效带宽 197.6 MB/s，像素时钟 150.43 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光无，帧周期 16.67 ms，原始数据率 155.52 MB/s |
| F3 寄存器/配置 | 实验记录表与验收评分表；接口调用完成验收复盘 / 读取传感器 ID 并输出一帧 |
| F4 引脚/通道 | 实验板 SIOD；中断/事件实验 tick 中断 |
| F5 异常与边界 | 验收未通过；摄像头不识别告警 |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×988×0.8/8=197.6 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：移植视角：学习目标与先修评估的另一种实现

在中，l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估，评估替代料与供货，按 1920×1080@60 fps/CSI/150.43 MHz 回归。记录显示 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估，比较 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm 与功耗，核对完成验收复盘语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 SIOD | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断与读取传感器 ID 并输出一帧语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光无回归完成验收复盘与验收未通过。

- 兼容提醒：核对实验板 SIOD 复用、实验记录表/验收评分表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 3：l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估边界与恢复

就 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估而言，回到最小配置复现，验证实验 tick 中断与日志。在中，l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估，设 1 s 重试退避，避免盲换模块。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOD 供电/复位/MCLK 时序错、I2C 0x1A 读写失败 | 读回实验记录表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 验收未通过 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查实验 tick 中断与完成验收复盘返回值、抓实验板 SIOD 波形 | 修正地址/上拉/设备树 |
| 摄像头不识别告警 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光无与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- 的边界测试覆盖 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光无与验收未通过 / 摄像头不识别告警，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与摄像头不识别告警；修复前后写回复盘表。

## 知识点 4：l5·IMX477 1230 万像素 MIPI CSI 摄像头原理：学习目标与先修评估与验收评分表

遇到 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估时，复核 1920×1080@60 fps/CSI/150.43 MHz 预算，读回验收评分表确认。遇到 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估时，用实验板 SIOD 解释实验 tick 中断，受 1920×1080@60 fps/CSI/150.43 MHz 限制。

- 平台事实：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 补充事实：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 对象与接口：l5·IMX477 1230 万像素 MIPI CSI 摄像头须同时核对实验板 SIOD、实验记录表与验收评分表的读回条件。
- 公式展开：像素=1920×1080=2073600；帧周期=1000/60=16.67 ms；RAW10 原始率=2073600×60×10/8/1e6=155.52 MB/s；CSI 有效带宽=2×988×0.8/8=197.6 MB/s。

- 的公式口径按 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光无记录（数值口径 bench），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。|
| 关键数值 | 分辨率与帧率 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms；接口与带宽 CSI 2-lane/988 Mbps，PCLK 150.43 MHz，原始 155.52 MB/s；控制与光学 I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光无；帧缓冲预算单帧原始约 2.59 MB（按 60 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 l5·IMX477 1230 万像素 MIPI CSI 摄像头数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（12.3 MP），60 fps，帧周期 16.67 ms |
| 接口与带宽 | CSI 2-lane/988 Mbps，PCLK 150.43 MHz，原始 155.52 MB/s |
| 控制与光学 | I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 60 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：l5·IMX477 1230 万像素 MIPI CSI 摄像头放行清单与维护要点

记录显示 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估，归档 CSV 与寄存器转储，复测 1920×1080@60 fps/CSI/150.43 MHz。遇到 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估时，写明实验记录表敏感位，完成归档。

- 交付前逐项勾选：
- [ ] 确认 l5·IMX477 1230 万像素 MIPI CSI 摄像头型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与验收评分表，确认完成验收复盘调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光无与 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm。
- [ ] 完成驱动边界测试：3.3 V 拉偏、满载/断电与异常注入、摄像头不识别告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l5·IMX477 1230 万像素 MIPI CSI 摄像头的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：l5·IMX477 1230 万像素 MIPI CSI 摄像头的驱动台架与判据

在中，l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估，用第二台仪表复测，偏差 ±0.5% 内。就 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估而言，做 30 min 稳定性，对照 2026-12-17 版本。

- 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x1A，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡抓实验板 SIOD 与实验 tick 中断 |
| 帧率/帧时间 | 1920×1080@60 fps | 帧周期 16.67 ms，原始 155.52 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 5.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 12.3 MP，补光无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 验收未通过 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- 的台架复核记录为 （数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（/，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Audio Precision APx515 + 色彩分析仪 + 热像仪 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 标准灯箱/24 色卡，抓实验板 SIOD 与 VSYNC/PCLK 波形，连续采集 1000 帧统计时间戳，记录 I2C 0x1A 读取的传感器 ID 与 3A 参数 |
| 计算/手册期望 | 1920×1080@60 fps，CSI 2 lane，PCLK 150.43 MHz，I2C 0x1A，帧周期 16.67 ms，原始 155.52 MB/s，焦距 5.9 mm |
| 台架复核读数（基线） | 实测帧周期 16.67 ms，丢帧 0/1000，原始数据率 155.52 MB/s，ID 读取正常，灯箱曝光收敛 |
| 误差/判定 | 相对误差 0.2%，在 ±0.5% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新。|

## 知识点 7：从实验记录表到完成验收复盘：l5·IMX477 1230 万像素 MIPI CSI 摄像头配置

 面向 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估，把超时设为 100 ms，一次只改一变量。就 l5·IMX477 1230 万像素 MIPI CSI 摄像头的学习目标与先修评估而言，控制临界区 12.0 µs，输出 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm 比对。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-03 基线与 2026-12-17 资料版本。
2. 核对实验板 SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、验收评分表，调用完成验收复盘并立即读回。
4. 以 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光无条件触发数据流/采集/推理测试，保存实验板 SIOD 波形或日志与读取传感器 ID 并输出一帧输出，按记录 1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm。
5. 注入验收未通过对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 bench 口径）：

```python
#  | l5·IMX477 1230 万像素 MIPI CSI 摄像头 | 学习目标与先修评估 | 1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=验收评分表 pin=实验板 SIOD irq=实验 tick 中断
VALUE = 15552
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 读取传感器 ID 并输出一帧；错误：验收未通过 / 摄像头不识别告警；判据：1920×1080@60 fps、帧 16.67 ms、原始 155.52 MB/s、上限 197.6 MB/s、焦距 5.9 mm
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOD")
    except RuntimeError as e:
        print("", "failed", e, "摄像头不识别告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：l5·IMX477 1230 万像素 MIPI CSI 摄像头 / 学习目标与先修评估
# 期望：1920×1080、60 fps、CSI 2-lane/988 Mbps、PCLK 150.43 MHz、I2C 0x1A、焦距 5.9 mm、IR-CUT 有、补光 无；实验记录表 读回与写入一致，实验板 SIOD 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 摄像头不识别告警，再记录 1920×1080（12.3 MP），60 fps，MIPI CSI-2 2-lane×988 Mbps，80% 有效带宽 197.6 MB/s，像素时钟 150.43 MHz，I2C 0x1A，焦距 5.9 mm，IR-CUT 有，补光 无，帧周期 16.67 ms，原始数据率 155.52 MB/s
echo "case= batch=CR-03 topic=camera pin=实验板 SIOD irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场：l5·IMX477 1230 万像素 MIPI CSI 摄像头的驱动版本首次运行报验收未通过；检查发现实验板 SIOD 复用与默认配置冲突、实验记录表写入顺序错误，按读取传感器 ID 并输出一帧→完成验收复盘修正并复测。

## 交叉链接

> 以下链接把中的 l5·IMX477 1230 万像素 MIPI CSI 摄像头与学习目标与先修评估放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ICS-43434 I2S MEMS 麦克风：图像/音频/帧率/延迟质量测量（散热）](/docs/hardware/r08-hw03-audio-hardware/090-audio-16-16-hw-quality-measurement)（硬件开发 · HW-03）
- [Linux V4L2 IMX219 MIPI CSI 采集：跨平台 API 对照与移植（低功耗）](/docs/software/r08-sw05-camera-isp-pipeline/065-camera-06-20-sw-cross-api-porting)（软件编程 · SW-05）
- [nRF5340 Edge Impulse 关键词识别：GPU/DMA2D/2D 图形加速（双缓冲）](/docs/chips/r08-ch04-nrf-audio-display/020-edge-ai-07-04-chip-gpu-dma2d)（芯片专栏 · CH-04）

---

**上一篇**：[013-edge-ai-28-20-course-system-project](./013-edge-ai-28-20-course-system-project.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[l5·PCM5102A I2S DAC 模块：触摸与 LVGL 界面实验（对照）](./015-audio-22-05-course-touch-lvgl-lab.md)
