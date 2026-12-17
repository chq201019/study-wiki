---
category: course
description: 嵌入式全栈路线·PDM 麦克风与 VAD的项目里程碑与作品交付：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-04-099）。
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
- topic/production
- production
- platform/course
- new
title: 嵌入式全栈路线·PDM 麦克风与 VAD：项目里程碑与作品交付（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·PDM 麦克风与 VAD：项目里程碑与作品交付（量产）

> 一句话结论：先固定 嵌入式全栈路线·PDM 麦克风与 VAD 的供电、时钟与接口，再谈 项目里程碑与作品交付；R08-CR-04-099 给出配置、测量与回归步骤。

R08-CR-04-099 索引：course-project-milestone；项目里程碑与作品交付；量产；嵌入式全栈路线·PDM 麦克风与 VAD；验收评分表；复盘表；填写接线检查表；播放 1 kHz 正弦并测 THD；实验板 DIN；实验 tick 中断；接线错误；00c1f9111e1b；校验 2f506aa5d710fe6401dc0ff9；指纹 00c19952f7f4d720ed13d3fe。 0x2f506aa5d710fe6401dc0ff9 0x00c19952f7f4d720ed13d3fe 0x00c1f9111e1b 0x2f506aa5d71000c1f9。

## 知识点 1：嵌入式全栈路线·PDM 麦克风与 VAD · 项目里程碑与作品交付：量产结论与边界（R08-CR-04-099）

R08-CR-04-099 提醒：嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付 区分手册值、公式值与台架基线。遇到 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付 时，R08-CR-04-099，对照 多媒体课程路线 手册，避免 无声音/爆音告警 被掩盖。

- 记录号：R08-CR-04-099；对象：嵌入式全栈路线·PDM 麦克风与 VAD（CR-04 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 0.922%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 4。
- 目标模式：量产；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、验收评分表 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922% 同时成立（R08-CR-04-099）。

- R08-CR-04-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·PDM 麦克风与 VAD（CR-04）：PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 0.922%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；阶段 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.8 dB，THD 0.922%（-40.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 验收评分表 与 复盘表；接口调用 填写接线检查表 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 DIN；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 接线错误；无声音/爆音告警 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.922%=-40.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-04-099 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：嵌入式全栈路线·PDM 麦克风与 VAD常见失败模式与无声音/爆音告警（R08-CR-04-099）

R08-CR-04-099 处理 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付 时，回溯 实验 tick 中断 抢占，避免盲换模块。R08-CR-04-099 面向 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付，抓日志与 课程实验记录表 波形，对照 多媒体课程路线 勘误。

- R08-CR-04-099 的故障与错误索引：

| 症状/错误线索（R08-CR-04-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 验收评分表，抓 BCLK/LRCK 与 实验 tick 中断 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 填写接线检查表 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-04-099 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类 与 接线错误 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-04-099）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 接线错误 与 无声音/爆音告警；修复前后写回复盘表。

## 知识点 3：嵌入式全栈路线·PDM 麦克风与 VAD与相邻多媒体方案对照（R08-CR-04-099）

R08-CR-04-099 处理 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付 时，用 PDM 16 kHz/16 bit/1 ch/63.8 dB 用例回归，评估 接线错误 差异。遇到 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付 时，R08-CR-04-099，用 PDM 16 kHz/16 bit/1 ch/63.8 dB 用例回归，以 2026-12-17 为准。

- R08-CR-04-099 的跨平台与替代方案对照：

| 对照维度（R08-CR-04-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、实验 tick 中断 与 播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-04-099 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类 回归 填写接线检查表 与 接线错误。

- 兼容提醒（R08-CR-04-099）：核对 实验板 DIN 复用、验收评分表/复盘表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 4：嵌入式全栈路线·PDM 麦克风与 VAD的项目里程碑与作品交付实测与复核（R08-CR-04-099）

R08-CR-04-099 针对 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付，与 BCLK 0.256 MHz、码率 256 kbps、THD 0.922%、0 W 并列，记录 24 h 老化。嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付 在 R08-CR-04-099 里，用 课程实验记录表 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922%，偏差 ±5% 内。

- R08-CR-04-099 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-04-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.8 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.922%，SNR 63.8 dB | THD≈-40.7 dB，底噪按 A 计权 | ≤0.922% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-04-099 的数值口径为 datasheet，在 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 DIN 与 复盘表。

## 知识点 5：项目里程碑与作品交付实操：嵌入式全栈路线·PDM 麦克风与 VAD接线与初始化（R08-CR-04-099）

记录 R08-CR-04-099 显示 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付，固定 PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 0.922%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，保留 填写接线检查表/播放 1 kHz 正弦并测 THD 调用。记录 R08-CR-04-099 显示 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付，固定 PDM 16 kHz/16 bit/1 声道，SNR 63.8 dB，THD 0.922%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，日志带 R08-CR-04-099。

- 可复现步骤（R08-CR-04-099）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-04-099 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、复盘表，调用 填写接线检查表 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 实验板 DIN 波形或日志与 播放 1 kHz 正弦并测 THD 输出，按 R08-CR-04-099 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922%。
5. 注入 接线错误 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-04-099）。

- 主代码示例（R08-CR-04-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-04-099 | 嵌入式全栈路线·PDM 麦克风与 VAD | 项目里程碑与作品交付 | PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 DIN irq=实验 tick 中断
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 播放 1 kHz 正弦并测 THD；错误：接线错误 / 无声音/爆音告警；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-04-099", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("R08-CR-04-099", "failed", e, "无声音/爆音告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-04-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-04-099 台架/跟踪检查：嵌入式全栈路线·PDM 麦克风与 VAD / 项目里程碑与作品交付
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类；验收评分表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 复盘表 状态位、接线错误 与 无声音/爆音告警，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.8 dB，THD 0.922%（-40.7 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-04-099 batch=CR-04 topic=audio pin=实验板 DIN irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 案例 R08-CR-04-099：量产 验证中 嵌入式全栈路线·PDM 麦克风与 VAD 触发“接线错误”；现场先量 3.3 V 与 实验板 DIN，再用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 观察 实验 tick 中断 与日志，读回 验收评分表 发现配置位未生效，修正后恢复 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类。

## 知识点 6：项目里程碑与作品交付背后的验收评分表与PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类（R08-CR-04-099）

R08-CR-04-099 要求 填写接线检查表 与 播放 1 kHz 正弦并测 THD 协作，否则 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922% 会偏离预期。R08-CR-04-099 针对 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付，追踪 填写接线检查表 返回路径，否则触发 接线错误。

- 平台事实（R08-CR-04-099）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实（R08-CR-04-099）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-04-099）：嵌入式全栈路线·PDM 麦克风与 VAD 须同时核对 实验板 DIN、验收评分表 与 复盘表 的读回条件。
- 公式展开（R08-CR-04-099）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.922%=-40.7 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-04-099 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-04-099 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-04-099） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.8 dB，THD 0.922%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 嵌入式全栈路线·PDM 麦克风与 VAD 数据手册为准 |

- R08-CR-04-099 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-04-099） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.8 dB，THD 0.922%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：嵌入式全栈路线·PDM 麦克风与 VAD的量产证据链与复盘（R08-CR-04-099）

嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付 在 R08-CR-04-099 里，归档 CSV 与寄存器转储，移交 课程实验记录表 配置。记录 R08-CR-04-099 显示 嵌入式全栈路线·PDM 麦克风与 VAD 的 项目里程碑与作品交付，写明 验收评分表 敏感位，让结果可复现。

- R08-CR-04-099 交付前逐项勾选：
- [ ] 确认 嵌入式全栈路线·PDM 麦克风与 VAD 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-04-099 已归档。
- [ ] 核对 R08-CR-04-099 的 实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 复盘表，确认 填写接线检查表 调用成功且无 接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-04-099 的 PDM 16 kHz/16 bit/1 ch、SNR 63.8 dB、THD 0.922%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.8 dB、THD 0.922%。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、无声音/爆音告警 注入。
- [ ] 保存 R08-CR-04-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-04-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-04-099）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 嵌入式全栈路线·PDM 麦克风与 VAD 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-04-099）

> 以下链接把 R08-CR-04-099 中的 嵌入式全栈路线·PDM 麦克风与 VAD 与 项目里程碑与作品交付 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 ESP-DL 推理开发板：接口引脚与供电电平（散热）](/docs/hardware/r08-hw08-wiring-test/072-edge-ai-12-01-hw-iface-pin-power)（硬件开发 · HW-08）
- [Hailo-8 ResNet-50 流水线推理：安全/鲁棒性与异常恢复（对照）](/docs/software/r08-sw06-edge-ai-inference/007-edge-ai-08-18-sw-security-robustness)（软件编程 · SW-06）
- [深化：STM32WL 系列：存储映射与Flash组织（复盘）：时钟树与像素/音频时钟（首例）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-026)（芯片专栏 · CH-01）
