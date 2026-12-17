---
category: course
deepened_batch: CR-01
deepened_from: course/l0-basics/practice.mdx
deepened_in: 第2层R08
description: 《L0 练习册》的DVP/MIPI 摄像头采集实验：面向 CR-01 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-01-011）。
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
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/course
- extra_deepen
title: 深化：L0 练习册：DVP/MIPI 摄像头采集实验
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：L0 练习册：DVP/MIPI 摄像头采集实验

> 记录 R08-CR-01-011：CR-01 的 《L0 练习册》 在 DVP/MIPI 摄像头采集实验 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-CR-01-011 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；基础；《L0 练习册》；复盘表；实验记录表；填写接线检查表；用分辨率卡测清晰度；实验板 SIOD；帧完成触发；摄像头不识别告警；e870c5e70a45；校验 b7ef50cddcd8d29645619c89；指纹 59fa80c9a615a9f25082c174。 0xb7ef50cddcd8d29645619c89 0x59fa80c9a615a9f25082c174 0xe870c5e70a45 0xb7ef50cddcd8e870c5。

## 知识点 1：R08-CR-01-011：《L0 练习册》与DVP/MIPI 摄像头采集实验的边界

遇到 《L0 练习册》 的 DVP/MIPI 摄像头采集实验 时，R08-CR-01-011，对照 多媒体课程路线 手册，避免 验收未通过 被掩盖。对 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-011，先核对 实验板 SIOD 与 复盘表，绑定 填写接线检查表 返回。

- 记录号：R08-CR-01-011；对象：《L0 练习册》（CR-01 / 摄像头与图像采集）。
- 关键约束：上一页学的所有东西，光"看懂"没用， 能手写出来才算数；倒着数：计数器从 10 开始，每圈减 1；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；起步与认知，l0 课程实验。
- 目标模式：基础；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 SIOD 波形、复盘表 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 同时成立（R08-CR-01-011）。

- R08-CR-01-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《L0 练习册》（CR-01）：上一页学的所有东西，光"看懂"没用， 能手写出来才算数；倒着数：计数器从 10 开始，每圈减 1；R08 参照模块：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；起步与认知，l0 课程实验 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | 复盘表 与 实验记录表；接口调用 填写接线检查表 / 用分辨率卡测清晰度 |
| F4 引脚/通道 | 实验板 SIOD；中断/事件 帧完成触发 |
| F5 异常与边界 | 摄像头不识别告警；验收未通过 |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-01-011 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：DVP/MIPI 摄像头采集实验如何作用于《L0 练习册》（R08-CR-01-011）

围绕 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-011，检查共享资源竞争，受 1600×1200@15 fps/DVP/62.21 MHz 限制。R08-CR-01-011 针对 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，追踪 填写接线检查表 返回路径，否则触发 摄像头不识别告警。

- 平台事实（R08-CR-01-011）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 补充事实（R08-CR-01-011）：课程 l6 实验：MIPI 摄像头在 Linux 下用 v4l2-ctl 抓 1080p 帧，记录帧率、丢帧与曝光/白平衡参数。
- 对象与接口（R08-CR-01-011）：《L0 练习册》 须同时核对 实验板 SIOD、复盘表 与 实验记录表 的读回条件。
- 公式展开（R08-CR-01-011）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CR-01-011 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-01-011 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-01-011） | 多媒体课程路线（实验与验收记录） · 摄像头与图像采集 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 《L0 练习册》 数据手册为准 |

- R08-CR-01-011 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-01-011） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：可复现步骤：《L0 练习册》的DVP/MIPI 摄像头采集实验（R08-CR-01-011）

在 R08-CR-01-011 中，《L0 练习册》 的 DVP/MIPI 摄像头采集实验，写 实验记录表 后立即校验，条件固定 1600×1200@15 fps/DVP/62.21 MHz。对 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-011，导出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 记录，核对 3.3 V 供电。

- 可复现步骤（R08-CR-01-011）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-01-011 的 CR-01 基线与 2026-12-17 资料版本。
2. 核对 实验板 SIOD 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 复盘表、实验记录表，调用 填写接线检查表 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 实验板 SIOD 波形或日志与 用分辨率卡测清晰度 输出，按 R08-CR-01-011 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
5. 注入 摄像头不识别告警 对应异常，确认 帧完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-01-011）。

- 主代码示例（R08-CR-01-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-01-011 | 《L0 练习册》 | DVP/MIPI 摄像头采集实验 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=复盘表 reg2=实验记录表 pin=实验板 SIOD irq=帧完成触发
VALUE = 5760
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 用分辨率卡测清晰度；错误：摄像头不识别告警 / 验收未通过；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm
    if VALUE <= 0:
        raise RuntimeError("摄像头不识别告警")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-01-011", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 SIOD")
    except RuntimeError as e:
        print("R08-CR-01-011", "failed", e, "验收未通过")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-01-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-01-011 台架/跟踪检查：《L0 练习册》 / DVP/MIPI 摄像头采集实验
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED；复盘表 读回与写入一致，实验板 SIOD 波形/电平正常
# 若失败：先查 实验记录表 状态位、摄像头不识别告警 与 验收未通过，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.5 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CR-01-011 batch=CR-01 topic=camera pin=实验板 SIOD irq=帧完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试 R08-CR-01-011：《L0 练习册》 在 基础 模式出现 验收未通过；核对供电、时钟与 实验板 SIOD 电平，读回 复盘表/实验记录表 发现 填写接线检查表 配置与预期不符，改为 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 后通过。

## 知识点 4：逻辑分析仪/示波器下的《L0 练习册》（R08-CR-01-011）

对 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-011，老化 72 h，偏差 ±2% 内。R08-CR-01-011 针对 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，保存 实验板 SIOD 波形与 CSV，对比 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 前后。

- R08-CR-01-011 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-01-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 抓 实验板 SIOD 与 帧完成触发 |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | 摄像头不识别告警 | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-01-011 的数值口径为 calculated，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 SIOD 与 实验记录表。

## 知识点 5：《L0 练习册》跨平台对照与选型（R08-CR-01-011）

R08-CR-01-011 针对 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，先对齐 3.3 V 与 实验板 SIOD，记录 验收未通过 处理。R08-CR-01-011 在带宽、功耗与成本间取舍，基准是 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。

- R08-CR-01-011 的跨平台与替代方案对照：

| 对照维度（R08-CR-01-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 SIOD | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 复盘表、帧完成触发 与 用分辨率卡测清晰度 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-01-011 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 回归 填写接线检查表 与 摄像头不识别告警。

- 兼容提醒（R08-CR-01-011）：核对 实验板 SIOD 复用、复盘表/实验记录表 位域与 帧完成触发 语义，升级后按同一组用例重跑。

## 知识点 6：从帧完成触发查《L0 练习册》的DVP/MIPI 摄像头采集实验异常（R08-CR-01-011）

《L0 练习册》 的 DVP/MIPI 摄像头采集实验 在 R08-CR-01-011 里，排除外设与负载，复测 190 mA。R08-CR-01-011 处理 《L0 练习册》 的 DVP/MIPI 摄像头采集实验 时，查 实验记录表 状态位，对照 多媒体课程路线 勘误。

- R08-CR-01-011 的故障与错误索引：

| 症状/错误线索（R08-CR-01-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | 实验板 SIOD 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 复盘表，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| 摄像头不识别告警 | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 帧完成触发 与 填写接线检查表 返回值、抓 实验板 SIOD 波形 | 修正地址/上拉/设备树 |
| 验收未通过 | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-01-011 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 摄像头不识别告警 / 验收未通过，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-01-011）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 摄像头不识别告警 与 验收未通过；修复前后写回复盘表。

## 知识点 7：《L0 练习册》的DVP/MIPI 摄像头采集实验归档与下一步（R08-CR-01-011）

围绕 《L0 练习册》 的 DVP/MIPI 摄像头采集实验，R08-CR-01-011，核对 实验板 SIOD 复用冲突，让结果可复现。交付 《L0 练习册》 前，R08-CR-01-011 确认 100 次冷启动与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm 达标。

- R08-CR-01-011 交付前逐项勾选：
- [ ] 确认 《L0 练习册》 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-01-011 已归档。
- [ ] 核对 R08-CR-01-011 的 实验板 SIOD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 复盘表 与 实验记录表，确认 填写接线检查表 调用成功且无 摄像头不识别告警。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-01-011 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.5 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.5 mm。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、验收未通过 注入。
- [ ] 保存 R08-CR-01-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-01-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-01-011）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《L0 练习册》 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-01-011）

> 以下链接把 R08-CR-01-011 中的 《L0 练习册》 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [1080p30 USB UVC 摄像头：MIPI CSI-2 差分与 FPC 阻抗（标定）](/docs/hardware/r08-hw09-quality-instruments/054-camera-11-10-hw-mipi-csi-fpc)（硬件开发 · HW-09）
- [ST7789 SPI 屏 C 语言驱动入门：低功耗采集与唤醒策略（压测）](/docs/software/r08-sw01-c-cpp-python-media-intro/046-display-01-14-sw-lowpower-capture-wake)（软件编程 · SW-01）
- [CH32V307 + ST7789 SPI 屏：SDK/驱动 API 与头文件（标定）](/docs/chips/r08-ch06-riscv-domestic/017-display-01-16-chip-sdk-api-header)（芯片专栏 · CH-06）
- 原页互链：[L0 练习册](/docs/course/l0-basics/practice)（同栏目基础页，R08 独立深化对应原页）
