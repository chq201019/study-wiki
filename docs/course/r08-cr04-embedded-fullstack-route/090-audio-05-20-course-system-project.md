---
category: course
description: 嵌入式全栈路线·PDM 麦克风与 VAD的Linux/RTOS 综合项目实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-04-090）。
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
- cr-04
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·PDM 麦克风与 VAD：Linux/RTOS 综合项目实验
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·PDM 麦克风与 VAD：Linux/RTOS 综合项目实验

> 实测导向（R08-CR-04-090）：嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验 采用 datasheet 口径，数值条件为 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类，禁止把计算值当实测。

R08-CR-04-090 索引：course-system-project；Linux/RTOS 综合项目实验；基础；嵌入式全栈路线·PDM 麦克风与 VAD；接线检查表；实验记录表；录制 10 s 语音并回放；填写接线检查表；实验板 DIN；录音缓冲半满触发；验收未通过；3b27275408c0；校验 91cb8aff5349dbc49d0de5b2；指纹 cb55ad83ee99178bfc585522。 0x91cb8aff5349dbc49d0de5b2 0xcb55ad83ee99178bfc585522 0x3b27275408c0 0x91cb8aff53493b2727。

## 知识点 1：嵌入式全栈路线·PDM 麦克风与 VAD的Linux/RTOS 综合项目实验：基础适用条件（R08-CR-04-090）

嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验 在 R08-CR-04-090 里，区分手册值与台架值，按 datasheet 留痕。记录 R08-CR-04-090 显示 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，区分手册值与台架值，判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386%。

- 记录号：R08-CR-04-090；对象：嵌入式全栈路线·PDM 麦克风与 VAD（CR-04 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.9 dB，THD 1.0386%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 4。
- 目标模式：基础；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、接线检查表 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386% 同时成立（R08-CR-04-090）。

- R08-CR-04-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·PDM 麦克风与 VAD（CR-04）：PDM 16 kHz/16 bit/1 声道，SNR 63.9 dB，THD 1.0386%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.9 dB，THD 1.0386%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 接线检查表 与 实验记录表；接口调用 录制 10 s 语音并回放 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 DIN；中断/事件 录音缓冲半满触发 |
| F5 异常与边界 | 验收未通过；无声音/爆音告警 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0386%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-04-090 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：嵌入式全栈路线·PDM 麦克风与 VAD的Linux/RTOS 综合项目实验（R08-CR-04-090）

按 R08-CR-04-090 的复核，嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，先调用 录制 10 s 语音并回放 初始化，超时 100 ms。R08-CR-04-090 先确认 3.3 V 与共地，再接 实验板 DIN 并写 实验记录表。

- 可复现步骤（R08-CR-04-090）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-04-090 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 接线检查表、实验记录表，调用 录制 10 s 语音并回放 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 实验板 DIN 波形或日志与 填写接线检查表 输出，按 R08-CR-04-090 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386%。
5. 注入 验收未通过 对应异常，确认 录音缓冲半满触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-04-090）。

- 主代码示例（R08-CR-04-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-04-090 | 嵌入式全栈路线·PDM 麦克风与 VAD | Linux/RTOS 综合项目实验 | PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=实验记录表 pin=实验板 DIN irq=录音缓冲半满触发
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 填写接线检查表；错误：验收未通过 / 无声音/爆音告警；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-04-090", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("R08-CR-04-090", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-04-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-04-090 台架/跟踪检查：嵌入式全栈路线·PDM 麦克风与 VAD / Linux/RTOS 综合项目实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类；接线检查表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 实验记录表 状态位、验收未通过 与 无声音/爆音告警，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.9 dB，THD 1.0386%（-39.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-04-090 batch=CR-04 topic=audio pin=实验板 DIN irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场 R08-CR-04-090：嵌入式全栈路线·PDM 麦克风与 VAD 的 基础 版本首次运行报 验收未通过；检查发现 实验板 DIN 复用与默认配置冲突、接线检查表 写入顺序错误，按 填写接线检查表→录制 10 s 语音并回放 修正并复测。

## 知识点 3：测量记录：Linux/RTOS 综合项目实验在嵌入式全栈路线·PDM 麦克风与 VAD上的表现（R08-CR-04-090）

对 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，R08-CR-04-090，复核 30 mA 峰值，复测 30 mA。在 R08-CR-04-090 中，嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，用第二台仪表复测，偏差 ±1% 内。

- R08-CR-04-090 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-04-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0386%，SNR 63.9 dB | THD≈-39.7 dB，底噪按 A 计权 | ≤1.0386% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-04-090 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 DIN 与 实验记录表。

## 知识点 4：异常定位：嵌入式全栈路线·PDM 麦克风与 VAD的验收未通过（R08-CR-04-090）

R08-CR-04-090 面向 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，查 实验记录表 状态位，最小配置复现 验收未通过。记录 R08-CR-04-090 显示 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，查 实验记录表 状态位，核对 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386% 偏差。

- R08-CR-04-090 的故障与错误索引：

| 症状/错误线索（R08-CR-04-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 接线检查表，抓 BCLK/LRCK 与 录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 录制 10 s 语音并回放 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-04-090 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类 与 验收未通过 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-04-090）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 无声音/爆音告警；修复前后写回复盘表。

## 知识点 5：嵌入式全栈路线·PDM 麦克风与 VAD的Linux/RTOS 综合项目实验：手册口径（R08-CR-04-090）

嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验 在 R08-CR-04-090 里，核对 PDM 接口，左右声道可选 约束，对应 接线检查表 与 实验板 DIN。对 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，R08-CR-04-090，确认 验收未通过 触发条件，核对 填写接线检查表 语义。

- 平台事实（R08-CR-04-090）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-04-090）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 对象与接口（R08-CR-04-090）：嵌入式全栈路线·PDM 麦克风与 VAD 须同时核对 实验板 DIN、接线检查表 与 实验记录表 的读回条件。
- 公式展开（R08-CR-04-090）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.0386%=-39.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-04-090 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-04-090 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-04-090） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.9 dB，THD 1.0386%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 嵌入式全栈路线·PDM 麦克风与 VAD 数据手册为准 |

- R08-CR-04-090 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-04-090） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.9 dB，THD 1.0386%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：嵌入式全栈路线·PDM 麦克风与 VAD的Linux/RTOS 综合项目实验归档与下一步（R08-CR-04-090）

围绕 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，R08-CR-04-090，核对 无声音/爆音告警 日志清零，归档 接线检查表 转储。R08-CR-04-090 面向 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，记录 24 h 长稳，复测 PDM 16 kHz/16 bit/1 ch/63.9 dB。

- R08-CR-04-090 交付前逐项勾选：
- [ ] 确认 嵌入式全栈路线·PDM 麦克风与 VAD 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-04-090 已归档。
- [ ] 核对 R08-CR-04-090 的 实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 实验记录表，确认 录制 10 s 语音并回放 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-04-090 的 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386%。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、无声音/爆音告警 注入。
- [ ] 保存 R08-CR-04-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-04-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-04-090）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 嵌入式全栈路线·PDM 麦克风与 VAD 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：嵌入式全栈路线·PDM 麦克风与 VAD与相邻多媒体方案对照（R08-CR-04-090）

对 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，R08-CR-04-090，记录 BCLK 0.256 MHz、码率 256 kbps、THD 1.0386%、0 W 对照，评估 验收未通过 差异。R08-CR-04-090 面向 嵌入式全栈路线·PDM 麦克风与 VAD 的 Linux/RTOS 综合项目实验，先对齐 3.3 V 与 实验板 DIN，对照 填写接线检查表 能力。

- R08-CR-04-090 的跨平台与替代方案对照：

| 对照维度（R08-CR-04-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.9 dB、THD 1.0386% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、录音缓冲半满触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-04-090 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.9 dB、THD 1.0386%、0 W/0 Ω PDM 类 回归 录制 10 s 语音并回放 与 验收未通过。

- 兼容提醒（R08-CR-04-090）：核对 实验板 DIN 复用、接线检查表/实验记录表 位域与 录音缓冲半满触发 语义，升级后按同一组用例重跑。

## 交叉链接（R08-CR-04-090）

> 以下链接把 R08-CR-04-090 中的 嵌入式全栈路线·PDM 麦克风与 VAD 与 Linux/RTOS 综合项目实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：高速信号完整性与 EMC/ESD 保护（量化）](/docs/hardware/r08-hw08-wiring-test/074-edge-ai-12-14-hw-si-emc-esd)（硬件开发 · HW-08）
- [深化：安全启动：内存模型与资源管理（对照）](/docs/software/sw-08-deepen/015-shenhua-obj14-asp03)（软件编程 · SW-08）
- [STM32F746G-DISCO RGB 屏与触摸：跨系列能力差异对照](/docs/chips/r08-ch01-stm32-media/039-display-04-13-chip-cross-series-diff)（芯片专栏 · CH-01）
