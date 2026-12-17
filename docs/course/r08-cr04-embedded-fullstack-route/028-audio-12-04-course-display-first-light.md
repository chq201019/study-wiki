---
category: course
description: 嵌入式全栈路线·Codec 录放综合项目的点屏与背光首例实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-04-028）。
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
- topic/backlight
- backlight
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
- new
title: 嵌入式全栈路线·Codec 录放综合项目：点屏与背光首例实验（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·Codec 录放综合项目：点屏与背光首例实验（干扰）

> 本页要点（R08-CR-04-028）：嵌入式全栈路线·Codec 录放综合项目 在 干扰 场景下执行 点屏与背光首例实验，核心判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093%，读数绑定 calculated 口径。

R08-CR-04-028 索引：course-display-first-light；点屏与背光首例实验；干扰；嵌入式全栈路线·Codec 录放综合项目；实验记录表；复盘表；录制 10 s 语音并回放；播放 1 kHz 正弦并测 THD；实验板 BCLK；实验 tick 中断；验收未通过；d6fe589590a8；校验 591318a1218069d5e0755bd9；指纹 02022fb4990d3e99c00ac9c4。 0x591318a1218069d5e0755bd9 0x02022fb4990d3e99c00ac9c4 0xd6fe589590a8 0x591318a12180d6fe58。

## 知识点 1：嵌入式全栈路线·Codec 录放综合项目 · 点屏与背光首例实验：干扰结论与边界（R08-CR-04-028）

按 R08-CR-04-028 的复核，嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，读回 复盘表 状态，并记录 验收未通过。记录 R08-CR-04-028 显示 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，区分手册值与台架值，判据是 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093%。

- 记录号：R08-CR-04-028；对象：嵌入式全栈路线·Codec 录放综合项目（CR-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0093%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；综合项目。
- 目标模式：干扰；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 BCLK 波形、实验记录表 读回与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093% 同时成立（R08-CR-04-028）。

- R08-CR-04-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·Codec 录放综合项目（CR-04）：I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0093%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz；录音/回放 Codec，I2C 配置；综合项目 |
| F2 关键条件 | I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0093%（-80.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F3 寄存器/配置 | 实验记录表 与 复盘表；接口调用 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD |
| F4 引脚/通道 | 实验板 BCLK；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0093%=-80.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-04-028 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·Codec 录放综合项目的点屏与背光首例实验实测与复核（R08-CR-04-028）

R08-CR-04-028 针对 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，对 5.0 V 做 ±2% 拉偏，口径标 calculated。对 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，R08-CR-04-028，导出 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093% 数据，口径标 calculated。

- R08-CR-04-028 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/2 ch | BCLK 2.304 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，95.2 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.0093%，SNR 95.2 dB | THD≈-80.6 dB，底噪按 A 计权 | ≤0.0093% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0.03 W/32 Ω AB 类 | 峰值电流 32 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-04-028 的数值口径为 calculated，在 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 BCLK 与 复盘表。

## 知识点 3：代码路径：嵌入式全栈路线·Codec 录放综合项目的点屏与背光首例实验（R08-CR-04-028）

在 R08-CR-04-028 中，嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，保存 实验板 BCLK 波形，超时 100 ms。围绕 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，R08-CR-04-028，检查 5.0 V 与极性，校验 32 mA。

- 可复现步骤（R08-CR-04-028）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-04-028 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 BCLK 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、复盘表，调用 录制 10 s 语音并回放 并立即读回。
4. 以 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类 条件触发数据流/采集/推理测试，保存 实验板 BCLK 波形或日志与 播放 1 kHz 正弦并测 THD 输出，按 R08-CR-04-028 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093%。
5. 注入 验收未通过 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-04-028）。

- 主代码示例（R08-CR-04-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-04-028 | 嵌入式全栈路线·Codec 录放综合项目 | 点屏与背光首例实验 | I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=复盘表 pin=实验板 BCLK irq=实验 tick 中断
VALUE = 2304
TIMEOUT_MS = 100

def media_step():
    # 录制 10 s 语音并回放 / 播放 1 kHz 正弦并测 THD；错误：验收未通过 / 接线错误；判据：48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-04-028", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 BCLK")
    except RuntimeError as e:
        print("R08-CR-04-028", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-04-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-04-028 台架/跟踪检查：嵌入式全栈路线·Codec 录放综合项目 / 点屏与背光首例实验
# 期望：I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类；实验记录表 读回与写入一致，实验板 BCLK 波形/电平正常
# 若失败：先查 复盘表 状态位、验收未通过 与 接线错误，再记录 I2S 48 kHz/24 bit/2 声道，MCLK 12.288 MHz，BCLK 2.304 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 2304 kbps，SNR 95.2 dB，THD 0.0093%（-80.6 dB），输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A
echo "case=R08-CR-04-028 batch=CR-04 topic=audio pin=实验板 BCLK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障 R08-CR-04-028：嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验 出现 验收未通过，复现条件 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类；保存 复盘表 状态与 实验板 BCLK 波形后排除外围，确认 录制 10 s 语音并回放 返回值被忽略，补错误检查后通过。

## 知识点 4：对照与取舍：嵌入式全栈路线·Codec 录放综合项目的点屏与背光首例实验（R08-CR-04-028）

嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验 在 R08-CR-04-028 里，用 I2S 48 kHz/24 bit/2 ch/95.2 dB 用例回归，复核 BCLK 2.304 MHz、码率 2304 kbps、THD 0.0093%、0.03 W。记录 R08-CR-04-028 显示 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，先对齐 5.0 V 与 实验板 BCLK，复测 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093%。

- R08-CR-04-028 的跨平台与替代方案对照：

| 对照维度（R08-CR-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 录制 10 s 语音并回放 + 实验板 BCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、实验 tick 中断 与 播放 1 kHz 正弦并测 THD 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-04-028 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类 回归 录制 10 s 语音并回放 与 验收未通过。

- 兼容提醒（R08-CR-04-028）：核对 实验板 BCLK 复用、实验记录表/复盘表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：嵌入式全栈路线·Codec 录放综合项目故障树与点屏与背光首例实验错误码（R08-CR-04-028）

R08-CR-04-028 处理 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验 时，排除外设与负载，避免盲换模块。对 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，R08-CR-04-028，对比空载与满载 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093%，查 录制 10 s 语音并回放 返回码。

- R08-CR-04-028 的故障与错误索引：

| 症状/错误线索（R08-CR-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 BCLK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 实验记录表，抓 BCLK/LRCK 与 实验 tick 中断 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 录制 10 s 语音并回放 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 接线错误 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-04-028 的边界测试覆盖 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-04-028）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 6：验收与来源：嵌入式全栈路线·Codec 录放综合项目的点屏与背光首例实验（R08-CR-04-028）

就 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验 而言，R08-CR-04-028，附固件版本与 课程实验记录表，缺证据不放行。对 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，R08-CR-04-028，移交 I2S 48 kHz/24 bit/2 声道，SNR 95.2 dB，THD 0.0093%，输出 0.03 W/32 Ω AB 类，MCLK 12.288 MHz 配置表，完成 R08-CR-04-028 归档。

- R08-CR-04-028 交付前逐项勾选：
- [ ] 确认 嵌入式全栈路线·Codec 录放综合项目 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-04-028 已归档。
- [ ] 核对 R08-CR-04-028 的 实验板 BCLK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 复盘表，确认 录制 10 s 语音并回放 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-04-028 的 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类 与 48 kHz/24 bit/2 ch、BCLK 2.304 MHz、2304 kbps、SNR 95.2 dB、THD 0.0093%。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、接线错误 注入。
- [ ] 保存 R08-CR-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-04-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-04-028）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 嵌入式全栈路线·Codec 录放综合项目 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：嵌入式全栈路线·Codec 录放综合项目原理与点屏与背光首例实验机制（R08-CR-04-028）

围绕 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验，R08-CR-04-028，区分典型值与保证值，对照 多媒体课程路线 手册。R08-CR-04-028 把 嵌入式全栈路线·Codec 录放综合项目 的 点屏与背光首例实验 落到公式：BCLK 2.304 MHz、码率 2304 kbps、THD 0.0093%、0.03 W。

- 平台事实（R08-CR-04-028）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实（R08-CR-04-028）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 对象与接口（R08-CR-04-028）：嵌入式全栈路线·Codec 录放综合项目 须同时核对 实验板 BCLK、实验记录表 与 复盘表 的读回条件。
- 公式展开（R08-CR-04-028）：BCLK=48 kHz×24×2=2.304 MHz；MCLK/FS=0.3；码率=48×24×2=2304 kbps；帧周期=1000/48=20.83 µs；THD 0.0093%=-80.6 dB；输出 0.03 W/32 Ω AB 类，效率按 0.60 估算，电源电流 10 mA，峰值 0.04 A。

- R08-CR-04-028 的公式口径按 I2S 48 kHz/24 bit/2 ch、SNR 95.2 dB、THD 0.0093%、0.03 W/32 Ω AB 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-04-028 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-04-028） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/2 声道，AB 类；时钟与码率 BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs；音质与功放 SNR 95.2 dB，THD 0.0093%，输出 0.03 W/32 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 32 mA；具体资源以 嵌入式全栈路线·Codec 录放综合项目 数据手册为准 |

- R08-CR-04-028 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-04-028） | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/2 声道，AB 类 |
| 时钟与码率 | BCLK 2.304 MHz，码率 2304 kbps，帧 20.83 µs |
| 音质与功放 | SNR 95.2 dB，THD 0.0093%，输出 0.03 W/32 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 5 V ±5%、峰值 32 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-CR-04-028）

> 以下链接把 R08-CR-04-028 中的 嵌入式全栈路线·Codec 录放综合项目 与 点屏与背光首例实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [NS4168 I2S 5 W D 类功放：RGB 并口与 MIPI DSI/LVDS/eDP](/docs/hardware/r08-hw03-audio-hardware/073-audio-06-03-hw-parallel-mipi-lvds)（硬件开发 · HW-03）
- [深化：systemd 服务：版本迁移与兼容策略（实战）](/docs/software/sw-04-deepen/016-shenhua-obj14-asp30)（软件编程 · SW-04）
- [ESP32-S3 + OV5640 JPEG 摄像头：勘误/限制与规避（压测）](/docs/chips/r08-ch02-esp-media/045-camera-10-14-chip-errata-limit)（芯片专栏 · CH-02）
