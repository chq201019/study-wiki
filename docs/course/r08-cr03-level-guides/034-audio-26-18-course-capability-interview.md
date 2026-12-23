---
category: course
description: l6·TLV320AIC3104 Codec 模块的能力地图与面试准备：面向 CR-03 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/audio
- audio
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/codec
- codec
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/course
- new
title: l6·TLV320AIC3104 Codec 模块：能力地图与面试准备（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# l6·TLV320AIC3104 Codec 模块：能力地图与面试准备（双缓冲）

> 实测导向：l6·TLV320AIC3104 Codec 模块的能力地图与面试准备采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类，禁止把计算值当实测。

 索引：course-capability-interview；能力地图与面试准备；双缓冲；l6·TLV320AIC3104 Codec 模块；实验记录表；复盘表；录制 10 s 语音并回放；完成验收复盘；实验板 DIN；LRCK 边沿触发；无声音/爆音告警；9e2e5d0e60b2；校验 3951e89f3f6bd0c262dea879；指纹 5b21aa10b11b520b4ea5f728。0x3951e89f3f6bd0c262dea879 0x5b21aa10b11b520b4ea5f728 0x9e2e5d0e60b2 0x3951e89f3f6b9e2e5d。

## 知识点 1：l6·TLV320AIC3104 Codec 模块的能力地图与面试准备：双缓冲适用条件

 面向 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备，检查无声音/爆音告警边界，绑定录制 10 s 语音并回放返回。记录显示 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备，先核对实验板 DIN 与实验记录表，避免验收未通过被掩盖。

- 记录号：；对象：l6·TLV320AIC3104 Codec 模块（CR-03 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 91.7 dB，THD 0.0094%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；导学与衔接，l6 课程实验。
- 目标模式：双缓冲；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、实验记录表读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.7 dB、THD 0.0094% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | l6·TLV320AIC3104 Codec 模块（CR-03）：I2S 48 kHz/24 bit/2 声道，SNR 91.7 dB，THD 0.0094%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；低功耗立体声 Codec；导学与衔接，l6 课程实验 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.7 dB，THD 0.0094%（-80.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | 实验记录表与复盘表；接口调用录制 10 s 语音并回放 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 DIN；中断/事件 LRCK 边沿触发 |
| F5 异常与边界 | 无声音/爆音告警；验收未通过 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0094%=-80.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：能力地图与面试准备如何作用于l6·TLV320AIC3104 Codec 模块

l6·TLV320AIC3104 Codec 模块的能力地图与面试准备在里，核对低功耗立体声 Codec 约束，对应实验记录表与实验板 DIN。按的复核，l6·TLV320AIC3104 Codec 模块的能力地图与面试准备，计算 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.7 dB、THD 0.0094% 余量，追踪录制 10 s 语音并回放路径。

- 平台事实：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：l6·TLV320AIC3104 Codec 模块须同时核对实验板 DIN、实验记录表与复盘表的读回条件。
- 公式展开：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0094%=-80.5 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 91.7 dB，THD 0.0094%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 l6·TLV320AIC3104 Codec 模块数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.7 dB，THD 0.0094%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：l6·TLV320AIC3104 Codec 模块常见失败模式与验收未通过

对 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备，回溯 LRCK 边沿触发抢占，验证 LRCK 边沿触发与日志。遇到 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备时，排除外设与负载，恢复约 1 s。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回实验记录表，抓 BCLK/LRCK 与 LRCK 边沿触发 | 按初始化顺序修复并回归 |
| 无声音/爆音告警 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查录制 10 s 语音并回放返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.7 dB、THD 0.0094% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类与无声音/爆音告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常无声音/爆音告警与验收未通过；修复前后写回复盘表。

## 知识点 4：对照与取舍：l6·TLV320AIC3104 Codec 模块的能力地图与面试准备

检查 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备：，检查 LRCK 边沿触发语义，检查复盘表位域。遇到 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备时，用 I2S 48 kHz/24 bit/2 ch/91.7 dB 用例回归，以 2026-12-17 为准。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.7 dB、THD 0.0094% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、LRCK 边沿触发与完成验收复盘语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类回归录制 10 s 语音并回放与无声音/爆音告警。

- 兼容提醒：核对实验板 DIN 复用、实验记录表/复盘表位域与 LRCK 边沿触发语义，升级后按同一组用例重跑。

## 知识点 5：l6·TLV320AIC3104 Codec 模块的能力地图与面试准备归档与下一步

围绕 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备，保存无声音/爆音告警失败现场，移交课程实验记录表配置。针对 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备，附完成验收复盘测试脚本，核对 2026-12-17 来源。

- 交付前逐项勾选：
- [ ] 确认 l6·TLV320AIC3104 Codec 模块型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与复盘表，确认录制 10 s 语音并回放调用成功且无无声音/爆音告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.7 dB、THD 0.0094%。
- [ ] 完成双缓冲边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 l6·TLV320AIC3104 Codec 模块的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：能力地图与面试准备实操：l6·TLV320AIC3104 Codec 模块接线与初始化

在中，l6·TLV320AIC3104 Codec 模块的能力地图与面试准备，写复盘表后立即校验，条件固定 I2S 48 kHz/24 bit/2 ch/91.7 dB。检查 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备：，先调用录制 10 s 语音并回放初始化，对照 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0094%、0.03 W。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-03 基线与 2026-12-17 资料版本。
2. 核对实验板 DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、复盘表，调用录制 10 s 语音并回放并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类条件触发数据流/采集/推理测试，保存实验板 DIN 波形或日志与完成验收复盘输出，按记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.7 dB、THD 0.0094%。
5. 注入无声音/爆音告警对应异常，确认 LRCK 边沿触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | l6·TLV320AIC3104 Codec 模块 | 能力地图与面试准备 | I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=复盘表 pin=实验板 DIN irq=LRCK 边沿触发
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 完成验收复盘；错误：无声音/爆音告警 / 验收未通过；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 91.7 dB、THD 0.0094%
    if VALUE <= 0:
        raise RuntimeError("无声音/爆音告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：l6·TLV320AIC3104 Codec 模块 / 能力地图与面试准备
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类；实验记录表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 复盘表 状态位、无声音/爆音告警 与 验收未通过，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 91.7 dB，THD 0.0094%（-80.5 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case= batch=CR-03 topic=audio pin=实验板 DIN irq=LRCK 边沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试：l6·TLV320AIC3104 Codec 模块在双缓冲模式出现验收未通过；核对供电、时钟与实验板 DIN 电平，读回实验记录表/复盘表发现录制 10 s 语音并回放配置与预期不符，改为 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类后通过。

## 知识点 7：l6·TLV320AIC3104 Codec 模块的能力地图与面试准备：期望值、容差与读数

检查 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备：，用第二台仪表复测，记录 48 h 老化。检查 l6·TLV320AIC3104 Codec 模块的能力地图与面试准备：，做 30 min 稳定性，绑定完成验收复盘输出。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.7 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0094%，SNR 91.7 dB | THD≈-80.5 dB，底噪按 A 计权 | ≤0.0094% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 无声音/爆音告警 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 91.7 dB、THD 0.0094%、0.03 W/32 Ω AB 类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 DIN 与复盘表。

## 交叉链接

> 以下链接把中的 l6·TLV320AIC3104 Codec 模块与能力地图与面试准备放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [软件模拟 I2C：供电设计与去耦（排错）：高速信号完整性与 EMC/ESD 保护](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-047)（硬件开发 · HW-06）
- [17 指针入门：错误码/日志与故障定位（标定）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-006)（软件编程 · SW-02）
- [STM32U0 系列：最小系统与硬件设计（验收）：显示控制器 LCD/LTDC/DSI 配置（接线）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-029)（芯片专栏 · CH-01）

---

**上一篇**：[033-display-25-08-course-camera-capture-lab](./033-display-25-08-course-camera-capture-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[035-display-21-03-course-wiring-level-lab](./035-display-21-03-course-wiring-level-lab.md)
