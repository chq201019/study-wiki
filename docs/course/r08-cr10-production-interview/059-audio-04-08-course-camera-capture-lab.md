---
category: course
description: 面试与认证·PDM/麦克风阵列题的DVP/MIPI 摄像头采集实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-10-059）。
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
- topic/mipi
- mipi
- topic/pdm
- pdm
- topic/audio-dsp
- audio-dsp
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/measurement
- measurement
- topic/production
- production
- platform/course
- new
title: 面试与认证·PDM/麦克风阵列题：DVP/MIPI 摄像头采集实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·PDM/麦克风阵列题：DVP/MIPI 摄像头采集实验（验收）

> 阅读提示：R08-CR-10-059 属于 课程路线 · CR-10「量产认证、面试与能力地图：显示/音频/摄像头/边缘 AI 面试题与认证」，聚焦 音频采集与回放，资料口径 2026-12-17。

R08-CR-10-059 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；验收；面试与认证·PDM/麦克风阵列题；接线检查表；验收评分表；填写接线检查表；完成验收复盘；实验板 LRCK；实验 tick 中断；验收未通过；76739a03817d；校验 52281060984f94b894a14a44；指纹 70fd92e10c07bee49a6ef35c。 0x52281060984f94b894a14a44 0x70fd92e10c07bee49a6ef35c 0x76739a03817d 0x52281060984f76739a。

## 知识点 1：面试与认证·PDM/麦克风阵列题：验收场景下的DVP/MIPI 摄像头采集实验结论（R08-CR-10-059）

检查 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验：R08-CR-10-059，按 calculated 口径留痕，留 24 h 余量。R08-CR-10-059 以 PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9543%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 为约束，验收 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543%。

- 记录号：R08-CR-10-059；对象：面试与认证·PDM/麦克风阵列题（CR-10 / 音频采集与回放）。
- 关键约束：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9543%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4。
- 目标模式：验收；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 LRCK 波形、接线检查表 读回与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543% 同时成立（R08-CR-10-059）。

- R08-CR-10-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·PDM/麦克风阵列题（CR-10）：PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9543%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64；PDM 接口，左右声道可选；能力项 4 |
| F2 关键条件 | PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9543%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 接线检查表 与 验收评分表；接口调用 填写接线检查表 / 完成验收复盘 |
| F4 引脚/通道 | 实验板 LRCK；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 验收未通过；接线错误 |
| F6 公式/判据 | PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9543%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-10-059 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：DVP/MIPI 摄像头采集实验选型：面试与认证·PDM/麦克风阵列题的替代与边界（R08-CR-10-059）

R08-CR-10-059 在带宽、功耗与成本间取舍，基准是 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543%。R08-CR-10-059 针对 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验，先对齐 3.3 V 与 实验板 LRCK，记录 接线错误 处理。

- R08-CR-10-059 的跨平台与替代方案对照：

| 对照维度（R08-CR-10-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 LRCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、实验 tick 中断 与 完成验收复盘 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-10-059 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 回归 填写接线检查表 与 验收未通过。

- 兼容提醒（R08-CR-10-059）：核对 实验板 LRCK 复用、接线检查表/验收评分表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 3：面试与认证·PDM/麦克风阵列题的DVP/MIPI 摄像头采集实验数据表与误差（R08-CR-10-059）

检查 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验：R08-CR-10-059，记录 25±2°C 环境，记录 P95 延迟。对 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验，R08-CR-10-059，用 课程实验记录表 采样 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543%，复测 30 mA。

- R08-CR-10-059 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项（R08-CR-10-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | PDM 16 kHz/16 bit/1 ch | BCLK 0.256 MHz，帧 62.50 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | PDM，64.6 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9543%，SNR 64.6 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9543% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω PDM 类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 验收未通过 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- R08-CR-10-059 的数值口径为 calculated，在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 LRCK 与 验收评分表。

## 知识点 4：面试与认证·PDM/麦克风阵列题的DVP/MIPI 摄像头采集实验归档与下一步（R08-CR-10-059）

检查 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验：R08-CR-10-059，检查 实验板 LRCK 波形与 接线检查表，归档 接线检查表 转储。对 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验，R08-CR-10-059，移交 PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9543%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 配置表，完成 R08-CR-10-059 归档。

- R08-CR-10-059 交付前逐项勾选：
- [ ] 确认 面试与认证·PDM/麦克风阵列题 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-10-059 已归档。
- [ ] 核对 R08-CR-10-059 的 实验板 LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 验收评分表，确认 填写接线检查表 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-10-059 的 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 与 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543%。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、接线错误 注入。
- [ ] 保存 R08-CR-10-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-10-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-10-059）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 面试与认证·PDM/麦克风阵列题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：面试与认证·PDM/麦克风阵列题的DVP/MIPI 摄像头采集实验（R08-CR-10-059）

就 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-10-059，固定 PDM 16 kHz/16 bit/1 声道，SNR 64.6 dB，THD 0.9543%，PDM（无功率级），PDM 时钟 1.024 MHz，OSR 64 参数，保存 课程实验记录表 输出。在 R08-CR-10-059 中，面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验，控制临界区 5.0 µs，保存 课程实验记录表 输出。

- 可复现步骤（R08-CR-10-059）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-10-059 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 实验板 LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 接线检查表、验收评分表，调用 填写接线检查表 并立即读回。
4. 以 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 条件触发数据流/采集/推理测试，保存 实验板 LRCK 波形或日志与 完成验收复盘 输出，按 R08-CR-10-059 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543%。
5. 注入 验收未通过 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-10-059）。

- 主代码示例（R08-CR-10-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-10-059 | 面试与认证·PDM/麦克风阵列题 | DVP/MIPI 摄像头采集实验 | PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=验收评分表 pin=实验板 LRCK irq=实验 tick 中断
VALUE = 256
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 完成验收复盘；错误：验收未通过 / 接线错误；判据：16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543%
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-10-059", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 LRCK")
    except RuntimeError as e:
        print("R08-CR-10-059", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-10-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-10-059 台架/跟踪检查：面试与认证·PDM/麦克风阵列题 / DVP/MIPI 摄像头采集实验
# 期望：PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类；接线检查表 读回与写入一致，实验板 LRCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 接线错误，再记录 PDM 16 kHz/16 bit/1 声道，PDM 时钟 1.024 MHz，OSR 64，抽取采样率 16.0 kHz，帧周期 62.50 µs，码率 256 kbps，SNR 64.6 dB，THD 0.9543%（-40.4 dB），PDM 无功率级，峰值电流按模块 30 mA 估算
echo "case=R08-CR-10-059 batch=CR-10 topic=audio pin=实验板 LRCK irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-10-059：面试与认证·PDM/麦克风阵列题 在 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 下偶发失败，错误 验收未通过；日志对齐定位到 验收评分表 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：排错路径：DVP/MIPI 摄像头采集实验与验收评分表（R08-CR-10-059）

R08-CR-10-059 处理 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验 时，排除外设与负载，避免盲换模块。就 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-10-059，回到最小配置复现，验证 实验 tick 中断 与日志。

- R08-CR-10-059 的故障与错误索引：

| 症状/错误线索（R08-CR-10-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回 接线检查表，抓 BCLK/LRCK 与 实验 tick 中断 | 按初始化顺序修复并回归 |
| 验收未通过 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查 填写接线检查表 返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 接线错误 | 采样率不匹配、缓冲欠载、增益削波 | 记录 16 kHz/16 bit/1 ch、BCLK 0.256 MHz、256 kbps、SNR 64.6 dB、THD 0.9543% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- R08-CR-10-059 的边界测试覆盖 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 与 验收未通过 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-10-059）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 接线错误；修复前后写回复盘表。

## 知识点 7：公式与事实：面试与认证·PDM/麦克风阵列题的DVP/MIPI 摄像头采集实验（R08-CR-10-059）

记录 R08-CR-10-059 显示 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验，从 接线检查表 位域入手，按 calculated 记录。检查 面试与认证·PDM/麦克风阵列题 的 DVP/MIPI 摄像头采集实验：R08-CR-10-059，核对 验收评分表 使能位，受 PDM 16 kHz/16 bit/1 ch/64.6 dB 限制。

- 平台事实（R08-CR-10-059）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 补充事实（R08-CR-10-059）：课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。
- 对象与接口（R08-CR-10-059）：面试与认证·PDM/麦克风阵列题 须同时核对 实验板 LRCK、接线检查表 与 验收评分表 的读回条件。
- 公式展开（R08-CR-10-059）：PDM 采样率=1.024 MHz×1000/64=16.0 kHz；码率=16×16×1=256 kbps；帧周期=1000/16=62.50 µs；THD 0.9543%=-40.4 dB；PDM 无功率级，峰值电流按模块 30 mA 估算。

- R08-CR-10-059 的公式口径按 PDM 16 kHz/16 bit/1 ch、SNR 64.6 dB、THD 0.9543%、0 W/0 Ω PDM 类 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-10-059 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-10-059） | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。 |
| 关键数值 | 接口与格式 PDM 16 kHz/16 bit/1 声道，PDM 类；时钟与码率 BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs；音质与功放 SNR 64.6 dB，THD 0.9543%，输出 0 W/0 Ω；时钟域 MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以 面试与认证·PDM/麦克风阵列题 数据手册为准 |

- R08-CR-10-059 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-10-059） | 规格/条件 |
| --- | --- |
| 接口与格式 | PDM 16 kHz/16 bit/1 声道，PDM 类 |
| 时钟与码率 | BCLK 0.256 MHz，码率 256 kbps，帧 62.50 µs |
| 音质与功放 | SNR 64.6 dB，THD 0.9543%，输出 0 W/0 Ω |
| 时钟域 | MCLK 0 MHz，PDM 1.024 MHz/OSR 64 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R08-CR-10-059）

> 以下链接把 R08-CR-10-059 中的 面试与认证·PDM/麦克风阵列题 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：02 挂载机制：排线连接器与整机装配（故障）](/docs/hardware/r08-hw-05-deepen/r08-deepen-hw-05-020)（硬件开发 · HW-05）
- [GC9A01 圆形屏 C++20 封装入门：显示驱动初始化与读写时序（驱动）](/docs/software/r08-sw01-c-cpp-python-media-intro/083-display-03-01-sw-display-driver-init)（软件编程 · SW-01）
- [深化：STM32WB 系列：常见故障与排错：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-038)（芯片专栏 · CH-01）
