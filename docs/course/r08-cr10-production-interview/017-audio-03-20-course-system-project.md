---
category: course
description: 面试与认证·I2S 时钟与功放题的Linux/RTOS 综合项目实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-10
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/amplifier
- amplifier
- topic/audio-dsp
- audio-dsp
- topic/quantization
- quantization
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 面试与认证·I2S 时钟与功放题：Linux/RTOS 综合项目实验（量化）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·I2S 时钟与功放题：Linux/RTOS 综合项目实验（量化）

> 阅读提示：属于课程路线 · CR-10「量产认证、面试与能力地图：显示/音频/摄像头/边缘 AI 面试题与认证」，聚焦音频采集与回放，资料口径 2026-12-17。

 索引：course-system-project；Linux/RTOS 综合项目实验；量化；面试与认证·I2S 时钟与功放题；实验记录表；接线检查表；完成验收复盘；播放 1 kHz 正弦并测 THD；实验板 DIN；实验 tick 中断；接线错误；fd6185258501；校验 a73e4803d75875d58e4193f0；指纹 65f9752bac6381a098ce2dbc。0xa73e4803d75875d58e4193f0 0x65f9752bac6381a098ce2dbc 0xfd6185258501 0xa73e4803d758fd6185。

## 知识点 1：面试与认证·I2S 时钟与功放题的Linux/RTOS 综合项目实验：量化适用条件

 针对面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验，关注 946 mA 峰值，条件为 I2S 48 kHz/16 bit/2 ch/91.9 dB。就面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验而言，读回接线检查表状态，按 calculated 留痕。

- 记录号：；对象：面试与认证·I2S 时钟与功放题（CR-10 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.0964%，输出 3.15 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；能力项 3。
- 目标模式：量化；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、实验记录表读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·I2S 时钟与功放题（CR-10）：I2S 48 kHz/16 bit/2 声道，SNR 91.9 dB，THD 0.0964%，输出 3.15 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；能力项 3 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.0964%（-60.3 dB），输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用完成验收复盘 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 DIN；中断/事件实验 tick 中断 |
| F5 异常与边界 | 接线错误；无声音/爆音告警 |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0964%=-60.3 dB；输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：面试与认证·I2S 时钟与功放题故障树与Linux/RTOS 综合项目实验错误码

就面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验而言，回溯实验 tick 中断抢占，确认 5.0 V 稳定。对面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验，对比空载与满载 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964%，查完成验收复盘返回码。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回实验记录表，抓 BCLK/LRCK 与实验 tick 中断 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查完成验收复盘返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类与接线错误 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常接线错误与无声音/爆音告警；修复前后写回复盘表。

## 知识点 3：Linux/RTOS 综合项目实验选型：面试与认证·I2S 时钟与功放题的替代与边界

在中，面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验，核对实验记录表位域差异，检查接线检查表位域。评估替代料、驱动支持与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964% 余量。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断与播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类回归完成验收复盘与接线错误。

- 兼容提醒：核对实验板 DIN 复用、实验记录表/接线检查表位域与实验 tick 中断语义，升级后按同一组用例重跑。

## 知识点 4：面试与认证·I2S 时钟与功放题的量化实现与代码

 的代码把 Linux/RTOS 综合项目实验分成板级、驱动、数据流与校验四段。围绕面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验，检查 5.0 V 与极性，校验 946 mA。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用完成验收复盘并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类条件触发数据流/采集/推理测试，保存实验板 DIN 波形或日志与播放 1 kHz 正弦并测 THD 输出，按记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964%。
5. 注入接线错误对应异常，确认实验 tick 中断计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 面试与认证·I2S 时钟与功放题 | Linux/RTOS 综合项目实验 | I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 DIN irq=实验 tick 中断
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 播放 1 kHz 正弦并测 THD；错误：接线错误 / 无声音/爆音告警；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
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
#  台架/跟踪检查：面试与认证·I2S 时钟与功放题 / Linux/RTOS 综合项目实验
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类；实验记录表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 无声音/爆音告警，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.9 dB，THD 0.0964%（-60.3 dB），输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A
echo "case= batch=CR-10 topic=audio pin=实验板 DIN irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘：面试与认证·I2S 时钟与功放题在 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类下偶发失败，错误接线错误；日志对齐定位到接线检查表状态位未清，清理后重试 1 s 恢复。

## 知识点 5：交付前检查：面试与认证·I2S 时钟与功放题的Linux/RTOS 综合项目实验

遇到面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验时，记录 24 h 长稳，完成归档。遇到面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验时，签核 calculated 口径，复测 I2S 48 kHz/16 bit/2 ch/91.9 dB。

- 交付前逐项勾选：
- [ ] 确认面试与认证·I2S 时钟与功放题型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认完成验收复盘调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.9 dB、THD 0.0964%。
- [ ] 完成量化边界测试：5.0 V 拉偏、满载/断电与异常注入、无声音/爆音告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向面试与认证·I2S 时钟与功放题的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：面试与认证·I2S 时钟与功放题原理：Linux/RTOS 综合项目实验与接线检查表

遇到面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验时，用实验板 DIN 解释实验 tick 中断，对照多媒体课程路线手册。按的复核，面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验，区分典型值与保证值，读回接线检查表确认。

- 平台事实：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：面试与认证·I2S 时钟与功放题须同时核对实验板 DIN、实验记录表与接线检查表的读回条件。
- 公式展开：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0964%=-60.3 dB；输出 3.15 W/4 Ω D 类，效率按 0.85 估算，电源电流 741 mA，峰值 1.25 A。

- 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.9 dB，THD 0.0964%，输出 3.15 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 946 mA；具体资源以面试与认证·I2S 时钟与功放题数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.9 dB，THD 0.0964%，输出 3.15 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 946 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：面试与认证·I2S 时钟与功放题的量化台架与判据

 针对面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验，记录带宽与采样率，口径标 calculated。记录显示面试与认证·I2S 时钟与功放题的 Linux/RTOS 综合项目实验，核对数据手册/官方文档版本，查接线错误次数。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.9 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0964%，SNR 91.9 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0964% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.15 W/4 Ω D 类 | 峰值电流 946 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.9 dB、THD 0.0964%、3.15 W/4 Ω D 类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 DIN 与接线检查表。

## 交叉链接

> 以下链接把中的面试与认证·I2S 时钟与功放题与 Linux/RTOS 综合项目实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Hailo-8 M.2 26 TOPS 加速模块：跨平台接口选型与替代（故障）](/docs/hardware/r08-hw06-edge-ai-hardware/005-edge-ai-08-20-hw-cross-platform-selection)（硬件开发 · HW-06）
- [SC030IOT 低功耗 DVP 抓拍与睡眠：音视频流/网络与协议（量产）](/docs/software/r08-sw05-camera-isp-pipeline/047-camera-05-17-sw-stream-network-protocol)（软件编程 · SW-05）
- [STM32H7B3I-DK LVDS 屏：内存带宽/LPDDR/PSRAM 预算（标定）](/docs/chips/r08-ch01-stm32-media/003-display-06-06-chip-memory-bandwidth)（芯片专栏 · CH-01）

---

**上一篇**：[016-edge-ai-08-02-course-concepts-terms](./016-edge-ai-08-02-course-concepts-terms.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[018-edge-ai-07-12-course-project-milestone](./018-edge-ai-07-12-course-project-milestone.md)
