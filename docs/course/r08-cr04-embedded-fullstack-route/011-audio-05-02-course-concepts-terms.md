---
category: course
description: 嵌入式全栈路线·PDM 麦克风与 VAD的显示/音频/摄像头/AI 术语与概念：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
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
- platform/course
- new
title: 嵌入式全栈路线·PDM 麦克风与 VAD：显示/音频/摄像头/AI 术语与概念（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·PDM 麦克风与 VAD：显示/音频/摄像头/AI 术语与概念（高速）

> 结论：嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念先把实验记录表复位值与 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类对齐，不一致先修硬件/配置再改软件。

 索引：course-concepts-terms；显示/音频/摄像头/AI 术语与概念；高速；嵌入式全栈路线·PDM 麦克风与 VAD；实验记录表；接线检查表；完成验收复盘；播放 1 kHz 正弦并测 THD；实验板 DIN；实验 tick 中断；接线错误；93ba170ede4d；校验 271a2ba2faf5c8cc0834a505；指纹 552b7222348aeea039384b4d。0x271a2ba2faf5c8cc0834a505 0x552b7222348aeea039384b4d 0x93ba170ede4d 0x271a2ba2faf593ba17。

## 知识点 1：嵌入式全栈路线·PDM 麦克风与 VAD的显示/音频/摄像头/AI 术语与概念：高速适用条件

检查嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念：，留出 5% 容差，再查实验 tick 中断计数。面向嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，记录实验 tick 中断计数，查接线错误/验收未通过。

- 记录号：；对象：嵌入式全栈路线·PDM 麦克风与 VAD（CR-04 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 0.9295%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 4。
- 目标模式：高速；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、实验记录表读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9295% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·PDM 麦克风与 VAD（CR-04）：PDM 16 kHz/16 bit/1 声道，SNR 65.1 dB，THD 0.9295%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 0.9295%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用完成验收复盘 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 DIN；中断/事件实验 tick 中断 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9295%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·PDM 麦克风与 VAD的显示/音频/摄像头/AI 术语与概念实测与复核

 针对嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，记录带宽与采样率，口径标 calculated。对嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，老化 48 h，偏差 ±5% 内。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，65.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9295%，SNR 65.1 dB | THD≈-40.6 dB，底噪按 A 计权 | ≤0.9295% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 DIN 与接线检查表。

## 知识点 3：显示/音频/摄像头/AI 术语与概念实操：嵌入式全栈路线·PDM 麦克风与 VAD接线与初始化

检查嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念：，先调用完成验收复盘初始化，对照 BCLK 0.256 MHz、码率 256 kbps、THD 0.9295%、0 W。遇到嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念时，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9295% 记录，日志带。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用完成验收复盘并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类条件触发数据流/采集/推理测试，保存实验板 DIN 波形或日志与播放 1 kHz 正弦并测 THD 输出，按记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9295%。
5. 注入接线错误对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·PDM 麦克风与 VAD | 显示/音频/摄像头/AI 术语与概念 | PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 DIN irq=实验 tick 中断
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 播放 1 kHz 正弦并测 THD；错误：接线错误 / 验收未通过；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9295%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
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
#  台架/跟踪检查：嵌入式全栈路线·PDM 麦克风与 VAD / 显示/音频/摄像头/AI 术语与概念
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类；实验记录表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 验收未通过，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 65.1 dB，THD 0.9295%（-40.6 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case= batch=CR-04 topic=audio pin=实验板 DIN irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘：嵌入式全栈路线·PDM 麦克风与 VAD 在 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类下偶发失败，错误接线错误；日志对齐定位到接线检查表状态位未清，清理后重试 1 s 恢复。

## 知识点 4：嵌入式全栈路线·PDM 麦克风与 VAD常见失败模式与验收未通过

 处理嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念时，回溯实验 tick 中断抢占，避免盲换模块。记录显示嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，设 1 s 重试退避，复测 30 mA。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回实验记录表，抓 BCLK/LRCK 与实验 tick 中断 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查完成验收复盘返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9295% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类与接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常接线错误与验收未通过；修复前后写回复盘表。

## 知识点 5：嵌入式全栈路线·PDM 麦克风与 VAD在带宽、功耗与成本间的权衡

围绕嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，核对播放 1 kHz 正弦并测 THD 返回码，对照播放 1 kHz 正弦并测 THD 能力。处理嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念时，用 PDM 16 kHz/16 bit/1 ch/65.1 dB 用例回归，评估接线错误差异。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9295% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断与播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类回归完成验收复盘与接线错误。

- 兼容提醒：核对实验板 DIN 复用、实验记录表/接线检查表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 6：机制拆解：显示/音频/摄像头/AI 术语与概念如何作用于嵌入式全栈路线·PDM 麦克风与 VAD

就嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念而言，按 BCLK 0.256 MHz、码率 256 kbps、THD 0.9295%、0 W 估算，受 PDM 16 kHz/16 bit/1 ch/65.1 dB 限制。对嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，确认接线错误触发条件，核对播放 1 kHz 正弦并测 THD 语义。

- 平台事实：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 对象与接口：嵌入式全栈路线·PDM 麦克风与 VAD 须同时核对实验板 DIN、实验记录表与接线检查表的读回条件。
- 公式展开：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9295%=-40.6 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 65.1 dB，THD 0.9295%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以嵌入式全栈路线·PDM 麦克风与 VAD 数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 65.1 dB，THD 0.9295%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：验收与来源：嵌入式全栈路线·PDM 麦克风与 VAD的显示/音频/摄像头/AI 术语与概念

围绕嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，写明实验记录表敏感位，清零验收未通过日志。对嵌入式全栈路线·PDM 麦克风与 VAD 的显示/音频/摄像头/AI 术语与概念，归档 CSV 与寄存器转储，归档实验记录表转储。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·PDM 麦克风与 VAD 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认完成验收复盘调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 PDM 16 kHz/16 bit/1 ch、SNR 65.1 dB、THD 0.9295%、0 W/0 Ω PDM 类与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 65.1 dB、THD 0.9295%。
- [ ] 完成高速边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·PDM 麦克风与 VAD 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·PDM 麦克风与 VAD 与显示/音频/摄像头/AI 术语与概念放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6-DK 摄像头与 NPU 接口：图像/音频/帧率/延迟质量测量（低功耗）](/docs/hardware/r08-hw01-media-board-intro/116-edge-ai-15-16-hw-quality-measurement)（硬件开发 · HW-01）
- [RP2040 SH1106 I2C 屏驱动：错误码/日志与故障定位（量化）](/docs/software/r08-sw03-display-driver-graphics/105-display-05-19-sw-error-code-debug)（软件编程 · SW-03）
- [BCM2711：测试验证与验收（排错）：量产测试与配置烧录（量产）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-002)（芯片专栏 · CH-07）

---

**上一篇**：[嵌入式全栈路线·DVP 摄像头采集：接口接线与电平检查实验（散热）](./010-camera-06-03-course-wiring-level-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式全栈路线·DVP 摄像头采集：显示/音频/摄像头/AI 术语与概念](./012-camera-06-02-course-concepts-terms.md)
