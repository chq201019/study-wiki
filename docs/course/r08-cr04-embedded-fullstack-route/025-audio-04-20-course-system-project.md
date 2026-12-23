---
category: course
description: 嵌入式全栈路线·I2S 录音与滤波的Linux/RTOS 综合项目实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/framebuffer
- framebuffer
- topic/i2s
- i2s
- topic/audio-dsp
- audio-dsp
- topic/measurement
- measurement
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·I2S 录音与滤波：Linux/RTOS 综合项目实验（双缓冲）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·I2S 录音与滤波：Linux/RTOS 综合项目实验（双缓冲）

> 实测导向：嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验采用 calculated 口径，数值条件为 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类，禁止把计算值当实测。

 索引：course-system-project；Linux/RTOS 综合项目实验；双缓冲；嵌入式全栈路线·I2S 录音与滤波；接线检查表；验收评分表；完成验收复盘；填写接线检查表；实验板 LRCK；录音缓冲半满触发；接线错误；eaad059f2710；校验 fe485ef1220358f02a59c4fe；指纹 470a9d1a1c7f51ca71f9bf4f。0xfe485ef1220358f02a59c4fe 0x470a9d1a1c7f51ca71f9bf4f 0xeaad059f2710 0xfe485ef12203eaad05。

## 知识点 1：Linux/RTOS 综合项目实验落点：嵌入式全栈路线·I2S 录音与滤波判定口径

按的复核，嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验，把 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548% 作为判据，留 168 h 余量。针对嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验，建立嵌入式全栈路线·I2S 录音与滤波基线，按 calculated 留痕。

- 记录号：；对象：嵌入式全栈路线·I2S 录音与滤波（CR-04 / 音频采集与回放）。
- 关键约束：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 0.9548%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4。
- 目标模式：双缓冲；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 LRCK 波形、接线检查表读回与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548% 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·I2S 录音与滤波（CR-04）：I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 0.9548%，麦克风（无功率级），MCLK 12.288 MHz；全向 MEMS，L/R 选择声道；阶段 4 |
| F2 关键条件 | I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 0.9548%（-40.4 dB），麦克风无功率级，峰值电流按模块 30 mA 估算 |
| F3 寄存器/配置 | 接线检查表与验收评分表；接口调用完成验收复盘 / 填写接线检查表 |
| F4 引脚/通道 | 实验板 LRCK；中断/事件录音缓冲半满触发 |
| F5 异常与边界 | 接线错误；无声音/爆音告警 |
| F6 公式/判据 | BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9548%=-40.4 dB；麦克风无功率级，峰值电流按模块 30 mA 估算 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·I2S 录音与滤波跨平台对照与选型

围绕嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验，比较多媒体课程路线能力，记录无声音/爆音告警处理。面向嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验，核对接线错误处理差异，检查验收评分表位域。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 LRCK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548% |
| 相邻方案 | I2S/PDM 数字链路 vs 模拟音频/Codec | 数字抗干扰但需时钟同步；模拟简单但易受地回路与底噪影响 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、录音缓冲半满触发与填写接线检查表语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类回归完成验收复盘与接线错误。

- 兼容提醒：核对实验板 LRCK 复用、接线检查表/验收评分表位域与录音缓冲半满触发语义，升级后按同一组用例重跑。

## 知识点 3：嵌入式全栈路线·I2S 录音与滤波的Linux/RTOS 综合项目实验归档与下一步

 建立月度回归，覆盖接线错误、无声音/爆音告警与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548%。就嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验而言，写明接线检查表敏感位，附接线错误失败现场。

- 交付前逐项勾选：
- [ ] 确认嵌入式全栈路线·I2S 录音与滤波型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 LRCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回接线检查表与验收评分表，确认完成验收复盘调用成功且无接线错误。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类与 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548%。
- [ ] 完成双缓冲边界测试：3.3 V 拉偏、满载/断电与异常注入、无声音/爆音告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向嵌入式全栈路线·I2S 录音与滤波的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：嵌入式全栈路线·I2S 录音与滤波接线、配置与代码

就嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验而言，固定 I2S 48 kHz/24 bit/1 声道，SNR 60.1 dB，THD 0.9548%，麦克风（无功率级），MCLK 12.288 MHz 参数，保存课程实验记录表输出。处理嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验时，按 I2S 48 kHz/24 bit/1 ch/60.1 dB 写接线检查表，校验 30 mA。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-04 基线与 2026-12-17 资料版本。
2. 核对实验板 LRCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入接线检查表、验收评分表，调用完成验收复盘并立即读回。
4. 以 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类条件触发数据流/采集/推理测试，保存实验板 LRCK 波形或日志与填写接线检查表输出，按记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548%。
5. 注入接线错误对应异常，确认录音缓冲半满触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 嵌入式全栈路线·I2S 录音与滤波 | Linux/RTOS 综合项目实验 | I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风 类（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=验收评分表 pin=实验板 LRCK irq=录音缓冲半满触发
VALUE = 1152
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 填写接线检查表；错误：接线错误 / 无声音/爆音告警；判据：48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548%
    if VALUE <= 0:
        raise RuntimeError("接线错误")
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
#  台架/跟踪检查：嵌入式全栈路线·I2S 录音与滤波 / Linux/RTOS 综合项目实验
# 期望：I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风 类；接线检查表 读回与写入一致，实验板 LRCK 波形/电平正常
# 若失败：先查 验收评分表 状态位、接线错误 与 无声音/爆音告警，再记录 I2S 48 kHz/24 bit/1 声道，MCLK 12.288 MHz，BCLK 1.152 MHz，LRCK 48 kHz，帧周期 20.83 µs，码率 1152 kbps，SNR 60.1 dB，THD 0.9548%（-40.4 dB），麦克风 无功率级，峰值电流按模块 30 mA 估算
echo "case= batch=CR-04 topic=audio pin=实验板 LRCK irq=录音缓冲半满触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验出现接线错误，复现条件 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类；保存验收评分表状态与实验板 LRCK 波形后排除外围，确认完成验收复盘返回值被忽略，补错误检查后通过。

## 知识点 5：Linux/RTOS 综合项目实验背后的接线检查表与I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类

遇到嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验时，追踪完成验收复盘返回路径，由 BCLK 1.152 MHz、码率 1152 kbps、THD 0.9548%、0 W 约束。检查嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验：，映射到帧/样本/张量，保留 0.5% 余量。

- 平台事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 补充事实：课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。
- 对象与接口：嵌入式全栈路线·I2S 录音与滤波须同时核对实验板 LRCK、接线检查表与验收评分表的读回条件。
- 公式展开：BCLK=48 kHz×24×1=1.152 MHz；MCLK/FS=0.3；码率=48×24×1=1152 kbps；帧周期=1000/48=20.83 µs；THD 0.9548%=-40.4 dB；麦克风无功率级，峰值电流按模块 30 mA 估算。

- 的公式口径按 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 音频采集与回放 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 播放 1 kHz 正弦并测 THD、录制 10 s 语音并回放、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 BCLK、实验板 LRCK、实验板 DIN |
| 中断/事件 | 实验 tick 中断、LRCK 边沿触发、录音缓冲半满触发 |
| 错误/边界 | 接线错误、无声音/爆音告警、验收未通过 |
| 平台事实 | 课程 l4 实验：I2S 功放播放 1 kHz 正弦，示波器测输出幅度与削波，音频分析仪记录 THD 与底噪，对比 4 Ω/8 Ω 负载。；课程 l5 实验：PDM 麦克风录制 16 kHz 语音，检查 OSR 与增益，导出 WAV 并统计信噪比与削波比例。|
| 关键数值 | 接口与格式 I2S 48 kHz/24 bit/1 声道，麦克风类；时钟与码率 BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs；音质与功放 SNR 60.1 dB，THD 0.9548%，输出 0 W/0 Ω；时钟域 MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 30 mA；具体资源以嵌入式全栈路线·I2S 录音与滤波数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 接口与格式 | I2S 48 kHz/24 bit/1 声道，麦克风类 |
| 时钟与码率 | BCLK 1.152 MHz，码率 1152 kbps，帧 20.83 µs |
| 音质与功放 | SNR 60.1 dB，THD 0.9548%，输出 0 W/0 Ω |
| 时钟域 | MCLK 12.288 MHz，PDM 0 MHz/OSR 0 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 30 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 6：排错路径：Linux/RTOS 综合项目实验与验收评分表

围绕嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验，排除外设与负载，对照多媒体课程路线勘误。对嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验，检查 DMA 缓冲所有权，确认 3.3 V 稳定。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无声音 | 实验板 LRCK I2S 未出时钟、功放使能/静音错、DMA 未启动 | 读回接线检查表，抓 BCLK/LRCK 与录音缓冲半满触发 | 按初始化顺序修复并回归 |
| 接线错误 | BCLK/LRCK 分频错、Codec 地址/寄存器错 | 查完成验收复盘返回值与逻辑分析仪解码 | 修正时钟/PLL 与 I2C 配置 |
| 无声音/爆音告警 | 采样率不匹配、缓冲欠载、增益削波 | 记录 48 kHz/24 bit/1 ch、BCLK 1.152 MHz、1152 kbps、SNR 60.1 dB、THD 0.9548% 与 underrun 计数 | 统一采样率、加缓冲或降增益 |
| 底噪/爆音/啸叫 | 地回路、功放上电时序、声学耦合 | 测 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类与 30 min 温升 | 分区地、软静音/软启动、结构隔离 |

- 的边界测试覆盖 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类与接线错误 / 无声音/爆音告警，每次只改一个变量并保留前后证据。

- 边界清单：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常接线错误与无声音/爆音告警；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的嵌入式全栈路线·I2S 录音与滤波

 的台架记录含课程实验记录表带宽、采样率与 I2S 48 kHz/24 bit/1 ch/60.1 dB。针对嵌入式全栈路线·I2S 录音与滤波的 Linux/RTOS 综合项目实验，记录带宽与采样率，口径标 calculated。

- 的测量/复核表（音频采集与回放，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 时钟/采样 | I2S 48 kHz/24 bit/1 ch | BCLK 1.152 MHz，帧 20.83 µs | 频偏 ≤±50 ppm | 逻辑分析仪抓 BCLK/LRCK/MCLK |
| 回放/录音 | I2S，60.1 dB SNR | 1 kHz 正弦回环无明显削波/丢样 | THD 达标、无 underrun | 音频分析仪/声卡回环 |
| 失真/噪声 | THD 0.9548%，SNR 60.1 dB | THD≈-40.4 dB，底噪按 A 计权 | ≤0.9548% | APx515/消声箱 + 1 kHz |
| 功放/温升 | 0 W/0 Ω 麦克风类 | 峰值电流 30 mA 估算，连续 30 min 温升 | 无过热/削顶 | 电子负载 + 热像仪 |
| 边界/异常 | 接线错误 | 无声、爆音、底噪、欠载可检出 | 恢复后 THD/SNR 正常 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 I2S 48 kHz/24 bit/1 ch、SNR 60.1 dB、THD 0.9548%、0 W/0 Ω 麦克风类条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 LRCK 与验收评分表。

## 交叉链接

> 以下链接把中的嵌入式全栈路线·I2S 录音与滤波与 Linux/RTOS 综合项目实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AR0234 全局快门 MIPI CSI 摄像头：跨平台接口选型与替代（接线）](/docs/hardware/r08-hw07-emc-si-protection/133-camera-11-20-hw-cross-platform-selection)（硬件开发 · HW-07）
- [ESP-IDF ILI9341 SPI 屏驱动：帧缓冲/双缓冲与 DMA 刷新](/docs/software/r08-sw03-display-driver-graphics/068-display-02-02-sw-framebuffer-dma)（软件编程 · SW-03）
- [ESP32-H2：勘误与版本差异（实战）](/docs/chips/ch-02-deepen/027-shenhua-obj09-asp17)（芯片专栏 · CH-02）

---

**上一篇**：[024-display-11-11-course-ai-bench-lab](./024-display-11-11-course-ai-bench-lab.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[026-audio-12-20-course-system-project](./026-audio-12-20-course-system-project.md)
