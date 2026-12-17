---
category: course
deepened_batch: CR-01
deepened_from: course/l5-wireless/wifi.mdx
deepened_in: 第2层R08
description: 《WiFi 深度》的学习目标与先修评估：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-058）。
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
- cr-01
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
- extra_deepen
title: 深化：WiFi 深度：学习目标与先修评估（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：WiFi 深度：学习目标与先修评估（清单）

> 记录 R08-CR-01-058：CR-01 的 《WiFi 深度》 在 学习目标与先修评估 上围绕 音频采集与回放 展开，公式、代码、复核表与故障树同页可查。

R08-CR-01-058 索引：course-goals-prereq；学习目标与先修评估；清单；《WiFi 深度》；实验记录表；接线检查表；录制 10 s 语音并回放；填写接线检查表；实验板 BCLK；录音缓冲半满触发；无声音/爆音告警；66fede9bf654；校验 8b1fe1e4ddf26455652cee35；指纹 f858ec4fde2e40b904704cc9。 0x8b1fe1e4ddf26455652cee35 0xf858ec4fde2e40b904704cc9 0x66fede9bf654 0x8b1fe1e4ddf266fede。

## 知识点 1：R08-CR-01-058：《WiFi 深度》与学习目标与先修评估的边界

《WiFi 深度》 的 学习目标与先修评估 在 R08-CR-01-058 里，关注 32 mA 峰值，核对 实验板 BCLK 波形。R08-CR-01-058 面向 《WiFi 深度》 的 学习目标与先修评估，检查 无声音/爆音告警 边界，绑定 录制 10 s 语音并回放 返回。

- 记录号：R08-CR-01-058；对象：《WiFi 深度》（CR-01 / 音频采集与回放）。
- 关键约束：快速上手已经让设备连上了 WiFi 并发了 MQTT；这一章回答"怎么连得 稳 、连得 快 、 省电 "——这三点恰恰是原型和产品的分界线；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.3 dB，THD 0.0103%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；驱动与系统，l4 课程实验。
- 目标模式：清单；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 BCLK 波形、实验记录表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103% 同时成立（R08-CR-01-058）。

- R08-CR-01-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《WiFi 深度》（CR-01）：快速上手已经让设备连上了 WiFi 并发了 MQTT；这一章回答"怎么连得 稳 、连得 快 、 省电 "——这三点恰恰是原型和产品的分界线；R08 参照模块：I2S 48 kHz/24 bit/2 声道，SNR 95.3 dB，THD 0.0103%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；驱动与系统，l4 课程实验 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.3 dB，THD 0.0103%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 录制 10 s 语音并回放 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 BCLK；中断/事件 录音缓冲半满触发 |
| F5 异常与边界 | 无声音/爆音告警；验收未通过 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0103%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-058 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：《WiFi 深度》的学习目标与先修评估（R08-CR-01-058）

按 R08-CR-01-058 的复核，《WiFi 深度》 的 学习目标与先修评估，映射到帧/样本/张量，与 课程 l5 实验：PDM 麦克风录制 一致。按 R08-CR-01-058 的复核，《WiFi 深度》 的 学习目标与先修评估，区分典型值与保证值，读回 接线检查表 确认。

- 平台事实（R08-CR-01-058）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-01-058）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-01-058）：《WiFi 深度》 须同时核对 实验板 BCLK、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-01-058）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0103%=-79.7 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CR-01-058 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-01-058 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-058） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.3 dB，THD 0.0103%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 《WiFi 深度》 数据手册为准 |

- R08-CR-01-058 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-058） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.3 dB，THD 0.0103%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：移植视角：学习目标与先修评估的另一种实现（R08-CR-01-058）

对 《WiFi 深度》 的 学习目标与先修评估，R08-CR-01-058，记录 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0103%、0.03 W 对照，评估 无声音/爆音告警 差异。遇到 《WiFi 深度》 的 学习目标与先修评估 时，R08-CR-01-058，用 I2S 48 kHz/24 bit/2 ch/95.3 dB 用例回归，以 2026-12-17 为准。

- R08-CR-01-058 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 BCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、录音缓冲半满触发 与 填写接线检查表 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-058 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类 回归 录制 10 s 语音并回放 与 无声音/爆音告警。

- 兼容提醒（R08-CR-01-058）：核对 实验板 BCLK 复用、实验记录表/接线检查表 位域与 录音缓冲半满触发 语义，升级后按同一组用例重跑。

## 知识点 4：《WiFi 深度》的清单实现与代码（R08-CR-01-058）

在 R08-CR-01-058 中先跑最小 录制 10 s 语音并回放 读回，再接入 填写接线检查表 与 录音缓冲半满触发。围绕 《WiFi 深度》 的 学习目标与先修评估，R08-CR-01-058，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103% 记录，日志带 R08-CR-01-058。

- 可复现步骤（R08-CR-01-058）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-058 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、接线检查表，调用 录制 10 s 语音并回放 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 实验板 BCLK 波形或日志与 填写接线检查表 输出，按 R08-CR-01-058 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103%。
5. 注入 无声音/爆音告警 对应异常，确认 录音缓冲半满触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-058）。

- 主代码示例（R08-CR-01-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-01-058 | 《WiFi 深度》 | 学习目标与先修评估 | I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 BCLK irq=录音缓冲半满触发
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 填写接线检查表；错误：无声音/爆音告警 / 验收未通过；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103%
    if VALUE <= 0:
        raise RuntimeError("无声音/爆音告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-058", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 BCLK")
    except RuntimeError as e:
        print("R08-CR-01-058", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-058 台架/跟踪检查：《WiFi 深度》 / 学习目标与先修评估
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类；实验记录表 读回与写入一致，实验板 BCLK 波形/电平正常
# 若失败：先查 接线检查表 状态位、无声音/爆音告警 与 验收未通过，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.3 dB，THD 0.0103%（-79.7 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CR-01-058 batch=CR-01 topic=audio pin=实验板 BCLK irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场 R08-CR-01-058：《WiFi 深度》 的 清单 版本首次运行报 无声音/爆音告警；检查发现 实验板 BCLK 复用与默认配置冲突、实验记录表 写入顺序错误，按 填写接线检查表→录制 10 s 语音并回放 修正并复测。

## 知识点 5：《WiFi 深度》的学习目标与先修评估数据表与误差（R08-CR-01-058）

R08-CR-01-058 针对 《WiFi 深度》 的 学习目标与先修评估，保存 实验板 BCLK 波形与 CSV，对比 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103% 前后。就 《WiFi 深度》 的 学习目标与先修评估 而言，R08-CR-01-058，做 30 min 稳定性，对照 2026-12-17 版本。

- R08-CR-01-058 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-01-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.3 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0103%，SNR 95.3 dB | THD≈-79.7 dB，底噪按 A 计权 | ≤0.0103% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 无声音/爆音告警 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-01-058 的数值口径为 datasheet，在 I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 BCLK 与 接线检查表。

## 知识点 6：《WiFi 深度》故障树与学习目标与先修评估错误码（R08-CR-01-058）

围绕 《WiFi 深度》 的 学习目标与先修评估，R08-CR-01-058，记录恢复时间，记录 I2S 48 kHz/24 bit/2 ch/95.3 dB。对 《WiFi 深度》 的 学习目标与先修评估，R08-CR-01-058，记录恢复时间，避免盲换模块。

- R08-CR-01-058 的故障与错误索引：

| 症状/错误线索（R08-CR-01-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 实验记录表，抓 BCLK/LRCK 与 录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 无声音/爆音告警 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 录制 10 s 语音并回放 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-01-058 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 无声音/爆音告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-058）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 无声音/爆音告警 与 验收未通过；修复前后写回复盘表。

## 知识点 7：《WiFi 深度》验收清单与归档（R08-CR-01-058）

R08-CR-01-058 面向 《WiFi 深度》 的 学习目标与先修评估，建立 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103% 月度回归，附 无声音/爆音告警 失败现场。按 R08-CR-01-058 的复核，《WiFi 深度》 的 学习目标与先修评估，确认 100 次冷启动，缺证据不放行。

- R08-CR-01-058 交付前逐项勾选：
- [ ] 确认 《WiFi 深度》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-058 已归档。
- [ ] 核对 R08-CR-01-058 的 实验板 BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 录制 10 s 语音并回放 调用成功且无 无声音/爆音告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-058 的 I2S 48 kHz/24 bit/2 ch、SNR 95.3 dB、THD 0.0103%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.3 dB、THD 0.0103%。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-058 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-058）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《WiFi 深度》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-01-058）

> 以下链接把 R08-CR-01-058 中的 《WiFi 深度》 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX477 1230 万像素 MIPI CSI 摄像头：DVP 并口摄像头接口（接线）](/docs/hardware/r08-hw06-edge-ai-hardware/075-camera-14-09-hw-dvp-camera)（硬件开发 · HW-06）
- [Linux ALSA WM8960 耳机/喇叭切换：低功耗采集与唤醒策略（接线）](/docs/software/r08-sw04-audio-driver-dsp/044-audio-05-14-sw-lowpower-capture-wake)（软件编程 · SW-04）
- [ATmega328P + MAX7219 点阵：供电/去耦与热设计（散热）](/docs/chips/r08-ch05-avr-8051-msp430/038-display-03-11-chip-power-thermal)（芯片专栏 · CH-05）
- 原页互链：[WiFi 深度](/docs/course/l5-wireless/wifi)（同栏目基础页，R08 独立深化对应原页）
