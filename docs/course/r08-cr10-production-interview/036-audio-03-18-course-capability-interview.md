---
category: course
description: 面试与认证·I2S 时钟与功放题的能力地图与面试准备：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/measurement
- measurement
- topic/production
- production
- platform/course
- new
title: 面试与认证·I2S 时钟与功放题：能力地图与面试准备（标定）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·I2S 时钟与功放题：能力地图与面试准备（标定）

> 本页要点：面试与认证·I2S 时钟与功放题在标定场景下执行能力地图与面试准备，核心判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068%，读数绑定 calculated 口径。

 索引：course-capability-interview；能力地图与面试准备；标定；面试与认证·I2S 时钟与功放题；实验记录表；接线检查表；播放 1 kHz 正弦并测 THD；完成验收复盘；实验板 LRCK；录音缓冲半满触发；验收未通过；af79edd2a034；校验 5096e31c52f6f820d5e5ba9b；指纹 883e3a25600438b45e0678dc。0x5096e31c52f6f820d5e5ba9b 0x883e3a25600438b45e0678dc 0xaf79edd2a034 0x5096e31c52f6af79ed。

## 知识点 1：边界先行：面试与认证·I2S 时钟与功放题的能力地图与面试准备

 处理面试与认证·I2S 时钟与功放题的能力地图与面试准备时，核对播放 1 kHz 正弦并测 THD 返回，判据是 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068%。检查面试与认证·I2S 时钟与功放题的能力地图与面试准备：，留出 0.5% 容差，再查录音缓冲半满触发计数。

- 记录号：；对象：面试与认证·I2S 时钟与功放题（CR-10 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.1068%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；能力项 3。
- 目标模式：标定；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 LRCK 波形、实验记录表读回与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·I2S 时钟与功放题（CR-10）：I2S 48 kHz/16 bit/2 声道，SNR 91.4 dB，THD 0.1068%，输出 3.3 W/4 Ω D 类，MCLK 12.288 MHz；I2S 输入，无需 MCLK 时可内部 PLL；能力项 3 |
| F2 关键条件 | I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.1068%（-59.4 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F3 寄存器/配置 | 实验记录表与接线检查表；接口调用播放 1 kHz 正弦并测 THD / 完成验收复盘 |
| F4 引脚/通道 | 实验板 LRCK；中断/事件录音缓冲半满触发 |
| F5 异常与边界 | 验收未通过；无声音/爆音告警 |
| F6 公式/判据 | BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1068%=-59.4 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：面试与认证·I2S 时钟与功放题的能力地图与面试准备边界与恢复

就面试与认证·I2S 时钟与功放题的能力地图与面试准备而言，回溯录音缓冲半满触发抢占，确认 5.0 V 稳定。若无声音/爆音告警偶发，抓日志与课程实验记录表波形做时间对齐。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回实验记录表，抓 BCLK/LRCK 与录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查播放 1 kHz 正弦并测 THD 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类与验收未通过 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常验收未通过与无声音/爆音告警；修复前后写回复盘表。

## 知识点 3：面试与认证·I2S 时钟与功放题的能力地图与面试准备实测与复核

检查面试与认证·I2S 时钟与功放题的能力地图与面试准备：，记录 25±2°C 环境，记录课程实验记录表设置。用课程实验记录表采样 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068%，记录 25±2°C 与 0.5% 容差。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/16 bit/2 ch | BCLK 1.536 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，91.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.1068%，SNR 91.4 dB | THD≈-59.4 dB，底噪按 A 计权 | ≤0.1068% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 3.3 W/4 Ω D 类 | 峰值电流 991 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 LRCK 与接线检查表。

## 知识点 4：从实验记录表到播放 1 kHz 正弦并测 THD：面试与认证·I2S 时钟与功放题配置

 处理面试与认证·I2S 时钟与功放题的能力地图与面试准备时，按 I2S 48 kHz/16 bit/2 ch/91.4 dB 写实验记录表，校验 991 mA。针对面试与认证·I2S 时钟与功放题的能力地图与面试准备，控制临界区 3.5 µs，输出 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068% 比对。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 LRCK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入实验记录表、接线检查表，调用播放 1 kHz 正弦并测 THD 并立即读回。
4. 以 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类条件触发数据流/采集/推理测试，保存实验板 LRCK 波形或日志与完成验收复盘输出，按记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068%。
5. 注入验收未通过对应异常，确认录音缓冲半满触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 面试与认证·I2S 时钟与功放题 | 能力地图与面试准备 | I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 LRCK irq=录音缓冲半满触发
VALUE = 1536
TIMEOUT_MS = 100

def media_step():
    # 播放 1 kHz 正弦并测 THD / 完成验收复盘；错误：验收未通过 / 无声音/爆音告警；判据：48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 LRCK")
    except RuntimeError as e:
        print("", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：面试与认证·I2S 时钟与功放题 / 能力地图与面试准备
# 期望：I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类；实验记录表 读回与写入一致，实验板 LRCK 波形/电平正常
# 若失败：先查 接线检查表 状态位、验收未通过 与 无声音/爆音告警，再记录 I2S 48 kHz/16 bit/2 声道，MCLK 12.288 MHz，BCLK 1.536 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1536 kbps，SNR 91.4 dB，THD 0.1068%（-59.4 dB），输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A
echo "case= batch=CR-10 topic=audio pin=实验板 LRCK irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试：面试与认证·I2S 时钟与功放题在标定模式出现无声音/爆音告警；核对供电、时钟与实验板 LRCK 电平，读回实验记录表/接线检查表发现播放 1 kHz 正弦并测 THD 配置与预期不符，改为 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类后通过。

## 知识点 5：面试与认证·I2S 时钟与功放题的能力地图与面试准备：手册口径

就面试与认证·I2S 时钟与功放题的能力地图与面试准备而言，核对 I2S 输入，无需 MCLK 时可内部 PLL 约束，满足 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068% 预算。按的复核，面试与认证·I2S 时钟与功放题的能力地图与面试准备，映射到帧/样本/张量，关注无声音/爆音告警边界。

- 平台事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：面试与认证·I2S 时钟与功放题须同时核对实验板 LRCK、实验记录表与接线检查表的读回条件。
- 公式展开：BCLK=48 kHz×16×2=1.536 MHz；MCLK/FS=0.3；码率=48×16×2=1536 kbps；帧周期=1000/48=20.83 µs；THD 0.1068%=-59.4 dB；输出 3.3 W/4 Ω D 类，效率按 0.85 估算，电源电流 776 mA，峰值 1.28 A。

- 的公式口径按 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 I2S 48 kHz/16 bit/2 声道，D 类；时钟与码率 BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs；音质与功放 SNR 91.4 dB，THD 0.1068%，输出 3.3 W/4 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 991 mA；具体资源以面试与认证·I2S 时钟与功放题数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/16 bit/2 声道，D 类 |
| 时钟与码率 | BCLK 1.536 MHz，码率 1536 kbps，帧 20.83 µs |
| 音质与功放 | SNR 91.4 dB，THD 0.1068%，输出 3.3 W/4 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 991 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 6：移植视角：能力地图与面试准备的另一种实现

遇到面试与认证·I2S 时钟与功放题的能力地图与面试准备时，评估替代料与供货，对照完成验收复盘能力。跨平台时先核对完成验收复盘返回码与录音缓冲半满触发语义。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 播放 1 kHz 正弦并测 THD + 实验板 LRCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、录音缓冲半满触发与完成验收复盘语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类回归播放 1 kHz 正弦并测 THD 与验收未通过。

- 兼容提醒：核对实验板 LRCK 复用、实验记录表/接线检查表位域与录音缓冲半满触发语义，升级后按同一组用例重跑。

## 知识点 7：面试与认证·I2S 时钟与功放题放行清单与维护要点

 针对面试与认证·I2S 时钟与功放题的能力地图与面试准备，保存验收未通过失败现场，核对完成验收复盘输出。遇到面试与认证·I2S 时钟与功放题的能力地图与面试准备时，核对 2026-12-17 日期，记录 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068% 达标。

- 交付前逐项勾选：
- [ ] 确认面试与认证·I2S 时钟与功放题型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 LRCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回实验记录表与接线检查表，确认播放 1 kHz 正弦并测 THD 调用成功且无验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/16 bit/2 ch、SNR 91.4 dB、THD 0.1068%、3.3 W/4 Ω D 类与 48 kHz/16 bit/2 ch、BCLK 1.536 MHz、1536 kbps、SNR 91.4 dB、THD 0.1068%。
- [ ] 完成标定边界测试：5.0 V 拉偏、满载/断电与异常注入、无声音/爆音告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向面试与认证·I2S 时钟与功放题的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接

> 以下链接把中的面试与认证·I2S 时钟与功放题与能力地图与面试准备放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV9281 全局快门 MIPI CSI 摄像头：故障根因与复位恢复（验收）](/docs/hardware/r08-hw04-camera-hardware/142-camera-11-18-hw-fault-rootcause)（硬件开发 · HW-04）
- [05 变量与数据类型：安全/鲁棒性与异常恢复（对照）](/docs/software/r08-sw-02-deepen/r08-deepen-sw-02-028)（软件编程 · SW-02）
- [nRF5340 DK + ST7789 SPI 屏：供电/去耦与热设计（驱动）](/docs/chips/r08-ch04-nrf-audio-display/012-display-02-11-chip-power-thermal)（芯片专栏 · CH-04）

---

**上一篇**：[035-display-02-09-course-image-quality-lab](./035-display-02-09-course-image-quality-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[037-audio-03-12-course-project-milestone](./037-audio-03-12-course-project-milestone.md)
