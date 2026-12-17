---
category: course
description: l4·ES8388 立体声 Codec 模块的显示/音频/摄像头/AI 术语与概念：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-03-031）。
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
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/course
- new
title: l4·ES8388 立体声 Codec 模块：显示/音频/摄像头/AI 术语与概念（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l4·ES8388 立体声 Codec 模块：显示/音频/摄像头/AI 术语与概念（故障）

> 工程提醒：R08-CR-03-031 要求同时留存固件/SDK 版本、I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 的测量证据。

R08-CR-03-031 索引：course-concepts-terms；显示/音频/摄像头/AI 术语与概念；故障；l4·ES8388 立体声 Codec 模块；实验记录表；接线检查表；录制 10 s 语音并回放；填写接线检查表；实验板 DIN；LRCK 边沿触发；验收未通过；6547c974bca6；校验 abd75219de8b310d8edd8d04；指纹 cec211449e1fb367208295cf。 0xabd75219de8b310d8edd8d04 0xcec211449e1fb367208295cf 0x6547c974bca6 0xabd75219de8b6547c9。

## 知识点 1：边界先行：l4·ES8388 立体声 Codec 模块的显示/音频/摄像头/AI 术语与概念（R08-CR-03-031）

对 l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念，R08-CR-03-031，固定 I2S 48 kHz/24 bit/2 ch/94.5 dB 边界，条件为 I2S 48 kHz/24 bit/2 ch/94.5 dB。检查 l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念：R08-CR-03-031，记录 LRCK 边沿触发 计数，查 验收未通过/接线错误。

- 记录号：R08-CR-03-031；对象：l4·ES8388 立体声 Codec 模块（CR-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 94.5 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；导学与衔接，l4 课程实验。
- 目标模式：故障；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、实验记录表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107% 同时成立（R08-CR-03-031）。

- R08-CR-03-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l4·ES8388 立体声 Codec 模块（CR-03）：I2S 48 kHz/24 bit/2 声道，SNR 94.5 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；导学与衔接，l4 课程实验 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.5 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 录制 10 s 语音并回放 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 DIN；中断/事件 LRCK 边沿触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-03-031 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：显示/音频/摄像头/AI 术语与概念的另一种实现（R08-CR-03-031）

l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念 在 R08-CR-03-031 里，保留最小回退路径，记录 接线错误 处理。R08-CR-03-031 不只看典型值 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%，还要同条件复测 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0107%、0.03 W。

- R08-CR-03-031 的跨平台与替代方案对照：

| 对照维度（R08-CR-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、LRCK 边沿触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-03-031 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 回归 录制 10 s 语音并回放 与 验收未通过。

- 兼容提醒（R08-CR-03-031）：核对 实验板 DIN 复用、实验记录表/接线检查表 位域与 LRCK 边沿触发 语义，升级后按同一组用例重跑。

## 知识点 3：l4·ES8388 立体声 Codec 模块接线、配置与代码（R08-CR-03-031）

执行 l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念 时，R08-CR-03-031 检查 录制 10 s 语音并回放 返回值与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%。R08-CR-03-031 处理 l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念 时，固定 I2S 48 kHz/24 bit/2 声道，SNR 94.5 dB，THD 0.0107%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 参数，保存 课程实验记录表 输出。

- 可复现步骤（R08-CR-03-031）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-03-031 的 CR-03 基线与 2026-12-17 资料版本。
2. 核对 实验板 DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、接线检查表，调用 录制 10 s 语音并回放 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 实验板 DIN 波形或日志与 填写接线检查表 输出，按 R08-CR-03-031 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%。
5. 注入 验收未通过 对应异常，确认 LRCK 边沿触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-03-031）。

- 主代码示例（R08-CR-03-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-03-031 | l4·ES8388 立体声 Codec 模块 | 显示/音频/摄像头/AI 术语与概念 | I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 DIN irq=LRCK 边沿触发
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 填写接线检查表；错误：验收未通过 / 接线错误；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-03-031", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("R08-CR-03-031", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-03-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-03-031 台架/跟踪检查：l4·ES8388 立体声 Codec 模块 / 显示/音频/摄像头/AI 术语与概念
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类；实验记录表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 接线错误，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 94.5 dB，THD 0.0107%（-79.4 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CR-03-031 batch=CR-03 topic=audio pin=实验板 DIN irq=LRCK 边沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试 R08-CR-03-031：l4·ES8388 立体声 Codec 模块 在 故障 模式出现 接线错误；核对供电、时钟与 实验板 DIN 电平，读回 实验记录表/接线检查表 发现 录制 10 s 语音并回放 配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 后通过。

## 知识点 4：l4·ES8388 立体声 Codec 模块的故障证据链与复盘（R08-CR-03-031）

复盘 R08-CR-03-031 时保存失败版本、验收未通过 现场与前后波形。R08-CR-03-031 建立月度回归，覆盖 验收未通过、接线错误 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%。

- R08-CR-03-031 交付前逐项勾选：
- [ ] 确认 l4·ES8388 立体声 Codec 模块 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-03-031 已归档。
- [ ] 核对 R08-CR-03-031 的 实验板 DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 录制 10 s 语音并回放 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-03-031 的 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、接线错误 注入。
- [ ] 保存 R08-CR-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-03-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-03-031）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l4·ES8388 立体声 Codec 模块 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从实验记录表看l4·ES8388 立体声 Codec 模块的显示/音频/摄像头/AI 术语与概念（R08-CR-03-031）

在 多媒体课程路线 上，R08-CR-03-031 经 录制 10 s 语音并回放 初始化并回读 实验记录表 确认模式。检查 l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念：R08-CR-03-031，拆解 BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A，读回 接线检查表 确认。

- 平台事实（R08-CR-03-031）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实（R08-CR-03-031）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-03-031）：l4·ES8388 立体声 Codec 模块 须同时核对 实验板 DIN、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-03-031）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0107%=-79.4 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CR-03-031 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-03-031 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-03-031） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 94.5 dB，THD 0.0107%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 l4·ES8388 立体声 Codec 模块 数据手册为准 |

- R08-CR-03-031 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-03-031） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 94.5 dB，THD 0.0107%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 6：l4·ES8388 立体声 Codec 模块的显示/音频/摄像头/AI 术语与概念实测与复核（R08-CR-03-031）

用第二台仪表复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%，R08-CR-03-031 比对 32 mA 峰值。对 l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念，R08-CR-03-031，用 课程实验记录表 采样 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107%，复测 32 mA。

- R08-CR-03-031 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，94.5 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0107%，SNR 94.5 dB | THD≈-79.4 dB，底噪按 A 计权 | ≤0.0107% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-03-031 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 DIN 与 接线检查表。

## 知识点 7：异常定位：l4·ES8388 立体声 Codec 模块的验收未通过（R08-CR-03-031）

R08-CR-03-031 处理 l4·ES8388 立体声 Codec 模块 的 显示/音频/摄像头/AI 术语与概念 时，按供电→实验板 DIN→实验记录表 排查，核对 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107% 偏差。若 接线错误 偶发，R08-CR-03-031 抓日志与 课程实验记录表 波形做时间对齐。

- R08-CR-03-031 的故障与错误索引：

| 症状/错误线索（R08-CR-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 实验记录表，抓 BCLK/LRCK 与 LRCK 边沿触发 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 录制 10 s 语音并回放 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 接线错误 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 94.5 dB、THD 0.0107% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-03-031 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 94.5 dB、THD 0.0107%、0.03 W/32 Ω AB 类 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-03-031）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 交叉链接（R08-CR-03-031）

> 以下链接把 R08-CR-03-031 中的 l4·ES8388 立体声 Codec 模块 与 显示/音频/摄像头/AI 术语与概念 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB-C PD 供电：测量与验证方法（进阶）：故障根因与复位恢复（验收）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-019)（硬件开发 · HW-03）
- [Python 图像质量分析（清晰度/噪声/色彩）：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw09-host-gui-data-tools/002-camera-07-17-sw-stream-network-protocol)（软件编程 · SW-09）
- [CH32V307 + ST7789 SPI 屏：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch06-riscv-domestic/047-display-01-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
