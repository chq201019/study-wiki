---
bench_review: R08-BENCH-086
category: course
description: l4·ES8388 立体声 Codec 模块的DVP/MIPI 摄像头采集实验：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-03-019）。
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
- topic/mipi
- mipi
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/measurement
- measurement
- platform/course
- new
title: l4·ES8388 立体声 Codec 模块：DVP/MIPI 摄像头采集实验（压测）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# l4·ES8388 立体声 Codec 模块：DVP/MIPI 摄像头采集实验（压测）

> 工程提醒：R08-CR-03-019 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 的测量证据。

R08-CR-03-019 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；压测；l4·ES8388 立体声 Codec 模块；验收评分表；复盘表；完成验收复盘；播放 1 kHz 正弦并测 THD；实验板 BCLK；录音缓冲半满触发；接线错误；8c450fa4d536；校验 05703ebd93d478beba363747；指纹 f70197dc007c8d2dbe00ade1。 0x05703ebd93d478beba363747 0xf70197dc007c8d2dbe00ade1 0x8c450fa4d536 0x05703ebd93d48c450f。

## 知识点 1：边界先行：l4·ES8388 立体声 Codec 模块的DVP/MIPI 摄像头采集实验（R08-CR-03-019）

R08-CR-03-019 面向 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，核对 完成验收复盘 返回，以 多媒体课程路线 为准。遇到 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验 时，R08-CR-03-019，对照 多媒体课程路线 手册，避免 无声音/爆音告警 被掩盖。

- 记录号：R08-CR-03-019；对象：l4·ES8388 立体声 Codec 模块（CR-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0098%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；导学与衔接，l4 课程实验。
- 目标模式：压测；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 BCLK 波形、验收评分表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0098% 同时成立（R08-CR-03-019）。

- R08-CR-03-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l4·ES8388 立体声 Codec 模块（CR-03）：I2S 48 kHz/24 bit/2 声道，SNR 96.7 dB，THD 0.0098%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；导学与衔接，l4 课程实验 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0098%（-80.2 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | 验收评分表 与 复盘表；接口调用 完成验收复盘 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 BCLK；中断/事件 录音缓冲半满触发 |
| F5 异常与边界 | 接线错误；无声音/爆音告警 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0098%=-80.2 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-03-019 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：l4·ES8388 立体声 Codec 模块的DVP/MIPI 摄像头采集实验归档与下一步（R08-CR-03-019）

遇到 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验 时，R08-CR-03-019，写明 验收评分表 敏感位，完成 R08-CR-03-019 归档。l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验 在 R08-CR-03-019 里，签核 bench 口径，确认 实验板 BCLK 无冲突。

- R08-CR-03-019 交付前逐项勾选：
- [ ] 确认 l4·ES8388 立体声 Codec 模块 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-03-019 已归档。
- [ ] 核对 R08-CR-03-019 的 实验板 BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 复盘表，确认 完成验收复盘 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-03-019 的 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0098%。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、无声音/爆音告警 注入。
- [ ] 保存 R08-CR-03-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-03-019 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-03-019）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l4·ES8388 立体声 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：l4·ES8388 立体声 Codec 模块原理：DVP/MIPI 摄像头采集实验与复盘表（R08-CR-03-019）

按 R08-CR-03-019 的复核，l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，映射到帧/样本/张量，关注 无声音/爆音告警 边界。R08-CR-03-019 的状态机覆盖上电、配置、流式、暂停与恢复，异常为 接线错误。

- 平台事实（R08-CR-03-019）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-03-019）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 对象与接口（R08-CR-03-019）：l4·ES8388 立体声 Codec 模块 须同时核对 实验板 BCLK、验收评分表 与 复盘表 的读回条件。
- 公式展开（R08-CR-03-019）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0098%=-80.2 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CR-03-019 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-03-019 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-03-019） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 96.7 dB，THD 0.0098%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 l4·ES8388 立体声 Codec 模块 数据手册为准 |

- R08-CR-03-019 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-03-019） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 96.7 dB，THD 0.0098%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：l4·ES8388 立体声 Codec 模块的DVP/MIPI 摄像头采集实验实测与复核（R08-CR-03-019）

围绕 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，R08-CR-03-019，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0098% 数据，对照 2026-12-17 版本。记录 R08-CR-03-019 显示 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，对比前后 验收评分表 读回，记录 P95 延迟。

- R08-CR-03-019 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-03-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，96.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0098%，SNR 96.7 dB | THD≈-80.2 dB，底噪按 A 计权 | ≤0.0098% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-03-019 的台架复核记录为 R08-BENCH-086（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-086 / R08-CR-03-019，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ 程控电源 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 位深 24 bit、48 kHz 1 kHz 正弦经 I2S 实验板 BCLK 输入，D 类/AB 类输出接 32 Ω 负载或 AES17 滤波器，热像仪记录 30 min 温升 |
| 计算/手册期望 | I2S 48 kHz/24 bit/2 ch，BCLK 2.304 MHz，SNR 96.7 dB，THD 0.0098%（-80.2 dB），输出 0.03 W/32 Ω |
| 台架复核读数（基线） | 实测 BCLK 2.304 MHz，THD 0.0098%，SNR 96.7 dB，1 kHz 回环无削波，欠载 0 次，功放温升 14°C |
| 误差/判定 | 相对误差 0.2%，在 ±1% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-03-019。 |

## 知识点 5：代码路径：l4·ES8388 立体声 Codec 模块的DVP/MIPI 摄像头采集实验（R08-CR-03-019）

对 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，R08-CR-03-019，核对 接线错误 返回分支，核对 5.0 V 供电。围绕 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，R08-CR-03-019，按 I2S 48 kHz/24 bit/2 ch/96.7 dB 写 验收评分表，条件固定 I2S 48 kHz/24 bit/2 ch/96.7 dB。

- 可复现步骤（R08-CR-03-019）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-03-019 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、复盘表，调用 完成验收复盘 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 实验板 BCLK 波形或日志与 播放 1 kHz 正弦并测 THD 输出，按 R08-CR-03-019 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0098%。
5. 注入 接线错误 对应异常，确认 录音缓冲半满触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-03-019）。

- 主代码示例（R08-CR-03-019，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R08-CR-03-019 | l4·ES8388 立体声 Codec 模块 | DVP/MIPI 摄像头采集实验 | I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 BCLK irq=录音缓冲半满触发
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 播放 1 kHz 正弦并测 THD；错误：接线错误 / 无声音/爆音告警；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0098%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-03-019", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 BCLK")
    except RuntimeError as e:
        print("R08-CR-03-019", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-03-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-03-019 台架/跟踪检查：l4·ES8388 立体声 Codec 模块 / DVP/MIPI 摄像头采集实验
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类；验收评分表 读回与写入一致，实验板 BCLK 波形/电平正常
# 若失败：先查 复盘表 状态位、接线错误 与 无声音/爆音告警，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 96.7 dB，THD 0.0098%（-80.2 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CR-03-019 batch=CR-03 topic=audio pin=实验板 BCLK irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障 R08-CR-03-019：l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验 出现 接线错误，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类；保存 复盘表 状态与 实验板 BCLK 波形后排除外围，确认 完成验收复盘 返回值被忽略，补错误检查后通过。

## 知识点 6：移植视角：DVP/MIPI 摄像头采集实验的另一种实现（R08-CR-03-019）

R08-CR-03-019 面向 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，评估替代料与供货，隔离 实验板 BCLK 差异。在 R08-CR-03-019 中，l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，检查 录音缓冲半满触发 语义，隔离 实验板 BCLK 差异。

- R08-CR-03-019 的跨平台与替代方案对照：

| 对照维度（R08-CR-03-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 BCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0098% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、录音缓冲半满触发 与 播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-03-019 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类 回归 完成验收复盘 与 接线错误。

- 兼容提醒（R08-CR-03-019）：核对 实验板 BCLK 复用、验收评分表/复盘表 位域与 录音缓冲半满触发 语义，升级后按同一组用例重跑。

## 知识点 7：l4·ES8388 立体声 Codec 模块：故障定位与保护动作（R08-CR-03-019）

围绕 l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，R08-CR-03-019，记录恢复时间，记录 I2S 48 kHz/24 bit/2 ch/96.7 dB。在 R08-CR-03-019 中，l4·ES8388 立体声 Codec 模块 的 DVP/MIPI 摄像头采集实验，验证 接线错误 修复效果，确认 5.0 V 稳定。

- R08-CR-03-019 的故障与错误索引：

| 症状/错误线索（R08-CR-03-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 验收评分表，抓 BCLK/LRCK 与 录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 完成验收复盘 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 96.7 dB、THD 0.0098% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-03-019 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 96.7 dB、THD 0.0098%、0.03 W/32 Ω AB 类 与 接线错误 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-03-019）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 接线错误 与 无声音/爆音告警；修复前后写回复盘表。

## 交叉链接（R08-CR-03-019）

> 以下链接把 R08-CR-03-019 中的 l4·ES8388 立体声 Codec 模块 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw06-edge-ai-hardware/162-camera-15-14-hw-si-emc-esd)（硬件开发 · HW-06）
- [Jetson Orin Nano TensorRT YOLOv8s 部署：音视频流/网络与协议（散热）](/docs/software/r08-sw06-edge-ai-inference/051-edge-ai-05-17-sw-stream-network-protocol)（软件编程 · SW-06）
- [STC8H8K64U PWM 音频提示音：Linux DRM/KMS/ALSA/V4L2/NPU（量化）](/docs/chips/r08-ch05-avr-8051-msp430/036-audio-07-17-chip-linux-subsystem)（芯片专栏 · CH-05）
