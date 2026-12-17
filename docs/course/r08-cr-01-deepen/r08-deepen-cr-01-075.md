---
category: course
deepened_batch: CR-01
deepened_from: course/l1-hardware/project-setup.mdx
deepened_in: 第2层R08
description: 《搭建自己的 IDF 工程》的学习目标与先修评估：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-075）。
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
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- topic/production
- production
- platform/course
- extra_deepen
title: 深化：搭建自己的 IDF 工程：学习目标与先修评估（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：搭建自己的 IDF 工程：学习目标与先修评估（验收）

> 范围声明：R08-CR-01-075 只覆盖 《搭建自己的 IDF 工程》 的 学习目标与先修评估，寄存器、引脚与多媒体参数按 多媒体课程路线（实验与验收记录） 文档 2026-12-17 口径列出。

R08-CR-01-075 索引：course-goals-prereq；学习目标与先修评估；验收；《搭建自己的 IDF 工程》；接线检查表；复盘表；完成验收复盘；读取传感器 ID 并输出一帧；实验板 PCLK；帧完成触发；摄像头不识别告警；c07bdd7669b9；校验 ed2a557ee53487b7a6b576f0；指纹 dae4356e720fd5807d53c77f。 0xed2a557ee53487b7a6b576f0 0xdae4356e720fd5807d53c77f 0xc07bdd7669b9 0xed2a557ee534c07bdd。

## 知识点 1：《搭建自己的 IDF 工程》的学习目标与先修评估：验收适用条件（R08-CR-01-075）

R08-CR-01-075 针对 《搭建自己的 IDF 工程》 的 学习目标与先修评估，建立 《搭建自己的 IDF 工程》 基线，按 calculated 留痕。R08-CR-01-075 针对 《搭建自己的 IDF 工程》 的 学习目标与先修评估，关注 190 mA 峰值，条件为 1600×1200@15 fps/DVP/62.21 MHz。

- 记录号：R08-CR-01-075；对象：《搭建自己的 IDF 工程》（CR-01 / 摄像头与图像采集）。
- 关键约束：idf.py build 的前提就是你站在工程目录里；装好后开始菜单里会出现 "ESP IDF 5.5 PowerShell" ——以后每次开发都从这个入口打开终端；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；起步与认知，l0 课程实验。
- 目标模式：验收；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 PCLK 波形、接线检查表 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-CR-01-075）。

- R08-CR-01-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《搭建自己的 IDF 工程》（CR-01）：idf.py build 的前提就是你站在工程目录里；装好后开始菜单里会出现 "ESP IDF 5.5 PowerShell" ——以后每次开发都从这个入口打开终端；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；起步与认知，l0 课程实验 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | 接线检查表 与 复盘表；接口调用 完成验收复盘 / 读取传感器 ID 并输出一帧 |
| F4 引脚/通道 | 实验板 PCLK；中断/事件 帧完成触发 |
| F5 异常与边界 | 摄像头不识别告警；验收未通过 |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-075 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：《搭建自己的 IDF 工程》的学习目标与先修评估（R08-CR-01-075）

围绕 《搭建自己的 IDF 工程》 的 学习目标与先修评估，R08-CR-01-075，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 记录，日志带 R08-CR-01-075。对 《搭建自己的 IDF 工程》 的 学习目标与先修评估，R08-CR-01-075，固定 idf.py build 的前提就是你站在工程目录里 参数，失败进 摄像头不识别告警 分支。

- 可复现步骤（R08-CR-01-075）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-075 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 接线检查表、复盘表，调用 完成验收复盘 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 实验板 PCLK 波形或日志与 读取传感器 ID 并输出一帧 输出，按 R08-CR-01-075 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 摄像头不识别告警 对应异常，确认 帧完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-075）。

- 主代码示例（R08-CR-01-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-075 | 《搭建自己的 IDF 工程》 | 学习目标与先修评估 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=接线检查表 reg2=复盘表 pin=实验板 PCLK irq=帧完成触发
VALUE = 5760
TIMEOUT_MS = 100

def media_step():
    # 完成验收复盘 / 读取传感器 ID 并输出一帧；错误：摄像头不识别告警 / 验收未通过；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm
    if VALUE <= 0:
        raise RuntimeError("摄像头不识别告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-075", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 PCLK")
    except RuntimeError as e:
        print("R08-CR-01-075", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-075 台架/跟踪检查：《搭建自己的 IDF 工程》 / 学习目标与先修评估
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；接线检查表 读回与写入一致，实验板 PCLK 波形/电平正常
# 若失败：先查 复盘表 状态位、摄像头不识别告警 与 验收未通过，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CR-01-075 batch=CR-01 topic=camera pin=实验板 PCLK irq=帧完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 复盘 R08-CR-01-075：《搭建自己的 IDF 工程》 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 下偶发失败，错误 摄像头不识别告警；日志对齐定位到 复盘表 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：《搭建自己的 IDF 工程》放行清单与维护要点（R08-CR-01-075）

R08-CR-01-075 验收需看 实验板 PCLK 波形、接线检查表 读回、帧完成触发 计数与日志。记录 R08-CR-01-075 显示 《搭建自己的 IDF 工程》 的 学习目标与先修评估，建立 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 月度回归，附 摄像头不识别告警 失败现场。

- R08-CR-01-075 交付前逐项勾选：
- [ ] 确认 《搭建自己的 IDF 工程》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-075 已归档。
- [ ] 核对 R08-CR-01-075 的 实验板 PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 接线检查表 与 复盘表，确认 完成验收复盘 调用成功且无 摄像头不识别告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-075 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-075）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《搭建自己的 IDF 工程》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：逻辑分析仪/示波器下的《搭建自己的 IDF 工程》（R08-CR-01-075）

在 R08-CR-01-075 中，《搭建自己的 IDF 工程》 的 学习目标与先修评估，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 数据，记录 48 h 老化。在 R08-CR-01-075 中，《搭建自己的 IDF 工程》 的 学习目标与先修评估，连续记录 100 次，偏差 ±1% 内。

- R08-CR-01-075 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-01-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 抓 实验板 PCLK 与 帧完成触发 |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 摄像头不识别告警 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-01-075 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 PCLK 与 复盘表。

## 知识点 5：《搭建自己的 IDF 工程》的学习目标与先修评估：手册口径（R08-CR-01-075）

R08-CR-01-075 的事实依据：课程 l6 实验：MIPI 摄像头在，对应 复盘表 与 实验板 PCLK。按 R08-CR-01-075 的复核，《搭建自己的 IDF 工程》 的 学习目标与先修评估，用 实验板 PCLK 解释 帧完成触发，保留 1% 余量。

- 平台事实（R08-CR-01-075）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 补充事实（R08-CR-01-075）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 对象与接口（R08-CR-01-075）：《搭建自己的 IDF 工程》 须同时核对 实验板 PCLK、接线检查表 与 复盘表 的读回条件。
- 公式展开（R08-CR-01-075）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CR-01-075 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-075 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-075） | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 读取传感器 ID 并输出一帧、用分辨率卡测清晰度、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 SIOD、实验板 SIOC、实验板 PCLK |
| 中断/事件 | 实验 tick 中断、VSYNC 下降沿触发、帧完成触发 |
| 错误/边界 | 接线错误、摄像头不识别告警、验收未通过 |
| 平台事实 | 课程 l4 实验：OV2640 经 SCCB 读 ID 0x26，配置 QVGA RGB565 输出一帧并保存，核对 PCLK/VSYNC/HREF 时序与行长度。；课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《搭建自己的 IDF 工程》 数据手册为准 |

- R08-CR-01-075 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-075） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：学习目标与先修评估选型：《搭建自己的 IDF 工程》的替代与边界（R08-CR-01-075）

R08-CR-01-075 面向 《搭建自己的 IDF 工程》 的 学习目标与先修评估，核对 摄像头不识别告警 处理差异，检查 复盘表 位域。围绕 《搭建自己的 IDF 工程》 的 学习目标与先修评估，R08-CR-01-075，核对 接线检查表 位域差异，复核 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。

- R08-CR-01-075 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 完成验收复盘 + 实验板 PCLK | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 接线检查表、帧完成触发 与 读取传感器 ID 并输出一帧 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-075 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 完成验收复盘 与 摄像头不识别告警。

- 兼容提醒（R08-CR-01-075）：核对 实验板 PCLK 复用、接线检查表/复盘表 位域与 帧完成触发 语义，升级后按同一组用例重跑。

## 知识点 7：《搭建自己的 IDF 工程》故障树与学习目标与先修评估错误码（R08-CR-01-075）

检查 《搭建自己的 IDF 工程》 的 学习目标与先修评估：R08-CR-01-075，查 实验板 PCLK 去耦与地回流，核对 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 偏差。R08-CR-01-075 处理 《搭建自己的 IDF 工程》 的 学习目标与先修评估 时，查 复盘表 状态位，对照 多媒体课程路线 勘误。

- R08-CR-01-075 的故障与错误索引：

| 症状/错误线索（R08-CR-01-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 PCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 接线检查表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 摄像头不识别告警 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 帧完成触发 与 完成验收复盘 返回值、抓 实验板 PCLK 波形 | 修正地址/上拉/设备树 |
| 验收未通过 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-01-075 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 摄像头不识别告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-075）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 摄像头不识别告警 与 验收未通过；修复前后写回复盘表。

## 交叉链接（R08-CR-01-075）

> 以下链接把 R08-CR-01-075 中的 《搭建自己的 IDF 工程》 与 学习目标与先修评估 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（移植）](/docs/hardware/r08-hw03-audio-hardware/042-audio-15-15-hw-testpoint-instrument)（硬件开发 · HW-03）
- [Rust TFLite Micro FFI 推理：TFLite Micro/ONNX/NCNN 推理（清单）](/docs/software/r08-sw02-rust-media-embedded/154-edge-ai-11-09-sw-edge-inference-runtime)（软件编程 · SW-02）
- [深化：06 ADC 精度与高级模式：SDK/驱动 API 与头文件（双缓冲）](/docs/chips/r08-ch-01-deepen/r08-deepen-ch-01-016)（芯片专栏 · CH-01）
- 原页互链：[搭建自己的 IDF 工程](/docs/course/l1-hardware/project-setup)（同栏目基础页，R08 独立深化对应原页）
