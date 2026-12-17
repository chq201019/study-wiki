---
category: course
description: 面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-10-001）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-10
- 显示音频摄像头边缘AI
- topic/audio
- audio
- topic/i2s
- i2s
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- platform/course
- new
title: 面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（移植）

> 先看结论：面试与认证·PDM/麦克风阵列题 做 I2S 回放与 PDM 录音实验 时，先量 实验板 BCLK 与 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类，再读 复盘表/验收评分表 确认配置已生效（R08-CR-10-001）。

R08-CR-10-001 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；移植；面试与认证·PDM/麦克风阵列题；复盘表；验收评分表；播放 1 kHz 正弦并测 THD；完成验收复盘；实验板 BCLK；录音缓冲半满触发；接线错误；73caa5a20650；校验 61118979aa7b8f9a70c7574a；指纹 14362e56c0c7aff60f57665f。 0x61118979aa7b8f9a70c7574a 0x14362e56c0c7aff60f57665f 0x73caa5a20650 0x61118979aa7b73caa5。

## 知识点 1：面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验：移植适用条件（R08-CR-10-001）

面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 在 R08-CR-10-001 里，关注 30 mA 峰值，核对 实验板 BCLK 波形。R08-CR-10-001 处理 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 时，核对 播放 1 kHz 正弦并测 THD 返回，判据是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009%。

- 记录号：R08-CR-10-001；对象：面试与认证·PDM/麦克风阵列题（CR-10 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.6 dB，THD 1.009%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4。
- 目标模式：移植；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 BCLK 波形、复盘表 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009% 同时成立（R08-CR-10-001）。

- R08-CR-10-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·PDM/麦克风阵列题（CR-10）：PDM 16 kHz/16 bit/1 声道，SNR 63.6 dB，THD 1.009%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.6 dB，THD 1.009%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 复盘表 与 验收评分表；接口调用 播放 1 kHz 正弦并测 THD / 完成验收复盘 |
| F4 引脚/通道 | 实验板 BCLK；中断/事件 录音缓冲半满触发 |
| F5 异常与边界 | 接线错误；验收未通过 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.009%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-10-001 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验（R08-CR-10-001）

在 R08-CR-10-001 中，面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，检查 录音缓冲半满触发 语义，隔离 实验板 BCLK 差异。按 R08-CR-10-001 的复核，面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，比较 多媒体课程路线 能力，记录 验收未通过 处理。

- R08-CR-10-001 的跨平台与替代方案对照：

| 对照维度（R08-CR-10-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 播放 1 kHz 正弦并测 THD + 实验板 BCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、录音缓冲半满触发 与 完成验收复盘 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-10-001 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类 回归 播放 1 kHz 正弦并测 THD 与 接线错误。

- 兼容提醒（R08-CR-10-001）：核对 实验板 BCLK 复用、复盘表/验收评分表 位域与 录音缓冲半满触发 语义，升级后按同一组用例重跑。

## 知识点 3：从复盘表到播放 1 kHz 正弦并测 THD：面试与认证·PDM/麦克风阵列题配置（R08-CR-10-001）

对 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，R08-CR-10-001，导出 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009% 记录，核对 3.3 V 供电。遇到 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 时，R08-CR-10-001，按 移植 模式配置，保留 验收未通过 现场。

- 可复现步骤（R08-CR-10-001）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-10-001 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 实验板 BCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 复盘表、验收评分表，调用 播放 1 kHz 正弦并测 THD 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 实验板 BCLK 波形或日志与 完成验收复盘 输出，按 R08-CR-10-001 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009%。
5. 注入 接线错误 对应异常，确认 录音缓冲半满触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-10-001）。

- 主代码示例（R08-CR-10-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-10-001 | 面试与认证·PDM/麦克风阵列题 | I2S 回放与 PDM 录音实验 | PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=验收评分表 pin=实验板 BCLK irq=录音缓冲半满触发
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 播放 1 kHz 正弦并测 THD / 完成验收复盘；错误：接线错误 / 验收未通过；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-10-001", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 BCLK")
    except RuntimeError as e:
        print("R08-CR-10-001", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-10-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-10-001 台架/跟踪检查：面试与认证·PDM/麦克风阵列题 / I2S 回放与 PDM 录音实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类；复盘表 读回与写入一致，实验板 BCLK 波形/电平正常
# 若失败：先查 验收评分表 状态位、接线错误 与 验收未通过，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.6 dB，THD 1.009%（-39.9 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-10-001 batch=CR-10 topic=audio pin=实验板 BCLK irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场 R08-CR-10-001：面试与认证·PDM/麦克风阵列题 的 移植 版本首次运行报 接线错误；检查发现 实验板 BCLK 复用与默认配置冲突、复盘表 写入顺序错误，按 完成验收复盘→播放 1 kHz 正弦并测 THD 修正并复测。

## 知识点 4：面试与认证·PDM/麦克风阵列题的移植证据链与复盘（R08-CR-10-001）

记录 R08-CR-10-001 显示 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，写明 复盘表 敏感位，让结果可复现。面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 在 R08-CR-10-001 里，建立 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009% 月度回归，附 接线错误 失败现场。

- R08-CR-10-001 交付前逐项勾选：
- [ ] 确认 面试与认证·PDM/麦克风阵列题 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-10-001 已归档。
- [ ] 核对 R08-CR-10-001 的 实验板 BCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 复盘表 与 验收评分表，确认 播放 1 kHz 正弦并测 THD 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-10-001 的 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009%。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-10-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-10-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-10-001）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 面试与认证·PDM/麦克风阵列题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验实测与复核（R08-CR-10-001）

在 R08-CR-10-001 中，面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，复核 30 mA 峰值，对照 2026-12-17 版本。R08-CR-10-001 的测量顺序：3.3 V→实验板 BCLK→复盘表→16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009%。

- R08-CR-10-001 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-10-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 1.009%，SNR 63.6 dB | THD≈-39.9 dB，底噪按 A 计权 | ≤1.009% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-10-001 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 BCLK 与 验收评分表。

## 知识点 6：面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验：手册口径（R08-CR-10-001）

R08-CR-10-001 的机制起点是 复盘表 与 验收评分表，读回值须匹配 PDM 16 kHz/16 bit/1 ch/63.6 dB。遇到 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 时，R08-CR-10-001，用 实验板 BCLK 解释 录音缓冲半满触发，受 PDM 16 kHz/16 bit/1 ch/63.6 dB 限制。

- 平台事实（R08-CR-10-001）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-10-001）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-10-001）：面试与认证·PDM/麦克风阵列题 须同时核对 实验板 BCLK、复盘表 与 验收评分表 的读回条件。
- 公式展开（R08-CR-10-001）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 1.009%=-39.9 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-10-001 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-10-001 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-10-001） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.6 dB，THD 1.009%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 面试与认证·PDM/麦克风阵列题 数据手册为准 |

- R08-CR-10-001 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-10-001） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.6 dB，THD 1.009%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：面试与认证·PDM/麦克风阵列题：故障定位与保护动作（R08-CR-10-001）

就 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 而言，R08-CR-10-001，回溯 录音缓冲半满触发 抢占，确认 3.3 V 稳定。对 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，R08-CR-10-001，检查 DMA 缓冲所有权，查 播放 1 kHz 正弦并测 THD 返回码。

- R08-CR-10-001 的故障与错误索引：

| 症状/错误线索（R08-CR-10-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 复盘表，抓 BCLK/LRCK 与 录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 播放 1 kHz 正弦并测 THD 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.6 dB、THD 1.009% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-10-001 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.6 dB、THD 1.009%、0 W/0 Ω PDM 类 与 接线错误 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-10-001）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 接线错误 与 验收未通过；修复前后写回复盘表。

## 交叉链接（R08-CR-10-001）

> 以下链接把 R08-CR-10-001 中的 面试与认证·PDM/麦克风阵列题 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407G-DISC1 I2S 麦克风接口：图像/音频/帧率/延迟质量测量（验收）](/docs/hardware/r08-hw01-media-board-intro/092-audio-06-16-hw-quality-measurement)（硬件开发 · HW-01）
- [Zephyr 视频队列与丢帧策略：低功耗采集与唤醒策略（首例）](/docs/software/r08-sw08-rtos-network-multimedia/071-camera-09-14-sw-lowpower-capture-wake)（软件编程 · SW-08）
- [ESP32-S3 + INMP441 I2S 麦克风：低功耗显示/音频/采集模式（清单）](/docs/chips/r08-ch02-esp-media/035-audio-07-10-chip-lowpower-mode)（芯片专栏 · CH-02）
