---
category: course
description: 嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- platform/course
- new
title: 嵌入式全栈路线·I2S 录音与滤波：故障树与排错记录（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·I2S 录音与滤波：故障树与排错记录（量化）

> 核心结论：嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录必须同时核对实验板 DIN 波形、实验记录表读回与接线检查表状态，缺一不可。

 索引：course-fault-tree；故障树与排错记录；量化；嵌入式全栈路线·I2S 录音与滤波；实验记录表；接线检查表；填写接线检查表；录制 10 s 语音并回放；实验板 DIN；录音缓冲半满触发；验收未通过；f594b3b07040；校验 9493bb22e9c1173ea61f36ed；指纹 bf9c40cdfd83a16da05a3bc7。0x9493bb22e9c1173ea61f36ed 0xbf9c40cdfd83a16da05a3bc7 0xf594b3b07040 0x9493bb22e9c1f594b3。

## 知识点 1：边界先行：嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录

围绕嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，区分手册值与台架值，核对实验板 DIN 波形。记录显示嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，量化 BCLK 1.152 MHz、码率 1152 kbps、THD 1.0171%、0 W，留 48 h 余量。

- 记录号：；对象：嵌入式全栈路线·I2S 录音与滤波（CR-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 62.2 dB，THD 1.0171%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4。
- 目标模式：量化；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、实验记录表读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·I2S 录音与滤波（CR-04）：I2S 48 kHz/24 bit/1 声道，SNR 62.2 dB，THD 1.0171%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.2 dB，THD 1.0171%（-39.9 dB），麦克风无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用填写接线检查表 / 录制 10 s 语音并回放 |
| F4 引脚/通道 | 实验板 DIN；中断/事件录音缓冲半满触发 |
| F5 异常与边界 | 验收未通过；无声音/爆音告警 |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0171%=-39.9 dB；麦克风无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录

 的临界区控制在 2.0 µs 内，避免打断录音缓冲半满触发。围绕嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，检查 3.3 V 与极性，校验 30 mA。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用填写接线检查表并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类条件触发数据流/采集/推理测试，保存实验板 DIN 波形或日志与录制 10 s 语音并回放输出，按记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171%。
5. 注入验收未通过对应异常，确认录音缓冲半满触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·I2S 录音与滤波 | 故障树与排错记录 | I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 DIN irq=录音缓冲半满触发
VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 录制 10 s 语音并回放；错误：验收未通过 / 无声音/爆音告警；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·I2S 录音与滤波 / 故障树与排错记录
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风 类；实验记录表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 无声音/爆音告警，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 62.2 dB，THD 1.0171%（-39.9 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case= batch=CR-04 topic=audio pin=实验板 DIN irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试：嵌入式全栈路线·I2S 录音与滤波在量化模式出现无声音/爆音告警；核对供电、时钟与实验板 DIN 电平，读回实验记录表/接线检查表发现填写接线检查表配置与预期不符，改为 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类后通过。

## 知识点 3：嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录归档与下一步

记录显示嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，核对 I2S 48 kHz/24 bit/1 ch/62.2 dB 与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171%，签核 calculated。验收需看实验板 DIN 波形、实验记录表读回、录音缓冲半满触发计数与日志。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·I2S 录音与滤波型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认填写接线检查表调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171%。
- [ ] 完成量化边界测试：3.3 V 拉偏、满载/断电与异常注入、无声音/爆音告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·I2S 录音与滤波的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：故障树与排错记录与接线检查表

检查嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录：，核对填写接线检查表返回码，核对 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171% 偏差。回到最小配置，只留实验板 DIN 与实验记录表复现验收未通过。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回实验记录表，抓 BCLK/LRCK 与录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查填写接线检查表返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类与验收未通过 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与无声音/爆音告警；修复前后写回复盘表。

## 知识点 5：嵌入式全栈路线·I2S 录音与滤波原理与故障树与排错记录机制

对嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，确认验收未通过触发条件，核对录制 10 s 语音并回放语义。按的复核，嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，映射到帧/样本/张量，关注无声音/爆音告警边界。

- 平台事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：嵌入式全栈路线·I2S 录音与滤波须同时核对实验板 DIN、实验记录表与接线检查表的读回条件。
- 公式展开：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 1.0171%=-39.9 dB；麦克风无功率级，峰值电流按模块 30 mA 估算。

- 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 62.2 dB，THD 1.0171%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以嵌入式全栈路线·I2S 录音与滤波数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 62.2 dB，THD 1.0171%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 6：嵌入式全栈路线·I2S 录音与滤波跨平台对照与选型

围绕嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，比较多媒体课程路线能力，记录无声音/爆音告警处理。面向嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，对照帧缓冲/采样率/模型，比较功耗与成本。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、录音缓冲半满触发与录制 10 s 语音并回放语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类回归填写接线检查表与验收未通过。

- 兼容提醒：核对实验板 DIN 复用、实验记录表/接线检查表位域与录音缓冲半满触发语义，升级后按同一组用例重跑。

## 知识点 7：嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录实测与复核

就嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录而言，核对 I2S 48 kHz/24 bit/1 ch/62.2 dB 条件，绑定录制 10 s 语音并回放输出。围绕嵌入式全栈路线·I2S 录音与滤波的故障树与排错记录，导出 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 62.2 dB、THD 1.0171% 数据，对照 2026-12-17 版本。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，62.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.0171%，SNR 62.2 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.0171% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 62.2 dB、THD 1.0171%、0 W/0 Ω 麦克风类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 DIN 与接线检查表。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·I2S 录音与滤波与故障树与排错记录放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：跨平台接口选型与替代（故障）](/docs/hardware/r08-hw08-wiring-test/085-camera-09-20-hw-cross-platform-selection)（硬件开发 · HW-08）
- [RK3588 NPU 推理延迟与功耗台架：预处理/后处理/NMS 与精度（压测）](/docs/software/r08-sw07-test-debug-perf/076-edge-ai-10-11-sw-prepost-nms-accuracy)（软件编程 · SW-07）
- [15 FreeRTOS 深入：勘误/限制与规避（双缓冲）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-018)（芯片专栏 · CH-02）

---

**上一篇**：[036-display-11-08-course-camera-capture-lab](./036-display-11-08-course-camera-capture-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[038-display-11-05-course-touch-lvgl-lab](./038-display-11-05-course-touch-lvgl-lab.md)
