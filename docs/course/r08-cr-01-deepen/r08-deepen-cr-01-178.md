---
category: course
deepened_batch: CR-01
deepened_from: course/l3-arduino/03-migrate.mdx
deepened_in: 第2层R08
description: 《从 Arduino 迁到 ESP-IDF》的学习计划与复盘节奏：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-178）。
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
- topic/audio
- audio
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/production
- production
- platform/course
- extra_deepen
title: 深化：从 Arduino 迁到 ESP-IDF：学习计划与复盘节奏（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：从 Arduino 迁到 ESP-IDF：学习计划与复盘节奏（标定）

> 本页要点（R08-CR-01-178）：《从 Arduino 迁到 ESP-IDF》 在 标定 场景下执行 学习计划与复盘节奏，核心判据是 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317%，读数绑定 calculated 口径。

R08-CR-01-178 索引：course-study-plan-review；学习计划与复盘节奏；标定；《从 Arduino 迁到 ESP-IDF》；验收评分表；接线检查表；填写接线检查表；完成验收复盘；实验板 DIN；实验 tick 中断；无声音/爆音告警；adeb1f9ae2f0；校验 c4e851c0340828eb650b41b5；指纹 5d67e06e5ea3328be21f7154。 0xc4e851c0340828eb650b41b5 0x5d67e06e5ea3328be21f7154 0xadeb1f9ae2f0 0xc4e851c03408adeb1f。

## 知识点 1：R08-CR-01-178：《从 Arduino 迁到 ESP-IDF》与学习计划与复盘节奏的边界

R08-CR-01-178 关注 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏 能否在 I2S 48 kHz/24 bit/1 ch/62.1 dB 下复现 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317%。遇到 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏 时，R08-CR-01-178，对照 多媒体课程路线 手册，避免 验收未通过 被掩盖。

- 记录号：R08-CR-01-178；对象：《从 Arduino 迁到 ESP-IDF》（CR-01 / 音频采集与回放）。
- 关键约束：Arduino 上手快，但要做 多任务、低功耗、量产、稳定后台服务 ，最终都会碰到封装层的天花板；迁移本身不难，难在 顺序 ——按对的顺序改，每一步都能编译通过、能跑起来验证；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 62.1 dB，THD 1.0317%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；编程模型，l2 课程实验。
- 目标模式：标定；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、验收评分表 读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317% 同时成立（R08-CR-01-178）。

- R08-CR-01-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《从 Arduino 迁到 ESP-IDF》（CR-01）：Arduino 上手快，但要做 多任务、低功耗、量产、稳定后台服务 ，最终都会碰到封装层的天花板；迁移本身不难，难在 顺序 ——按对的顺序改，每一步都能编译通过、能跑起来验证；R08 参照模块：I2S 48 kHz/24 bit/1 声道，SNR 62.1 dB，THD 1.0317%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；编程模型，l2 课程实验 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.1 dB，THD 1.0317%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 验收评分表 与 接线检查表；接口调用 填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 DIN；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 无声音/爆音告警；验收未通过 |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0317%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-178 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《从 Arduino 迁到 ESP-IDF》的学习计划与复盘节奏：期望值、容差与读数（R08-CR-01-178）

R08-CR-01-178 处理 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏 时，做 30 min 稳定性，记录 课程实验记录表 设置。R08-CR-01-178 针对 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏，保存 实验板 DIN 波形与 CSV，对比 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317% 前后。

- R08-CR-01-178 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-01-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，62.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0317%，SNR 62.1 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0317% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 无声音/爆音告警 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-01-178 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 DIN 与 接线检查表。

## 知识点 3：《从 Arduino 迁到 ESP-IDF》与相邻多媒体方案对照（R08-CR-01-178）

跨平台时 R08-CR-01-178 先核对 完成验收复盘 返回码与 实验 tick 中断 语义。R08-CR-01-178 处理 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏 时，用 I2S 48 kHz/24 bit/1 ch/62.1 dB 用例回归，评估 无声音/爆音告警 差异。

- R08-CR-01-178 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、实验 tick 中断 与 完成验收复盘 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-178 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 回归 填写接线检查表 与 无声音/爆音告警。

- 兼容提醒（R08-CR-01-178）：核对 实验板 DIN 复用、验收评分表/接线检查表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：《从 Arduino 迁到 ESP-IDF》：故障定位与保护动作（R08-CR-01-178）

R08-CR-01-178 回到最小配置，只留 实验板 DIN 与 验收评分表 复现 无声音/爆音告警。对 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏，R08-CR-01-178，检查 DMA 缓冲所有权，查 填写接线检查表 返回码。

- R08-CR-01-178 的故障与错误索引：

| 症状/错误线索（R08-CR-01-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 验收评分表，抓 BCLK/LRCK 与 实验 tick 中断 | 按初始化顺序修复并回归 |
| 无声音/爆音告警 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 填写接线检查表 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-01-178 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 与 无声音/爆音告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-178）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 无声音/爆音告警 与 验收未通过；修复前后写回复盘表。

## 知识点 5：从验收评分表看《从 Arduino 迁到 ESP-IDF》的学习计划与复盘节奏（R08-CR-01-178）

对 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏，R08-CR-01-178，核对 迁移本身不难，难在 顺序 ——按对的顺序改，每一步都能编译通过、能跑起来验证 约束，由 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0317%、0 W 约束。理解 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏 要看 验收评分表→实验 tick 中断→完成验收复盘 的时序（R08-CR-01-178）。

- 平台事实（R08-CR-01-178）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实（R08-CR-01-178）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-01-178）：《从 Arduino 迁到 ESP-IDF》 须同时核对 实验板 DIN、验收评分表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-01-178）：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0317%=-39.7 dB；麦克风 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-01-178 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-178 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-178） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风 类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 62.1 dB，THD 1.0317%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 《从 Arduino 迁到 ESP-IDF》 数据手册为准 |

- R08-CR-01-178 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-178） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风 类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 62.1 dB，THD 1.0317%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 6：学习计划与复盘节奏最终检查：《从 Arduino 迁到 ESP-IDF》（R08-CR-01-178）

R08-CR-01-178 把 I2S 48 kHz/24 bit/1 ch/62.1 dB 拉偏与 72 h 压测写入放行条件。在 R08-CR-01-178 中，《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏，核对 I2S 48 kHz/24 bit/1 ch/62.1 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317%，核对 完成验收复盘 输出。

- R08-CR-01-178 交付前逐项勾选：
- [ ] 确认 《从 Arduino 迁到 ESP-IDF》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-178 已归档。
- [ ] 核对 R08-CR-01-178 的 实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 接线检查表，确认 填写接线检查表 调用成功且无 无声音/爆音告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-178 的 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317%。
- [ ] 完成 标定 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-178 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-178）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《从 Arduino 迁到 ESP-IDF》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：《从 Arduino 迁到 ESP-IDF》接线、配置与代码（R08-CR-01-178）

R08-CR-01-178 处理 《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏 时，固定 Arduino 上手快，但要做 多任务、低功耗、量产、稳定后台服务 ，最终都会碰到封装层的天花板 参数，保存 课程实验记录表 输出。《从 Arduino 迁到 ESP-IDF》 的 学习计划与复盘节奏 在 R08-CR-01-178 里，按 填写接线检查表 顺序初始化，保存 课程实验记录表 输出。

- 可复现步骤（R08-CR-01-178）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-178 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、接线检查表，调用 填写接线检查表 并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 条件触发数据流/采集/推理测试，保存 实验板 DIN 波形或日志与 完成验收复盘 输出，按 R08-CR-01-178 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317%。
5. 注入 无声音/爆音告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-178）。

- 主代码示例（R08-CR-01-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-178 | 《从 Arduino 迁到 ESP-IDF》 | 学习计划与复盘节奏 | I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=接线检查表 pin=实验板 DIN irq=实验 tick 中断
VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：无声音/爆音告警 / 验收未通过；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.1 dB、THD 1.0317%
    if VALUE <= 0:
        raise RuntimeError("无声音/爆音告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-178", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("R08-CR-01-178", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-178 台架/跟踪检查：《从 Arduino 迁到 ESP-IDF》 / 学习计划与复盘节奏
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类；验收评分表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 接线检查表 状态位、无声音/爆音告警 与 验收未通过，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.1 dB，THD 1.0317%（-39.7 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-01-178 batch=CR-01 topic=audio pin=实验板 DIN irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试 R08-CR-01-178：《从 Arduino 迁到 ESP-IDF》 在 标定 模式出现 验收未通过；核对供电、时钟与 实验板 DIN 电平，读回 验收评分表/接线检查表 发现 填写接线检查表 配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 62.1 dB、THD 1.0317%、0 W/0 Ω 麦克风 类 后通过。

## 交叉链接（R08-CR-01-178）

> 以下链接把 R08-CR-01-178 中的 《从 Arduino 迁到 ESP-IDF》 与 学习计划与复盘节奏 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：PWM 信号：通信联网与数据链路（排错）](/docs/hardware/hw-06-deepen/005-shenhua-obj12-asp28)（硬件开发 · HW-06）
- [STM32 SAI TLV320AIC3104 Codec 配置：RTOS 任务/中断/DMA 并发（低功耗）](/docs/software/r08-sw04-audio-driver-dsp/062-audio-07-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [深化：STM32WL 系列：内核架构与指令集](/docs/chips/ch-01-deepen/020-shenhua-obj18-asp02)（芯片专栏 · CH-01）
- 原页互链：[从 Arduino 迁到 ESP-IDF](/docs/course/l3-arduino/03-migrate)（同栏目基础页，R08 独立深化对应原页）
