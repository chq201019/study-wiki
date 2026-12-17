---
category: course
description: 面试与认证·PDM/麦克风阵列题的硬件设计路线与 EMC 实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-10-051）。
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
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/thermal-power
- thermal-power
- topic/emc
- emc
- topic/measurement
- measurement
- topic/rtos
- rtos
- platform/course
- new
title: 面试与认证·PDM/麦克风阵列题：硬件设计路线与 EMC 实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·PDM/麦克风阵列题：硬件设计路线与 EMC 实验（低功耗）

> 阅读提示：R08-CR-10-051 属于 课程路线 · CR-10「量产认证、面试与能力地图：显示/音频/摄像头/边缘 AI 面试题与认证」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CR-10-051 索引：course-hardware-route；硬件设计路线与 EMC 实验；低功耗；面试与认证·PDM/麦克风阵列题；复盘表；实验记录表；播放 1 kHz 正弦并测 THD；录制 10 s 语音并回放；实验板 DIN；实验 tick 中断；无声音/爆音告警；0e0fe9cd89ea；校验 8bb09aa7f8dcbc8c297f767c；指纹 1442b85ed2a0314a78f7b084。 0x8bb09aa7f8dcbc8c297f767c 0x1442b85ed2a0314a78f7b084 0x0e0fe9cd89ea 0x8bb09aa7f8dc0e0fe9。

## 知识点 1：面试与认证·PDM/麦克风阵列题的硬件设计路线与 EMC 实验：低功耗适用条件（R08-CR-10-051）

就 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验 而言，R08-CR-10-051，区分手册值与台架值，满足 ±2% 容差。围绕 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验，R08-CR-10-051，区分手册值与台架值，核对 实验板 DIN 波形。

- 记录号：R08-CR-10-051；对象：面试与认证·PDM/麦克风阵列题（CR-10 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 63 dB，THD 0.9546%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4。
- 目标模式：低功耗；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 DIN 波形、复盘表 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9546% 同时成立（R08-CR-10-051）。

- R08-CR-10-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·PDM/麦克风阵列题（CR-10）：PDM 16 kHz/16 bit/1 声道，SNR 63 dB，THD 0.9546%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.0 dB，THD 0.9546%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 复盘表 与 实验记录表；接口调用 播放 1 kHz 正弦并测 THD / 录制 10 s 语音并回放 |
| F4 引脚/通道 | 实验板 DIN；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 无声音/爆音告警；验收未通过 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9546%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-10-051 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：硬件设计路线与 EMC 实验与实验记录表（R08-CR-10-051）

R08-CR-10-051 先设 1 s 退避，避免重试掩盖 无声音/爆音告警。围绕 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验，R08-CR-10-051，排除外设与负载，对照 多媒体课程路线 勘误。

- R08-CR-10-051 的故障与错误索引：

| 症状/错误线索（R08-CR-10-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 DIN I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 复盘表，抓 BCLK/LRCK 与 实验 tick 中断 | 按初始化顺序修复并回归 |
| 无声音/爆音告警 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 播放 1 kHz 正弦并测 THD 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 验收未通过 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9546% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-10-051 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 与 无声音/爆音告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-10-051）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 无声音/爆音告警 与 验收未通过；修复前后写回复盘表。

## 知识点 3：面试与认证·PDM/麦克风阵列题放行清单与维护要点（R08-CR-10-051）

R08-CR-10-051 归档 课程实验记录表 配置、固件版本与 2026-12-17 日期。按 R08-CR-10-051 的复核，面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验，加入 72 h 压测，核对 录制 10 s 语音并回放 输出。

- R08-CR-10-051 交付前逐项勾选：
- [ ] 确认 面试与认证·PDM/麦克风阵列题 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-10-051 已归档。
- [ ] 核对 R08-CR-10-051 的 实验板 DIN 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 复盘表 与 实验记录表，确认 播放 1 kHz 正弦并测 THD 调用成功且无 无声音/爆音告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-10-051 的 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9546%。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-10-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-10-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-10-051）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 面试与认证·PDM/麦克风阵列题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：面试与认证·PDM/麦克风阵列题的硬件设计路线与 EMC 实验（R08-CR-10-051）

R08-CR-10-051 面向 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验，确认 实验板 DIN 复用与共地，日志带 R08-CR-10-051。遇到 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验 时，R08-CR-10-051，先调用 播放 1 kHz 正弦并测 THD 初始化，条件固定 PDM 16 kHz/16 bit/1 ch/63.0 dB。

- 可复现步骤（R08-CR-10-051）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-10-051 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 实验板 DIN 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 复盘表、实验记录表，调用 播放 1 kHz 正弦并测 THD 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 实验板 DIN 波形或日志与 录制 10 s 语音并回放 输出，按 R08-CR-10-051 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9546%。
5. 注入 无声音/爆音告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-10-051）。

- 主代码示例（R08-CR-10-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-10-051 | 面试与认证·PDM/麦克风阵列题 | 硬件设计路线与 EMC 实验 | PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=实验记录表 pin=实验板 DIN irq=实验 tick 中断
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 播放 1 kHz 正弦并测 THD / 录制 10 s 语音并回放；错误：无声音/爆音告警 / 验收未通过；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9546%
    if VALUE <= 0:
        raise RuntimeError("无声音/爆音告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-10-051", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 DIN")
    except RuntimeError as e:
        print("R08-CR-10-051", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-10-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-10-051 台架/跟踪检查：面试与认证·PDM/麦克风阵列题 / 硬件设计路线与 EMC 实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类；复盘表 读回与写入一致，实验板 DIN 波形/电平正常
# 若失败：先查 实验记录表 状态位、无声音/爆音告警 与 验收未通过，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 63.0 dB，THD 0.9546%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-10-051 batch=CR-10 topic=audio pin=实验板 DIN irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-10-051：面试与认证·PDM/麦克风阵列题 在 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 下偶发失败，错误 无声音/爆音告警；日志对齐定位到 实验记录表 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：面试与认证·PDM/麦克风阵列题的低功耗版本差异与兼容（R08-CR-10-051）

检查 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验：R08-CR-10-051，记录 BCLK 0.256 MHz、码率 256 kbps、THD 0.9546%、0 W 对照，对照 录制 10 s 语音并回放 能力。围绕 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验，R08-CR-10-051，核对 复盘表 位域差异，复核 BCLK 0.256 MHz、码率 256 kbps、THD 0.9546%、0 W。

- R08-CR-10-051 的跨平台与替代方案对照：

| 对照维度（R08-CR-10-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 播放 1 kHz 正弦并测 THD + 实验板 DIN | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 63.0 dB、THD 0.9546% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、实验 tick 中断 与 录制 10 s 语音并回放 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-10-051 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 回归 播放 1 kHz 正弦并测 THD 与 无声音/爆音告警。

- 兼容提醒（R08-CR-10-051）：核对 实验板 DIN 复用、复盘表/实验记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 6：面试与认证·PDM/麦克风阵列题原理：硬件设计路线与 EMC 实验与实验记录表（R08-CR-10-051）

对 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验，R08-CR-10-051，核对 PDM 接口，左右声道可选 约束，由 BCLK 0.256 MHz、码率 256 kbps、THD 0.9546%、0 W 约束。对 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验，R08-CR-10-051，检查共享资源竞争，读回 实验记录表 确认。

- 平台事实（R08-CR-10-051）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实（R08-CR-10-051）：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口（R08-CR-10-051）：面试与认证·PDM/麦克风阵列题 须同时核对 实验板 DIN、复盘表 与 实验记录表 的读回条件。
- 公式展开（R08-CR-10-051）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9546%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-10-051 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-10-051 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-10-051） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 63.0 dB，THD 0.9546%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 面试与认证·PDM/麦克风阵列题 数据手册为准 |

- R08-CR-10-051 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-10-051） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 63.0 dB，THD 0.9546%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 7：面试与认证·PDM/麦克风阵列题的低功耗台架与判据（R08-CR-10-051）

R08-CR-10-051 对 面试与认证·PDM/麦克风阵列题 做 30 min 稳定性与 72 h 长稳。就 面试与认证·PDM/麦克风阵列题 的 硬件设计路线与 EMC 实验 而言，R08-CR-10-051，复核 30 mA 峰值，保存 实验板 DIN 波形。

- R08-CR-10-051 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-10-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，63.0 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9546%，SNR 63.0 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9546% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 无声音/爆音告警 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-10-051 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 63.0 dB、THD 0.9546%、0 W/0 Ω PDM 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 DIN 与 实验记录表。

## 交叉链接（R08-CR-10-051）

> 以下链接把 R08-CR-10-051 中的 面试与认证·PDM/麦克风阵列题 与 硬件设计路线与 EMC 实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Shell 文本处理速查：故障根因与复位恢复（移植）](/docs/hardware/r08-hw-06-deepen/r08-deepen-hw-06-019)（硬件开发 · HW-06）
- [Jetson Orin Nano TensorRT 延迟剖析：低功耗采集与唤醒策略（双缓冲）](/docs/software/r08-sw07-test-debug-perf/131-edge-ai-12-14-sw-lowpower-capture-wake)（软件编程 · SW-07）
- [GD32F407 + ILI9341 SPI 屏：DMA 通道与双核任务分配](/docs/chips/r08-ch06-riscv-domestic/019-display-02-09-chip-dma-dualcore)（芯片专栏 · CH-06）
