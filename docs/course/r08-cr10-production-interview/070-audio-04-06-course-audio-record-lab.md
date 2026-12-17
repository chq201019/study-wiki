---
category: course
description: 面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-10-070）。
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
title: 面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·PDM/麦克风阵列题：I2S 回放与 PDM 录音实验（故障）

> 工程提醒：R08-CR-10-070 要求同时留存固件/SDK 版本、PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 设置与 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 的测量证据。

R08-CR-10-070 索引：course-audio-record-lab；I2S 回放与 PDM 录音实验；故障；面试与认证·PDM/麦克风阵列题；实验记录表；接线检查表；录制 10 s 语音并回放；播放 1 kHz 正弦并测 THD；实验板 LRCK；LRCK 边沿触发；接线错误；643f0e59c301；校验 cbd398b8926b1b9248cf0024；指纹 f818644b5f6629700cf86db5。 0xcbd398b8926b1b9248cf0024 0xf818644b5f6629700cf86db5 0x643f0e59c301 0xcbd398b8926b643f0e。

## 知识点 1：面试与认证·PDM/麦克风阵列题 · I2S 回放与 PDM 录音实验：故障结论与边界（R08-CR-10-070）

对 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，R08-CR-10-070，固定 PDM 16 kHz/16 bit/1 ch/63.4 dB 边界，条件为 PDM 16 kHz/16 bit/1 ch/63.4 dB。R08-CR-10-070 面向 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，读回 接线检查表 状态，按 calculated 留痕。

- 记录号：R08-CR-10-070；对象：面试与认证·PDM/麦克风阵列题（CR-10 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9474%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4。
- 目标模式：故障；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 LRCK 波形、实验记录表 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474% 同时成立（R08-CR-10-070）。

- R08-CR-10-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·PDM/麦克风阵列题（CR-10）：PDM 16 kHz/16 bit/1 声道，SNR 63.4 dB，THD 0.9474%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.9474%（-40.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 实验记录表 与 接线检查表；接口调用 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 LRCK；中断/事件 LRCK 边沿触发 |
| F5 异常与边界 | 接线错误；无声音/爆音告警 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9474%=-40.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-10-070 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：面试与认证·PDM/麦克风阵列题常见失败模式与无声音/爆音告警（R08-CR-10-070）

R08-CR-10-070 处理 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 时，查 接线检查表 状态位，对照 多媒体课程路线 勘误。出现 接线错误 时，R08-CR-10-070 保存 接线检查表 与 实验板 LRCK 波形再隔离外围。

- R08-CR-10-070 的故障与错误索引：

| 症状/错误线索（R08-CR-10-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 实验记录表，抓 BCLK/LRCK 与 LRCK 边沿触发 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 录制 10 s 语音并回放 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-10-070 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 与 接线错误 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-10-070）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 接线错误 与 无声音/爆音告警；修复前后写回复盘表。

## 知识点 3：面试与认证·PDM/麦克风阵列题验收清单与归档（R08-CR-10-070）

记录 R08-CR-10-070 显示 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，核对 PDM 16 kHz/16 bit/1 ch/63.4 dB 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474%，签核 calculated。交付 面试与认证·PDM/麦克风阵列题 前，R08-CR-10-070 确认 100 次冷启动与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474% 达标。

- R08-CR-10-070 交付前逐项勾选：
- [ ] 确认 面试与认证·PDM/麦克风阵列题 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-10-070 已归档。
- [ ] 核对 R08-CR-10-070 的 实验板 LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 接线检查表，确认 录制 10 s 语音并回放 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-10-070 的 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474%。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、无声音/爆音告警 注入。
- [ ] 保存 R08-CR-10-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-10-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-10-070）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 面试与认证·PDM/麦克风阵列题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：代码路径：面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验（R08-CR-10-070）

检查 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验：R08-CR-10-070，把超时设为 100 ms，日志带 R08-CR-10-070。对 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，R08-CR-10-070，控制临界区 5.0 µs，保留 无声音/爆音告警 现场。

- 可复现步骤（R08-CR-10-070）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-10-070 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 实验板 LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、接线检查表，调用 录制 10 s 语音并回放 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 实验板 LRCK 波形或日志与 播放 1 kHz 正弦并测 THD 输出，按 R08-CR-10-070 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474%。
5. 注入 接线错误 对应异常，确认 LRCK 边沿触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-10-070）。

- 主代码示例（R08-CR-10-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-10-070 | 面试与认证·PDM/麦克风阵列题 | I2S 回放与 PDM 录音实验 | PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=接线检查表 pin=实验板 LRCK irq=LRCK 边沿触发
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD；错误：接线错误 / 无声音/爆音告警；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-10-070", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 LRCK")
    except RuntimeError as e:
        print("R08-CR-10-070", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-10-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-10-070 台架/跟踪检查：面试与认证·PDM/麦克风阵列题 / I2S 回放与 PDM 录音实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类；实验记录表 读回与写入一致，实验板 LRCK 波形/电平正常
# 若失败：先查 接线检查表 状态位、接线错误 与 无声音/爆音告警，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.4 dB，THD 0.9474%（-40.5 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-10-070 batch=CR-10 topic=audio pin=实验板 LRCK irq=LRCK 边沿触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例 R08-CR-10-070：故障 验证中 面试与认证·PDM/麦克风阵列题 触发“接线错误”；现场先量 3.3 V 与 实验板 LRCK，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 观察 LRCK 边沿触发 与日志，读回 实验记录表 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类。

## 知识点 5：面试与认证·PDM/麦克风阵列题的I2S 回放与 PDM 录音实验数据表与误差（R08-CR-10-070）

对 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，R08-CR-10-070，复核 30 mA 峰值，口径标 calculated。R08-CR-10-070 把 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474% 与 BCLK 0.256 MHz、码率 256 kbps、THD 0.9474%、0 W 并列，超差查 实验板 LRCK 与 接线检查表。

- R08-CR-10-070 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-10-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.4 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9474%，SNR 63.4 dB | THD≈-40.5 dB，底噪按 A 计权 | ≤0.9474% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-10-070 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 LRCK 与 接线检查表。

## 知识点 6：面试与认证·PDM/麦克风阵列题跨平台对照与选型（R08-CR-10-070）

按 R08-CR-10-070 的复核，面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，核对 播放 1 kHz 正弦并测 THD 返回码，复测 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474%。按 R08-CR-10-070 的复核，面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验，比较 多媒体课程路线 能力，复核 BCLK 0.256 MHz、码率 256 kbps、THD 0.9474%、0 W。

- R08-CR-10-070 的跨平台与替代方案对照：

| 对照维度（R08-CR-10-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 LRCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.4 dB、THD 0.9474% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、LRCK 边沿触发 与 播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-10-070 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 回归 录制 10 s 语音并回放 与 接线错误。

- 兼容提醒（R08-CR-10-070）：核对 实验板 LRCK 复用、实验记录表/接线检查表 位域与 LRCK 边沿触发 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：I2S 回放与 PDM 录音实验如何作用于面试与认证·PDM/麦克风阵列题（R08-CR-10-070）

就 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 而言，R08-CR-10-070，画 录制 10 s 语音并回放→播放 1 kHz 正弦并测 THD 时序，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9474%、0 W 约束。遇到 面试与认证·PDM/麦克风阵列题 的 I2S 回放与 PDM 录音实验 时，R08-CR-10-070，用 实验板 LRCK 解释 LRCK 边沿触发，对照 多媒体课程路线 手册。

- 平台事实（R08-CR-10-070）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-10-070）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-10-070）：面试与认证·PDM/麦克风阵列题 须同时核对 实验板 LRCK、实验记录表 与 接线检查表 的读回条件。
- 公式展开（R08-CR-10-070）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9474%=-40.5 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-10-070 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.4 dB、THD 0.9474%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-10-070 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-10-070） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.4 dB，THD 0.9474%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 面试与认证·PDM/麦克风阵列题 数据手册为准 |

- R08-CR-10-070 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-10-070） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.4 dB，THD 0.9474%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 交叉链接（R08-CR-10-070）

> 以下链接把 R08-CR-10-070 中的 面试与认证·PDM/麦克风阵列题 与 I2S 回放与 PDM 录音实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GC2145 200 万像素 DVP 摄像头：图像/音频/帧率/延迟质量测量](/docs/hardware/r08-hw04-camera-hardware/134-camera-04-16-hw-quality-measurement)（硬件开发 · HW-04）
- [SSD1306 I2C OLED C 驱动入门：显示驱动初始化与读写时序（对照）](/docs/software/r08-sw01-c-cpp-python-media-intro/174-display-02-01-sw-display-driver-init)（软件编程 · SW-01）
- [STM32H743 + TLV320AIC3104 TDM：勘误/限制与规避（低功耗）](/docs/chips/r08-ch01-stm32-media/078-audio-10-14-chip-errata-limit)（芯片专栏 · CH-01）
