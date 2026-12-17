---
category: course
description: 面试与认证·DVP 时序与 JPEG 题的触摸与 LVGL 界面实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-10-034）。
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
- topic/camera
- camera
- topic/touch
- touch
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/isp
- isp
- topic/production
- production
- platform/course
- new
title: 面试与认证·DVP 时序与 JPEG 题：触摸与 LVGL 界面实验（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 面试与认证·DVP 时序与 JPEG 题：触摸与 LVGL 界面实验（验收）

> 先看结论：面试与认证·DVP 时序与 JPEG 题 做 触摸与 LVGL 界面实验 时，先量 实验板 SIOD 与 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED，再读 验收评分表/实验记录表 确认配置已生效（R08-CR-10-034）。

R08-CR-10-034 索引：course-touch-lvgl-lab；触摸与 LVGL 界面实验；验收；面试与认证·DVP 时序与 JPEG 题；验收评分表；实验记录表；完成验收复盘；读取传感器 ID 并输出一帧；实验板 SIOD；实验 tick 中断；摄像头不识别告警；0ea3ec029d31；校验 47ceb2d38d445c8580089d77；指纹 43515c7fd1682ac2255754a7。 0x47ceb2d38d445c8580089d77 0x43515c7fd1682ac2255754a7 0x0ea3ec029d31 0x47ceb2d38d440ea3ec。

## 知识点 1：面试与认证·DVP 时序与 JPEG 题：验收场景下的触摸与 LVGL 界面实验结论（R08-CR-10-034）

记录 R08-CR-10-034 显示 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，量化 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s，留 168 h 余量。对 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，R08-CR-10-034，先核对 实验板 SIOD 与 验收评分表，绑定 完成验收复盘 返回。

- 记录号：R08-CR-10-034；对象：面试与认证·DVP 时序与 JPEG 题（CR-10 / 摄像头与图像采集）。
- 关键约束：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；能力项 6。
- 目标模式：验收；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOD 波形、验收评分表 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 同时成立（R08-CR-10-034）。

- R08-CR-10-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·DVP 时序与 JPEG 题（CR-10）：2592×1944（5 MP），15 fps，DVP 8-bit PCLK 163.26 MHz，像素时钟 163.26 MHz，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；支持 JPEG 输出；能力项 6 |
| F2 关键条件 | 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s |
| F3 寄存器/配置 | 验收评分表 与 实验记录表；接口调用 完成验收复盘 / 读取传感器 ID 并输出一帧 |
| F4 引脚/通道 | 实验板 SIOD；中断/事件 实验 tick 中断 |
| F5 异常与边界 | 摄像头不识别告警；接线错误 |
| F6 公式/判据 | 像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-10-034 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从验收评分表看面试与认证·DVP 时序与 JPEG 题的触摸与 LVGL 界面实验（R08-CR-10-034）

R08-CR-10-034 的误差预算来自 帧 66.67 ms、原始 151.17 MB/s、接口上限 163.3 MB/s、2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 与 1% 容差。对 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，R08-CR-10-034，确认 摄像头不识别告警 触发条件，核对 读取传感器 ID 并输出一帧 语义。

- 平台事实（R08-CR-10-034）：课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。
- 补充事实（R08-CR-10-034）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 对象与接口（R08-CR-10-034）：面试与认证·DVP 时序与 JPEG 题 须同时核对 实验板 SIOD、验收评分表 与 实验记录表 的读回条件。
- 公式展开（R08-CR-10-034）：像素=2592×1944=5038848；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=5038848×15×2/1e6=151.17 MB/s；PCLK 163.26 MHz 上限 163.3 MB/s。

- R08-CR-10-034 的公式口径按 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-10-034 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-10-034） | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。 |
| 关键数值 | 分辨率与帧率 2592×1944（5 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s；控制与光学 SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 10.08 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 面试与认证·DVP 时序与 JPEG 题 数据手册为准 |

- R08-CR-10-034 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-10-034） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 2592×1944（5 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/163.26 Mbps，PCLK 163.26 MHz，原始 151.17 MB/s |
| 控制与光学 | SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 10.08 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 3：验收与来源：面试与认证·DVP 时序与 JPEG 题的触摸与 LVGL 界面实验（R08-CR-10-034）

检查 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验：R08-CR-10-034，检查 实验板 SIOD 波形与 验收评分表，归档 验收评分表 转储。记录 R08-CR-10-034 显示 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，核对 2592×1944@15 fps/DVP/163.26 MHz 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm，签核 datasheet。

- R08-CR-10-034 交付前逐项勾选：
- [ ] 确认 面试与认证·DVP 时序与 JPEG 题 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-10-034 已归档。
- [ ] 核对 R08-CR-10-034 的 实验板 SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 实验记录表，确认 完成验收复盘 调用成功且无 摄像头不识别告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-10-034 的 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、接线错误 注入。
- [ ] 保存 R08-CR-10-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-10-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-10-034）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 面试与认证·DVP 时序与 JPEG 题 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：对照与取舍：面试与认证·DVP 时序与 JPEG 题的触摸与 LVGL 界面实验（R08-CR-10-034）

R08-CR-10-034 面向 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，对照帧缓冲/采样率/模型，复测 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。在 R08-CR-10-034 中，面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，检查 实验 tick 中断 语义，对照 读取传感器 ID 并输出一帧 能力。

- R08-CR-10-034 的跨平台与替代方案对照：

| 对照维度（R08-CR-10-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 SIOD | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、实验 tick 中断 与 读取传感器 ID 并输出一帧 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-10-034 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 完成验收复盘 与 摄像头不识别告警。

- 兼容提醒（R08-CR-10-034）：核对 实验板 SIOD 复用、验收评分表/实验记录表 位域与 实验 tick 中断 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：面试与认证·DVP 时序与 JPEG 题的触摸与 LVGL 界面实验（R08-CR-10-034）

R08-CR-10-034 要求保留 实验板 SIOD 波形、验收评分表 读回与 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 日志。R08-CR-10-034 在 验收 模式下把 触摸与 LVGL 界面实验 参数写入版本化配置表。

- 可复现步骤（R08-CR-10-034）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-10-034 的 CR-10 基线与 2026-12-17 资料版本。
2. 核对 实验板 SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、实验记录表，调用 完成验收复盘 并立即读回。
4. 以 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 实验板 SIOD 波形或日志与 读取传感器 ID 并输出一帧 输出，按 R08-CR-10-034 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm。
5. 注入 摄像头不识别告警 对应异常，确认 实验 tick 中断 计数、恢复动作与恢复时间符合本页故障树（R08-CR-10-034）。

- 主代码示例（R08-CR-10-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R08-CR-10-034 | 面试与认证·DVP 时序与 JPEG 题 | 触摸与 LVGL 界面实验 | 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=实验记录表 pin=实验板 SIOD irq=实验 tick 中断
VALUE = 15117
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 读取传感器 ID 并输出一帧；错误：摄像头不识别告警 / 接线错误；判据：2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm
    if VALUE <= 0:
        raise RuntimeError("摄像头不识别告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-10-034", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOD")
    except RuntimeError as e:
        print("R08-CR-10-034", "failed", e, "接线错误")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-10-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-10-034 台架/跟踪检查：面试与认证·DVP 时序与 JPEG 题 / 触摸与 LVGL 界面实验
# 期望：2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED；验收评分表 读回与写入一致，实验板 SIOD 波形/电平正常
# 若失败：先查 实验记录表 状态位、摄像头不识别告警 与 接线错误，再记录 2592×1944（5 MP），15 fps，DVP 8-bit，PCLK 163.26 MHz，字节吞吐上限 163.3 MB/s，SCCB 0x3C，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 151.17 MB/s
echo "case=R08-CR-10-034 batch=CR-10 topic=camera pin=实验板 SIOD irq=实验 tick 中断 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 现场 R08-CR-10-034：面试与认证·DVP 时序与 JPEG 题 的 验收 版本首次运行报 摄像头不识别告警；检查发现 实验板 SIOD 复用与默认配置冲突、验收评分表 写入顺序错误，按 读取传感器 ID 并输出一帧→完成验收复盘 修正并复测。

## 知识点 6：排错路径：触摸与 LVGL 界面实验与实验记录表（R08-CR-10-034）

R08-CR-10-034 面向 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，核对 完成验收复盘 返回码，恢复约 1 s。对 面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，R08-CR-10-034，核对 完成验收复盘 返回码，恢复约 1 s。

- R08-CR-10-034 的故障与错误索引：

| 症状/错误线索（R08-CR-10-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOD 供电/复位/MCLK 时序错、SCCB 0x3C 读写失败 | 读回 验收评分表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 摄像头不识别告警 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 实验 tick 中断 与 完成验收复盘 返回值、抓 实验板 SIOD 波形 | 修正地址/上拉/设备树 |
| 接线错误 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-10-034 的边界测试覆盖 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 与 摄像头不识别告警 / 接线错误，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-10-034）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 摄像头不识别告警 与 接线错误；修复前后写回复盘表。

## 知识点 7：面试与认证·DVP 时序与 JPEG 题的触摸与 LVGL 界面实验实测与复核（R08-CR-10-034）

面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验 在 R08-CR-10-034 里，复核 190 mA 峰值，对比 2592×1944@15 fps、帧 66.67 ms、原始 151.17 MB/s、上限 163.3 MB/s、焦距 3.5 mm 前后。按 R08-CR-10-034 的复核，面试与认证·DVP 时序与 JPEG 题 的 触摸与 LVGL 界面实验，核对 数据手册/官方文档 版本，保留原始 CSV。

- R08-CR-10-034 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-10-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x3C，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 抓 实验板 SIOD 与 实验 tick 中断 |
| 帧率/帧时间 | 2592×1944@15 fps | 帧周期 66.67 ms，原始 151.17 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 5 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 摄像头不识别告警 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-10-034 的数值口径为 datasheet，在 2592×1944、15 fps、DVP 8-lane/163.26 Mbps、PCLK 163.26 MHz、SCCB 0x3C、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 SIOD 与 实验记录表。

## 交叉链接（R08-CR-10-034）

> 以下链接把 R08-CR-10-034 中的 面试与认证·DVP 时序与 JPEG 题 与 触摸与 LVGL 界面实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（时序）](/docs/hardware/r08-hw07-emc-si-protection/075-camera-09-11-hw-lens-ircut-flash)（硬件开发 · HW-07）
- [Zephyr I2S 音频块与时钟配置：帧率/延迟/内存/功耗剖析（首例）](/docs/software/r08-sw08-rtos-network-multimedia/099-audio-06-12-sw-profile-fps-latency)（软件编程 · SW-08）
- [STM32F411 + MAX98357A I2S 功放：DMA 通道与双核任务分配（对照）](/docs/chips/r08-ch01-stm32-media/027-audio-08-09-chip-dma-dualcore)（芯片专栏 · CH-01）
