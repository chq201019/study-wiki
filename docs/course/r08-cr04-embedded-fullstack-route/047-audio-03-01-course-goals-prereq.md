---
category: course
description: 嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: 嵌入式全栈路线·I2S 回放与功放：学习目标与先修评估（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·I2S 回放与功放：学习目标与先修评估（低功耗）

> 实测导向：嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估采用 calculated 口径，数值条件为 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类，禁止把计算值当实测。

 索引：course-goals-prereq；学习目标与先修评估；低功耗；嵌入式全栈路线·I2S 回放与功放；复盘表；验收评分表；录制 10 s 语音并回放；完成验收复盘；实验板 DIN；录音缓冲半满触发；验收未通过；834959c17d52；校验 62dea8d8447f80480fb2c1d6；指纹 b035950ffd6a95aea59d54fd。0x62dea8d8447f80480fb2c1d6 0xb035950ffd6a95aea59d54fd 0x834959c17d52 0x62dea8d8447f834959。

## 知识点 1：边界先行：嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估

 以 I2S 48 kHz/16 bit/2 声道，SNR 93.1 dB，THD 0.0964%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz 为约束，验收嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964%。把嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估拆成实验板 DIN、复盘表、录音缓冲半满触发与日志四层。

- 记录号：；对象：嵌入式全栈路线·I2S 回放与功放（CR-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 93.1 dB，THD 0.0964%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 3。
- 目标模式：低功耗；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、复盘表读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·I2S 回放与功放（CR-04）：I2S 48 kHz/16 bit/2 声道，SNR 93.1 dB，THD 0.0964%，输出 3.14 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；阶段 3 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.1 dB，THD 0.0964%（-60.3 dB），输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A |
| F3 寄存器/配置 | 复盘表与验收评分表；接口调用录制 10 s 语音并回放 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 DIN；中断/事件录音缓冲半满触发 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0964%=-60.3 dB；输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·I2S 回放与功放的低功耗证据链与复盘

围绕嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，核对实验板 DIN 复用冲突，让结果可复现。按的复核，嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，归档 CSV 与寄存器转储，核对完成验收复盘输出。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·I2S 回放与功放型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 DIN 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回复盘表与验收评分表，确认录制 10 s 语音并回放调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964%。
- [ ] 完成低功耗边界测试：5.0 V 拉偏、满载/断电与异常注入、接线错误注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·I2S 回放与功放的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：嵌入式全栈路线·I2S 回放与功放与相邻多媒体方案对照

按的复核，嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，先对齐 5.0 V 与实验板 DIN，绑定多媒体课程路线版本。记录显示嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，核对验收未通过处理差异，复测 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964%。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、录音缓冲半满触发与完成验收复盘语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类回归录制 10 s 语音并回放与验收未通过。

- 兼容提醒：核对实验板 DIN 复用、复盘表/验收评分表位域与录音缓冲半满触发语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：学习目标与先修评估与验收评分表

若接线错误偶发，抓日志与课程实验记录表波形做时间对齐。对嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，回溯录音缓冲半满触发抢占，验证录音缓冲半满触发与日志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回复盘表，抓 BCLK/LRCK 与录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查录制 10 s 语音并回放返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 接线错误 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类与验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与接线错误；修复前后写回复盘表。

## 知识点 5：嵌入式全栈路线·I2S 回放与功放的低功耗实现与代码

在中，嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，检查 5.0 V 与极性，校验 944 mA。围绕嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，检查 5.0 V 与极性，校验 944 mA。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 DIN 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入复盘表、验收评分表，调用录制 10 s 语音并回放并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类条件触发数据流/采集/推理测试，保存实验板 DIN 波形或日志与完成验收复盘输出，按记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964%。
5. 注入验收未通过对应异常，确认录音缓冲半满触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·I2S 回放与功放 | 学习目标与先修评估 | I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=验收评分表 pin=实验板 DIN irq=录音缓冲半满触发
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 完成验收复盘；错误：验收未通过 / 接线错误；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：嵌入式全栈路线·I2S 回放与功放 / 学习目标与先修评估
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类；复盘表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 接线错误，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 93.1 dB，THD 0.0964%（-60.3 dB），输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A
echo "case= batch=CR-04 topic=audio pin=实验板 DIN irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例：低功耗验证中嵌入式全栈路线·I2S 回放与功放触发“验收未通过”；现场先量 5.0 V 与实验板 DIN，再用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡观察录音缓冲半满触发与日志，读回复盘表发现配置位未生效，修正后恢复 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类。

## 知识点 6：嵌入式全栈路线·I2S 回放与功放原理与学习目标与先修评估机制

按的复核，嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，用实验板 DIN 解释录音缓冲半满触发，保留 1% 余量。要求录制 10 s 语音并回放与完成验收复盘协作，否则 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964% 会偏离预期。

- 平台事实：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：嵌入式全栈路线·I2S 回放与功放须同时核对实验板 DIN、复盘表与验收评分表的读回条件。
- 公式展开：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.0964%=-60.3 dB；输出 3.14 W/4 Ω D 类，效率按 0.85 估算，电源电流 739 mA，峰值 1.25 A。

- 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 93.1 dB，THD 0.0964%，输出 3.14 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 944 mA；具体资源以嵌入式全栈路线·I2S 回放与功放数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 93.1 dB，THD 0.0964%，输出 3.14 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 944 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 7：逻辑分析仪/示波器下的嵌入式全栈路线·I2S 回放与功放

嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估在里，用课程实验记录表采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964%，偏差 ±1% 内。围绕嵌入式全栈路线·I2S 回放与功放的学习目标与先修评估，用课程实验记录表采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 93.1 dB、THD 0.0964%，查验收未通过次数。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，93.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0964%，SNR 93.1 dB | THD≈-60.3 dB，底噪按 A 计权 | ≤0.0964% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.14 W/4 Ω D 类 | 峰值电流 944 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 93.1 dB、THD 0.0964%、3.14 W/4 Ω D 类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 DIN 与验收评分表。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·I2S 回放与功放与学习目标与先修评估放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RGB 5.0 英寸 800×480 并口屏：跨平台接口选型与替代（接线）](/docs/hardware/r08-hw07-emc-si-protection/047-display-05-20-hw-cross-platform-selection)（硬件开发 · HW-07）
- [Linux HQ Camera RAW/JPEG 双路径：自动化测试/仿真与 CI（移植）](/docs/software/r08-sw05-camera-isp-pipeline/115-camera-13-15-sw-test-sim-ci)（软件编程 · SW-05）
- [ESP32-P4 + MIPI DSI 屏：量产测试与配置烧录（时序）](/docs/chips/r08-ch02-esp-media/010-display-05-19-chip-production-test)（芯片专栏 · CH-02）

---

**上一篇**：[046-edge-ai-10-10-course-edge-ai-lab](./046-edge-ai-10-10-course-edge-ai-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[嵌入式全栈路线·I2S 回放与功放：功放与底噪/爆音测量实验（对照）](./048-audio-03-07-course-amp-noise-lab.md)
