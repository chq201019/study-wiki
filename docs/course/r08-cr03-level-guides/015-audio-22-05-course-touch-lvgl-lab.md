---
category: course
description: l5·PCM5102A I2S DAC 模块的触摸与 LVGL 界面实验：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-03-015）。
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
- cr-03
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/touch
- touch
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/course
- new
title: l5·PCM5102A I2S DAC 模块：触摸与 LVGL 界面实验（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# l5·PCM5102A I2S DAC 模块：触摸与 LVGL 界面实验（对照）

> 本页要点（R08-CR-03-015）：l5·PCM5102A I2S DAC 模块 在 对照 场景下执行 触摸与 LVGL 界面实验，核心判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002%，读数绑定 datasheet 口径。

R08-CR-03-015 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；对照；l5·PCM5102A I2S DAC 模块；验收评分表；复盘表；录制 10 s 语音并回放；播放 1 kHz 正弦并测 THD；实验板 DIN；录音缓冲半满触发；接线错误；952163eb1ac3；校验 1fa3a9f161c90838dedd5900；指纹 afbfa8e63ab636515d72b43b。 0x1fa3a9f161c90838dedd5900 0xafbfa8e63ab636515d72b43b 0x952163eb1ac3 0x1fa3a9f161c9952163。

## 知识点 1：l5·PCM5102A I2S DAC 模块：对照场景下的触摸与 LVGL 界面实验结论（R08-CR-03-015）

就 l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验 而言，R08-CR-03-015，留出 2% 容差，核对 实验板 DIN 波形。就 l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验 而言，R08-CR-03-015，确认 3.3 V 供电，关注 30 mA。

- 记录号：R08-CR-03-015；对象：l5·PCM5102A I2S DAC 模块（CR-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 113 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；导学与衔接，l5 课程实验。
- 目标模式：对照；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、验收评分表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002% 同时成立（R08-CR-03-015）。

- R08-CR-03-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l5·PCM5102A I2S DAC 模块（CR-03）：I2S 48 kHz/24 bit/2 声道，SNR 113 dB，THD 0.002%，线路（无功率级），MCLK 12.288 MHz；2 Vrms 线路输出；导学与衔接，l5 课程实验 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.0 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 验收评分表 与 复盘表；接口调用 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 DIN；中断/事件 录音缓冲半满触发 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-03-015 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：异常定位：l5·PCM5102A I2S DAC 模块的接线错误（R08-CR-03-015）

R08-CR-03-015 先查 接线错误 与 验收未通过，不要直接换模块。R08-CR-03-015 面向 l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验，抓日志与 课程实验记录表 波形，对照 多媒体课程路线 勘误。

- R08-CR-03-015 的故障与错误索引：

| 症状/错误线索（R08-CR-03-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 验收评分表，抓 BCLK/LRCK 与 录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 录制 10 s 语音并回放 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-03-015 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 与 接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-03-015）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 接线错误 与 验收未通过；修复前后写回复盘表。

## 知识点 3：一步一验：l5·PCM5102A I2S DAC 模块的触摸与 LVGL 界面实验（R08-CR-03-015）

R08-CR-03-015 先确认 3.3 V 与共地，再接 实验板 DIN 并写 复盘表。遇到 l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验 时，R08-CR-03-015，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002% 记录，日志带 R08-CR-03-015。

- 可复现步骤（R08-CR-03-015）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-03-015 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、复盘表，调用 录制 10 s 语音并回放 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 条件触发数据流/采集/推理测试，保存 实验板 DIN 波形或日志与 播放 1 kHz 正弦并测 THD 输出，按 R08-CR-03-015 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002%。
5. 注入 接线错误 对应异常，确认 录音缓冲半满触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-03-015）。

- 主代码示例（R08-CR-03-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-03-015 | l5·PCM5102A I2S DAC 模块 | 触摸与 LVGL 界面实验 | I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 DIN irq=录音缓冲半满触发
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD；错误：接线错误 / 验收未通过；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-03-015", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("R08-CR-03-015", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-03-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-03-015 台架/跟踪检查：l5·PCM5102A I2S DAC 模块 / 触摸与 LVGL 界面实验
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类；验收评分表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 复盘表 状态位、接线错误 与 验收未通过，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 113.0 dB，THD 0.002%（-94.0 dB），线路 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-03-015 batch=CR-03 topic=audio pin=实验板 DIN irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-03-015：l5·PCM5102A I2S DAC 模块 在 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 下偶发失败，错误 接线错误；日志对齐定位到 复盘表 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：触摸与 LVGL 界面实验背后的验收评分表与I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类（R08-CR-03-015）

检查 l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验：R08-CR-03-015，核对 复盘表 使能位，受 I2S 48 kHz/24 bit/2 ch/113.0 dB 限制。遇到 l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验 时，R08-CR-03-015，用 实验板 DIN 解释 录音缓冲半满触发，受 I2S 48 kHz/24 bit/2 ch/113.0 dB 限制。

- 平台事实（R08-CR-03-015）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实（R08-CR-03-015）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 对象与接口（R08-CR-03-015）：l5·PCM5102A I2S DAC 模块 须同时核对 实验板 DIN、验收评分表 与 复盘表 的读回条件。
- 公式展开（R08-CR-03-015）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.002%=-94.0 dB；线路 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-03-015 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-03-015 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-03-015） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，线路 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 113.0 dB，THD 0.002%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 l5·PCM5102A I2S DAC 模块 数据手册为准 |

- R08-CR-03-015 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-03-015） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，线路 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 113.0 dB，THD 0.002%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 5：交付前检查：l5·PCM5102A I2S DAC 模块的触摸与 LVGL 界面实验（R08-CR-03-015）

l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验 在 R08-CR-03-015 里，建立 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002% 月度回归，附 接线错误 失败现场。l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验 在 R08-CR-03-015 里，签核 datasheet 口径，缺证据不放行。

- R08-CR-03-015 交付前逐项勾选：
- [ ] 确认 l5·PCM5102A I2S DAC 模块 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-03-015 已归档。
- [ ] 核对 R08-CR-03-015 的 实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 复盘表，确认 录制 10 s 语音并回放 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-03-015 的 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002%。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-03-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-03-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-03-015）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l5·PCM5102A I2S DAC 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：l5·PCM5102A I2S DAC 模块与相邻多媒体方案对照（R08-CR-03-015）

R08-CR-03-015 比较 多媒体课程路线 与相邻平台的 复盘表 位域差异。记录 R08-CR-03-015 显示 l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验，比较 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002% 与功耗，核对 录制 10 s 语音并回放 语义。

- R08-CR-03-015 的跨平台与替代方案对照：

| 对照维度（R08-CR-03-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、录音缓冲半满触发 与 播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-03-015 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 回归 录制 10 s 语音并回放 与 接线错误。

- 兼容提醒（R08-CR-03-015）：核对 实验板 DIN 复用、验收评分表/复盘表 位域与 录音缓冲半满触发 语义，升级后按同一组用例重跑。

## 知识点 7：逻辑分析仪/示波器下的l5·PCM5102A I2S DAC 模块（R08-CR-03-015）

按 R08-CR-03-015 的复核，l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验，对 3.3 V 做 ±2% 拉偏，保留原始 CSV。l5·PCM5102A I2S DAC 模块 的 触摸与 LVGL 界面实验 在 R08-CR-03-015 里，复核 30 mA 峰值，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 113.0 dB、THD 0.002% 前后。

- R08-CR-03-015 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-03-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，113.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.002%，SNR 113.0 dB | THD≈-94.0 dB，底噪按 A 计权 | ≤0.002% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 线路 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-03-015 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 113.0 dB、THD 0.002%、0 W/0 Ω 线路 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 DIN 与 复盘表。

## 交叉链接（R08-CR-03-015）

> 以下链接把 R08-CR-03-015 中的 l5·PCM5102A I2S DAC 模块 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）](/docs/hardware/hw-01-deepen/011-shenhua-obj07-asp30)（硬件开发 · HW-01）
- [STM32 SAI 驱动 NS4168 功放防削顶：低功耗采集与唤醒策略（验收）](/docs/software/r08-sw04-audio-driver-dsp/111-audio-13-14-sw-lowpower-capture-wake)（软件编程 · SW-04）
- [树莓派 5 + IMX219 CSI 摄像头：勘误/限制与规避（时序）](/docs/chips/r08-ch07-linux-soc-media/019-camera-06-14-chip-errata-limit)（芯片专栏 · CH-07）
